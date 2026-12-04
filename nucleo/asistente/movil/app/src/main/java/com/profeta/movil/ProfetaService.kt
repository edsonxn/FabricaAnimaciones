package com.profeta.movil

import android.Manifest
import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.app.Service
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.content.pm.ServiceInfo
import android.media.AudioDeviceInfo
import android.media.AudioManager
import android.net.ConnectivityManager
import android.net.Network
import android.net.wifi.WifiManager
import android.os.IBinder
import android.os.PowerManager
import android.util.Base64
import androidx.core.app.NotificationCompat
import androidx.core.app.ServiceCompat
import androidx.core.content.ContextCompat
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.Job
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.cancel
import kotlinx.coroutines.channels.Channel
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.isActive
import kotlinx.coroutines.launch
import kotlinx.coroutines.withTimeoutOrNull
import org.json.JSONObject

/**
 * Servicio en primer plano: mientras está prendido el Profeta te oye (también con la pantalla apagada), te contesta por
 * la bocina (o audífonos) y se reconecta solo al pasar del wifi de la casa a datos y al revés.
 */
class ProfetaService : Service(), Oido.Escucha, Red.Oyente {

    companion object {
        private const val CANAL = "profeta"
        private const val NOTIF = 1
        private const val A_INICIAR = "profeta.INICIAR"
        private const val A_APAGAR = "profeta.APAGAR"
        private const val A_MUDO = "profeta.MUDO"
        private const val A_CALLAR = "profeta.CALLAR"

        @Volatile var vivo: ProfetaService? = null

        fun encender(ctx: Context) {
            Prefs(ctx).encendido = true
            ContextCompat.startForegroundService(ctx, Intent(ctx, ProfetaService::class.java).setAction(A_INICIAR))
        }

        fun apagar(ctx: Context) {
            Prefs(ctx).encendido = false
            ctx.startService(Intent(ctx, ProfetaService::class.java).setAction(A_APAGAR))
        }
    }

    private val scope = CoroutineScope(SupervisorJob() + Dispatchers.IO)
    private lateinit var prefs: Prefs
    private lateinit var red: Red
    private lateinit var oido: Oido
    private lateinit var voz: Voz
    private lateinit var am: AudioManager
    private var bucle: Job? = null
    private val despertar = Channel<Unit>(Channel.CONFLATED)
    private var cerrado = CompletableSignal()
    private var cpu: PowerManager.WakeLock? = null
    private var wifiLock: WifiManager.WifiLock? = null

    private val red_cb = object : ConnectivityManager.NetworkCallback() {
        override fun onAvailable(network: Network) { despertar.trySend(Unit) }
        override fun onLost(network: Network) { despertar.trySend(Unit) }
    }

    override fun onBind(intent: Intent?): IBinder? = null

    override fun onCreate() {
        super.onCreate()
        prefs = Prefs(this)
        red = Red(this, prefs)
        oido = Oido(this)
        voz = Voz(this, alVaciarse = { red.enviar("""{"t":"fin_audio"}""") }, alCambiar = { s ->
            oido.profetaHabla = s; Estado.sonando.value = s
        })
        am = getSystemService(AudioManager::class.java)
        getSystemService(NotificationManager::class.java).createNotificationChannel(
            NotificationChannel(CANAL, "Profeta escuchando", NotificationManager.IMPORTANCE_LOW))
    }

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        when (intent?.action) {
            A_APAGAR -> { prefs.encendido = false; stopSelf(); return START_NOT_STICKY }
            A_MUDO -> { alternarMudo(); return START_STICKY }
            A_CALLAR -> { callar(); return START_STICKY }
        }
        if (ContextCompat.checkSelfPermission(this, Manifest.permission.RECORD_AUDIO) != PackageManager.PERMISSION_GRANTED
            || prefs.clave == null) {
            stopSelf(); return START_NOT_STICKY
        }
        try {
            ServiceCompat.startForeground(this, NOTIF, notificacion(), ServiceInfo.FOREGROUND_SERVICE_TYPE_MICROPHONE)
        } catch (e: Exception) {
            Estado.aviso.value = "Android no dejó prender el micrófono en segundo plano: abre la app."
            stopSelf(); return START_NOT_STICKY
        }
        if (bucle == null) arrancar()
        return START_STICKY
    }

    private fun arrancar() {
        vivo = this
        cpu = getSystemService(PowerManager::class.java).newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, "profeta:oido").apply { acquire() }
        @Suppress("DEPRECATION")
        wifiLock = (applicationContext.getSystemService(WifiManager::class.java))
            .createWifiLock(WifiManager.WIFI_MODE_FULL_HIGH_PERF, "profeta:wifi").apply { acquire() }
        getSystemService(ConnectivityManager::class.java).registerDefaultNetworkCallback(red_cb)
        modoLlamada(true)
        oido.mudo = Estado.mudo.value
        oido.arrancar()
        bucle = scope.launch { conectarSiempre() }
        scope.launch {   // la notificación sigue al estado
            combine(Estado.conexion, Estado.profeta, Estado.mudo) { a, b, c -> Triple(a, b, c) }.collect {
                getSystemService(NotificationManager::class.java).notify(NOTIF, notificacion())
            }
        }
    }

    private suspend fun conectarSiempre() {
        var espera = 1500L
        while (scope.isActive) {
            Estado.conexion.value = Estado.Conexion.BUSCANDO
            val c = try { red.conectar(this) } catch (_: Exception) { null }
            if (c == null) {
                Estado.conexion.value = if (red.hayRed()) Estado.Conexion.BUSCANDO else Estado.Conexion.SIN_RED
                Estado.detalleConexion.value = if (red.hayRed()) "no encuentro la PC; reintento…" else "sin internet"
                withTimeoutOrNull(espera) { despertar.receive() }
                espera = (espera * 2).coerceAtMost(30_000)
                continue
            }
            espera = 1500L
            Estado.conexion.value = c
            Estado.detalleConexion.value = if (c == Estado.Conexion.CASA) "wifi de la casa" else "por internet"
            red.enviar("""{"t":"hola","rol":"telefono"}""")
            cerrado = CompletableSignal()
            // en casa, si se cae el wifi (o fuera, si llega el wifi de la casa) se vuelve a elegir camino
            while (scope.isActive && red.ws != null) {
                val cambio = withTimeoutOrNull(60_000) { despertar.receive(); true } ?: false
                if (cerrado.hecho) break
                if (cambio) {
                    delay(1500)
                    val mejor = (c == Estado.Conexion.FUERA && red.enWifi()) || (c == Estado.Conexion.CASA && !red.enWifi())
                    if (mejor) { red.cerrar(); break }
                }
            }
            voz.callar()
        }
    }

    // ------------------------------------------------------------------ audio como llamada (cancelación de eco)
    private fun modoLlamada(si: Boolean) {
        try {
            if (si) {
                am.mode = AudioManager.MODE_IN_COMMUNICATION
                val disp = am.availableCommunicationDevices
                val aud = disp.firstOrNull { it.type in listOf(AudioDeviceInfo.TYPE_BLUETOOTH_SCO, AudioDeviceInfo.TYPE_BLE_HEADSET,
                    AudioDeviceInfo.TYPE_WIRED_HEADSET, AudioDeviceInfo.TYPE_USB_HEADSET) }
                val elegido = aud ?: disp.firstOrNull {
                    it.type == (if (prefs.bocina) AudioDeviceInfo.TYPE_BUILTIN_SPEAKER else AudioDeviceInfo.TYPE_BUILTIN_EARPIECE)
                }
                elegido?.let { am.setCommunicationDevice(it) }
            } else {
                am.clearCommunicationDevice()
                am.mode = AudioManager.MODE_NORMAL
            }
        } catch (_: Exception) {}
    }

    fun cambiarBocina(bocina: Boolean) { prefs.bocina = bocina; modoLlamada(true) }

    // ------------------------------------------------------------------ lo que manda la pantalla
    fun enviarTexto(t: String) {
        if (!red.enviar(JSONObject().put("t", "texto").put("texto", t).toString()))
            Estado.aviso.value = "Sin conexión con la PC"
    }

    fun accion(a: String) { red.enviar(JSONObject().put("t", "accion").put("accion", a).toString()) }

    fun callar() { voz.callar(); accion("callar") }

    fun alternarMudo() {
        Estado.mudo.value = !Estado.mudo.value
        oido.mudo = Estado.mudo.value
    }

    // ------------------------------------------------------------------ Oido.Escucha
    override fun inicioVoz(durante: Boolean) {
        Estado.oyendo.value = true
        if (durante) voz.bajar()
    }

    override fun frase(pcm: ByteArray, durante: Boolean) {
        Estado.oyendo.value = false
        val b = ByteArray(pcm.size + 1)
        b[0] = if (durante) 1 else 0
        System.arraycopy(pcm, 0, b, 1, pcm.size)
        if (!red.enviar(b) && durante) voz.subir()
    }

    override fun descartada(durante: Boolean) {
        Estado.oyendo.value = false
        if (durante) voz.subir()
    }

    override fun nivel(v: Float) { Estado.nivel.value = v }

    // ------------------------------------------------------------------ Red.Oyente
    override fun texto(t: String) {
        val d = try { JSONObject(t) } catch (_: Exception) { return }
        when (d.optString("t")) {
            "estado" -> estado(d)
            "audio" -> {
                val mp3 = try { Base64.decode(d.optString("mp3"), Base64.DEFAULT) } catch (_: Exception) { null }
                if (mp3 != null) voz.encolar(mp3)
                d.optString("texto").takeIf { it.isNotBlank() }?.let { Estado.agregar("profeta", it) }
            }
            "dice" -> d.optString("texto").takeIf { it.isNotBlank() }?.let { Estado.agregar("profeta", it) }
            "oido" -> d.optString("texto").takeIf { it.isNotBlank() }?.let { Estado.agregar("edson", it, d.optBoolean("ignorado")) }
            "callar" -> voz.callar()
            "eco" -> voz.subir()
            "pizarra" -> Estado.pizarra.value = d.optJSONObject("p")
            "pizarra_cerrar" -> Estado.pizarra.value = null
            "alerta" -> Estado.aviso.value = d.optString("texto")
        }
    }

    private fun estado(d: JSONObject) {
        Estado.profeta.value = d.optString("estado", Estado.profeta.value)
        val ts = mutableListOf<Estado.Tarjeta>()
        d.optJSONArray("encargos")?.let { a ->
            for (i in 0 until a.length()) {
                val e = a.getJSONObject(i)
                val s = e.optInt("seg")
                ts += Estado.Tarjeta("e${e.optInt("n")}", "🔎", "Investigando", "${s / 60}:${"%02d".format(s % 60)} · ${e.optString("encargo")}", true)
            }
        }
        d.optJSONArray("hilos")?.let { a ->
            for (i in 0 until a.length()) {
                val h = a.getJSONObject(i)
                val est = h.optString("estado")
                val vivo = est in listOf("trabajando", "arrancando", "corriendo", "working", "running")
                ts += Estado.Tarjeta("h${h.optInt("n")}", if (vivo) "⚙️" else if (est == "esperando") "❓" else "✔️",
                    "Sesión ${h.optInt("n")} · ${h.optString("titulo")}",
                    "$est · ${h.optInt("min")} min" + h.optString("ultimo").takeIf { it.isNotBlank() }?.let { " · $it" }.orEmpty(), vivo)
            }
        }
        Estado.tarjetas.value = ts
    }

    override fun cerrado() {
        cerrado.hecho = true
        Estado.conexion.value = Estado.Conexion.BUSCANDO
        despertar.trySend(Unit)
    }

    // ------------------------------------------------------------------ notificación
    private fun notificacion(): Notification {
        val abrir = PendingIntent.getActivity(this, 0, Intent(this, MainActivity::class.java), PendingIntent.FLAG_IMMUTABLE)
        fun accion(a: String, n: Int) = PendingIntent.getService(this, n, Intent(this, ProfetaService::class.java).setAction(a),
            PendingIntent.FLAG_IMMUTABLE)
        val donde = when (Estado.conexion.value) {
            Estado.Conexion.CASA -> "en casa"
            Estado.Conexion.FUERA -> "por internet"
            Estado.Conexion.SIN_RED -> "sin internet"
            else -> "buscando la PC…"
        }
        val que = if (Estado.mudo.value) "micrófono silenciado" else when (Estado.profeta.value) {
            "hablando" -> "hablando"
            "pensando" -> "pensando"
            "escuchando" -> "te escucho"
            "espera" -> "en espera: di «Profeta»"
            else -> "di «Profeta» para hablarle"
        }
        return NotificationCompat.Builder(this, CANAL)
            .setSmallIcon(R.drawable.ic_stat_profeta)
            .setContentTitle("Profeta · $donde")
            .setContentText(que)
            .setOngoing(true)
            .setSilent(true)
            .setContentIntent(abrir)
            .addAction(0, if (Estado.mudo.value) "Activar micrófono" else "Silenciar", accion(A_MUDO, 1))
            .addAction(0, "Callar", accion(A_CALLAR, 2))
            .addAction(0, "Apagar", accion(A_APAGAR, 3))
            .build()
    }

    override fun onDestroy() {
        vivo = null
        bucle?.cancel()
        oido.parar()
        voz.callar()
        red.cerrar()
        modoLlamada(false)
        try { getSystemService(ConnectivityManager::class.java).unregisterNetworkCallback(red_cb) } catch (_: Exception) {}
        cpu?.let { if (it.isHeld) it.release() }
        wifiLock?.let { if (it.isHeld) it.release() }
        scope.cancel()
        Estado.conexion.value = Estado.Conexion.APAGADO
        Estado.sonando.value = false
        Estado.oyendo.value = false
        super.onDestroy()
    }
}

/** Bandera simple: la conexión de esta vuelta ya se cerró. */
class CompletableSignal { @Volatile var hecho = false }
