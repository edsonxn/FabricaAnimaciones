package com.profeta.movil

import android.content.Context
import kotlinx.coroutines.flow.MutableStateFlow
import org.json.JSONObject

/** Preferencias guardadas en el teléfono (la llave del Profeta solo vive aquí y en la PC). */
class Prefs(context: Context) {
    private val sp = context.getSharedPreferences("profeta", Context.MODE_PRIVATE)

    var clave: String?
        get() = sp.getString("clave", null)
        set(v) = sp.edit().putString("clave", v).apply()

    /** IP de la PC en el wifi de la casa (se vuelve a buscar sola si cambia). */
    var pcIp: String?
        get() = sp.getString("pcIp", null)
        set(v) = sp.edit().putString("pcIp", v).apply()

    var puerto: Int
        get() = sp.getInt("puerto", 8796)
        set(v) = sp.edit().putInt("puerto", v).apply()

    /** Túnel de hoy (cambia cuando se reinicia ngrok; se relee de la dirección fija). */
    var tunel: String?
        get() = sp.getString("tunel", null)
        set(v) = sp.edit().putString("tunel", v).apply()

    /** Dirección fija que siempre apunta al túnel de hoy (clicknbusiness.com.mx/fabrica/). */
    var dominio: String?
        get() = sp.getString("dominio", null)
        set(v) = sp.edit().putString("dominio", v).apply()

    var encendido: Boolean
        get() = sp.getBoolean("encendido", false)
        set(v) = sp.edit().putBoolean("encendido", v).apply()

    /** Sin audífonos: la voz por la bocina (true) o por el auricular, como llamada (false). */
    var bocina: Boolean
        get() = sp.getBoolean("bocina", true)
        set(v) = sp.edit().putBoolean("bocina", v).apply()
}

/** Estado compartido entre el servicio (micrófono, conexión, voz) y la pantalla. */
object Estado {
    enum class Conexion { APAGADO, BUSCANDO, CASA, FUERA, SIN_RED }

    data class Msg(val id: Long, val quien: String, val texto: String, val tenue: Boolean = false, val t: Long)
    data class Tarjeta(val clave: String, val icono: String, val titulo: String, val detalle: String, val vivo: Boolean)

    val conexion = MutableStateFlow(Conexion.APAGADO)
    val detalleConexion = MutableStateFlow("")
    /** escuchando · pensando · hablando · dormido · espera · arrancando */
    val profeta = MutableStateFlow("…")
    val mensajes = MutableStateFlow<List<Msg>>(emptyList())
    val tarjetas = MutableStateFlow<List<Tarjeta>>(emptyList())
    val nivel = MutableStateFlow(0f)
    val oyendo = MutableStateFlow(false)
    val mudo = MutableStateFlow(false)
    val sonando = MutableStateFlow(false)
    val pizarra = MutableStateFlow<JSONObject?>(null)
    val aviso = MutableStateFlow<String?>(null)
    /** Base para pedir imágenes de las pizarras: http://<pc>:8796 en casa o https://<túnel>/profeta fuera. */
    @Volatile var base: String = ""

    private var n = 0L

    @Synchronized
    fun agregar(quien: String, texto: String, tenue: Boolean = false) {
        val ahora = System.currentTimeMillis()
        val l = mensajes.value
        val ult = l.lastOrNull()
        // las frases seguidas del Profeta van en el mismo globo
        mensajes.value = if (quien == "profeta" && ult != null && ult.quien == "profeta" && !ult.tenue && ahora - ult.t < 9000) {
            l.dropLast(1) + ult.copy(texto = ult.texto + " " + texto, t = ahora)
        } else {
            (l + Msg(++n, quien, texto, tenue, ahora)).takeLast(200)
        }
    }
}
