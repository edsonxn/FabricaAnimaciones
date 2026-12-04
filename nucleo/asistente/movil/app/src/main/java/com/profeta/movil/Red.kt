package com.profeta.movil

import android.content.Context
import android.net.ConnectivityManager
import android.net.NetworkCapabilities
import kotlinx.coroutines.CompletableDeferred
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.async
import kotlinx.coroutines.awaitAll
import kotlinx.coroutines.coroutineScope
import kotlinx.coroutines.sync.Semaphore
import kotlinx.coroutines.sync.withPermit
import kotlinx.coroutines.withContext
import kotlinx.coroutines.withTimeoutOrNull
import okhttp3.OkHttpClient
import okhttp3.Request
import okhttp3.Response
import okhttp3.WebSocket
import okhttp3.WebSocketListener
import okio.ByteString
import okio.ByteString.Companion.toByteString
import org.json.JSONObject
import java.net.Inet4Address
import java.util.concurrent.TimeUnit

/**
 * Cómo llega el teléfono al Profeta:
 *   en casa  → ws://<ip de la PC>:8796/tel/ws        (directo por el wifi; la IP se busca sola en la red)
 *   fuera    → wss://<túnel>/profeta/tel/ws           (por la puerta del panel remoto; el túnel de hoy se lee de la
 *                                                     dirección fija clicknbusiness.com.mx/fabrica/)
 */
class Red(private val ctx: Context, private val prefs: Prefs) {

    interface Oyente {
        fun texto(t: String)
        fun cerrado()
    }

    val http: OkHttpClient = OkHttpClient.Builder()
        .connectTimeout(6, TimeUnit.SECONDS)
        .readTimeout(0, TimeUnit.SECONDS)
        .pingInterval(15, TimeUnit.SECONDS)
        .build()
    private val rapido = http.newBuilder().connectTimeout(450, TimeUnit.MILLISECONDS).readTimeout(900, TimeUnit.MILLISECONDS).build()

    @Volatile var ws: WebSocket? = null
        private set

    fun enviar(t: String) = ws?.send(t) ?: false
    fun enviar(b: ByteArray) = ws?.send(b.toByteString()) ?: false
    fun cerrar() { ws?.close(1000, "adiós"); ws = null }

    fun enWifi(): Boolean {
        val cm = ctx.getSystemService(ConnectivityManager::class.java)
        val c = cm.getNetworkCapabilities(cm.activeNetwork) ?: return false
        return c.hasTransport(NetworkCapabilities.TRANSPORT_WIFI) || c.hasTransport(NetworkCapabilities.TRANSPORT_ETHERNET)
    }

    fun hayRed(): Boolean {
        val cm = ctx.getSystemService(ConnectivityManager::class.java)
        return cm.getNetworkCapabilities(cm.activeNetwork)?.hasCapability(NetworkCapabilities.NET_CAPABILITY_INTERNET) == true
    }

    // ------------------------------------------------------------------ buscar la PC en la casa
    private fun esProfeta(ip: String, puerto: Int): Boolean = try {
        rapido.newCall(Request.Builder().url("http://$ip:$puerto/tel/hola").build()).execute().use { r ->
            r.isSuccessful && JSONObject(r.body?.string() ?: "{}").optString("app") == "profeta"
        }
    } catch (_: Exception) { false }

    private fun miIp(): Inet4Address? {
        val cm = ctx.getSystemService(ConnectivityManager::class.java)
        val lp = cm.getLinkProperties(cm.activeNetwork) ?: return null
        return lp.linkAddresses.map { it.address }.filterIsInstance<Inet4Address>().firstOrNull { !it.isLoopbackAddress }
    }

    /** Recorre la red /24 del wifi preguntando /tel/hola (unos 2 s). */
    suspend fun buscarPc(): String? = withContext(Dispatchers.IO) {
        val puerto = prefs.puerto
        prefs.pcIp?.let { if (esProfeta(it, puerto)) return@withContext it }
        val yo = miIp() ?: return@withContext null
        val b = yo.address
        val pref = "${b[0].toInt() and 255}.${b[1].toInt() and 255}.${b[2].toInt() and 255}."
        val sem = Semaphore(48)
        val hallada = coroutineScope {
            (1..254).map { i ->
                async { sem.withPermit { if (esProfeta(pref + i, puerto)) pref + i else null } }
            }.awaitAll().firstOrNull { it != null }
        }
        if (hallada != null) prefs.pcIp = hallada
        hallada
    }

    /** Primera vez, en el wifi de la casa: la PC le da al teléfono su llave y las direcciones de fuera. */
    suspend fun emparejar(): String? = withContext(Dispatchers.IO) {
        if (!enWifi()) return@withContext "Conéctate al wifi de la casa (el mismo de la PC)."
        val ip = buscarPc() ?: return@withContext "No encontré al Profeta en este wifi. ¿Está prendida la PC con el Profeta?"
        try {
            http.newCall(Request.Builder().url("http://$ip:${prefs.puerto}/tel/parear").build()).execute().use { r ->
                if (!r.isSuccessful) return@withContext "La PC no quiso emparejar (${r.code})."
                val j = JSONObject(r.body?.string() ?: "{}")
                prefs.clave = j.getString("clave")
                j.optString("tunel").takeIf { it.startsWith("https://") }?.let { prefs.tunel = it }
                j.optString("dominio").takeIf { it.startsWith("https://") }?.let { prefs.dominio = it }
                if (j.has("puerto")) prefs.puerto = j.getInt("puerto")
                null
            }
        } catch (e: Exception) { "No pude emparejar: ${e.message}" }
    }

    /** Lee el túnel de hoy de la página de la dirección fija (const T="https://….ngrok-free.app"). */
    private suspend fun releerTunel(): String? = withContext(Dispatchers.IO) {
        val dom = prefs.dominio ?: return@withContext null
        try {
            http.newCall(Request.Builder().url(dom).header("Cache-Control", "no-cache").build()).execute().use { r ->
                val html = r.body?.string() ?: return@withContext null
                Regex("""const T=("https://[^"]+")""").find(html)?.groupValues?.get(1)
                    ?.let { org.json.JSONTokener(it).nextValue() as? String }
                    ?.also { prefs.tunel = it }
            }
        } catch (_: Exception) { null }
    }

    // ------------------------------------------------------------------ conectar
    private suspend fun abrir(url: String, oyente: Oyente): Boolean {
        val listo = CompletableDeferred<Boolean>()
        val req = Request.Builder().url(url)
            .header("X-Profeta-Clave", prefs.clave ?: "")
            .header("ngrok-skip-browser-warning", "1")
            .header("User-Agent", "ProfetaMovil/1")
            .build()
        val sock = http.newWebSocket(req, object : WebSocketListener() {
            override fun onOpen(webSocket: WebSocket, response: Response) { listo.complete(true) }
            override fun onMessage(webSocket: WebSocket, text: String) { oyente.texto(text) }
            override fun onMessage(webSocket: WebSocket, bytes: ByteString) {}
            override fun onClosing(webSocket: WebSocket, code: Int, reason: String) { webSocket.close(1000, null) }
            override fun onClosed(webSocket: WebSocket, code: Int, reason: String) {
                if (!listo.complete(false) && ws === webSocket) { ws = null; oyente.cerrado() }
            }
            override fun onFailure(webSocket: WebSocket, t: Throwable, response: Response?) {
                if (response?.code == 401) Estado.aviso.value = "La PC ya no reconoce esta app: vuelve a emparejar en el wifi de la casa."
                if (!listo.complete(false) && ws === webSocket) { ws = null; oyente.cerrado() }
            }
        })
        val ok = withTimeoutOrNull(9000) { listo.await() } ?: false
        if (ok) ws = sock else sock.cancel()
        return ok
    }

    /** Intenta en casa y luego por internet. Devuelve CASA, FUERA o null. */
    suspend fun conectar(oyente: Oyente): Estado.Conexion? {
        if (enWifi()) {
            Estado.detalleConexion.value = "buscando la PC en el wifi…"
            val ip = buscarPc()
            if (ip != null && abrir("ws://$ip:${prefs.puerto}/tel/ws", oyente)) {
                Estado.base = "http://$ip:${prefs.puerto}"
                return Estado.Conexion.CASA
            }
        }
        if (!hayRed()) return null
        Estado.detalleConexion.value = "entrando por internet…"
        for (intento in 0..1) {
            val t = (if (intento == 0) prefs.tunel else releerTunel()) ?: continue
            if (abrir(t.trimEnd('/').replaceFirst("https://", "wss://") + "/profeta/tel/ws", oyente)) {
                Estado.base = t.trimEnd('/') + "/profeta"
                return Estado.Conexion.FUERA
            }
        }
        return null
    }

    /** Descarga una imagen de pizarra (/m/…) con la llave; nunca manda la llave a otra dirección. */
    fun bajar(ruta: String): ByteArray? = if (!ruta.startsWith("/m/") || Estado.base.isEmpty()) null else try {
        val url = Estado.base + ruta
        http.newCall(Request.Builder().url(url).header("X-Profeta-Clave", prefs.clave ?: "")
            .header("ngrok-skip-browser-warning", "1").build()).execute().use { r -> if (r.isSuccessful) r.body?.bytes() else null }
    } catch (_: Exception) { null }
}
