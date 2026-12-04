package com.profeta.movil

import android.annotation.SuppressLint
import android.media.AudioFormat
import android.media.AudioRecord
import android.media.MediaRecorder
import android.media.audiofx.AcousticEchoCanceler
import android.media.audiofx.NoiseSuppressor
import android.util.Log
import java.io.ByteArrayOutputStream
import kotlin.math.max
import kotlin.math.min
import kotlin.math.sqrt

/**
 * Micrófono del teléfono con cancelación de eco (fuente VOICE_COMMUNICATION, como una llamada): así se le puede hablar
 * ENCIMA al Profeta mientras habla. Corta las frases con un detector de voz por energía (piso de ruido adaptable) y entrega
 * cada frase entera en PCM 16 bits mono 16 kHz; el whisper de la PC la transcribe.
 */
class Oido(private val al: Escucha) {

    interface Escucha {
        fun inicioVoz(durante: Boolean)
        fun frase(pcm: ByteArray, durante: Boolean)
        fun descartada(durante: Boolean)
        fun nivel(v: Float)
    }

    companion object {
        const val SR = 16000
        private const val MARCO = 320                  // 20 ms
        private const val PREVIO = 15                  // 300 ms antes de que empiece la voz
        private const val FIN_SILENCIO = 38            // 0,76 s de silencio cierra la frase
        private const val MAX_MARCOS = 25 * 50         // 25 s
        private const val MIN_UTIL = 0.45f
    }

    @Volatile var mudo = false
    /** El Profeta está sonando en este teléfono: pide más energía para no confundir su eco con Edson. */
    @Volatile var profetaHabla = false
    @Volatile private var corriendo = false
    private var hilo: Thread? = null

    fun arrancar() {
        if (corriendo) return
        corriendo = true
        hilo = Thread({ bucle() }, "profeta-oido").apply { start() }
    }

    fun parar() {
        corriendo = false
        hilo?.join(800)
        hilo = null
    }

    @SuppressLint("MissingPermission")
    private fun bucle() {
        val minBuf = AudioRecord.getMinBufferSize(SR, AudioFormat.CHANNEL_IN_MONO, AudioFormat.ENCODING_PCM_16BIT)
        val rec = try {
            AudioRecord(MediaRecorder.AudioSource.VOICE_COMMUNICATION, SR, AudioFormat.CHANNEL_IN_MONO,
                AudioFormat.ENCODING_PCM_16BIT, max(minBuf, MARCO * 2 * 20))
        } catch (e: Exception) {
            Log.e("Profeta", "sin micrófono", e); corriendo = false; return
        }
        if (rec.state != AudioRecord.STATE_INITIALIZED) {
            rec.release(); corriendo = false; Estado.aviso.value = "No pude abrir el micrófono"; return
        }
        val sid = rec.audioSessionId
        val aec = if (AcousticEchoCanceler.isAvailable()) AcousticEchoCanceler.create(sid)?.apply { enabled = true } else null
        val ns = if (NoiseSuppressor.isAvailable()) NoiseSuppressor.create(sid)?.apply { enabled = true } else null
        rec.startRecording()

        val buf = ShortArray(MARCO)
        val previo = ArrayDeque<ByteArray>()
        val ventana = ArrayDeque<Boolean>()
        val voz = ByteArrayOutputStream()
        var enVoz = false
        var durante = false
        var silencio = 0
        var marcos = 0
        var piso = 0.004f
        var ultNivel = 0L
        try {
            while (corriendo) {
                val n = rec.read(buf, 0, MARCO)
                if (n <= 0) continue
                var s = 0.0
                for (i in 0 until n) { val x = buf[i] / 32768.0; s += x * x }
                val rms = sqrt(s / n).toFloat()
                val ahora = System.currentTimeMillis()
                if (ahora - ultNivel > 90) { ultNivel = ahora; al.nivel(if (mudo) 0f else min(1f, rms * 14f)) }
                if (mudo) {
                    if (enVoz) { enVoz = false; al.descartada(durante) }
                    previo.clear(); ventana.clear(); continue
                }
                if (!enVoz) piso = if (rms < piso) piso * 0.9f + rms * 0.1f else piso * 0.997f + rms * 0.003f
                val umbral = max(0.006f, piso * 3.2f) * (if (profetaHabla) 1.8f else 1f)
                val esVoz = rms > umbral
                val bytes = ByteArray(n * 2)
                for (i in 0 until n) { bytes[2 * i] = (buf[i].toInt() and 0xff).toByte(); bytes[2 * i + 1] = (buf[i].toInt() shr 8).toByte() }
                if (!enVoz) {
                    previo.addLast(bytes); if (previo.size > PREVIO) previo.removeFirst()
                    ventana.addLast(esVoz); if (ventana.size > 6) ventana.removeFirst()
                    if (ventana.count { it } >= 4) {
                        enVoz = true; durante = profetaHabla; silencio = 0; marcos = 0
                        voz.reset(); previo.forEach { voz.write(it) }; previo.clear(); ventana.clear()
                        al.inicioVoz(durante)
                    }
                    continue
                }
                voz.write(bytes); marcos++
                silencio = if (esVoz) 0 else silencio + 1
                if (silencio >= FIN_SILENCIO || marcos >= MAX_MARCOS) {
                    val util = (marcos - silencio) * 0.02f
                    if (util >= MIN_UTIL) al.frase(voz.toByteArray(), durante) else al.descartada(durante)
                    enVoz = false; silencio = 0; voz.reset()
                }
            }
        } finally {
            try { rec.stop() } catch (_: Exception) {}
            rec.release(); aec?.release(); ns?.release()
        }
    }
}
