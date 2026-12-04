package com.profeta.movil

import android.content.Context
import android.media.AudioAttributes
import android.media.MediaPlayer
import android.os.Handler
import android.os.Looper
import java.io.File

/** Fila de frases del Profeta (mp3), una tras otra, como llamada (para que la cancelación de eco las reconozca). */
class Voz(private val ctx: Context, private val alVaciarse: () -> Unit, private val alCambiar: (Boolean) -> Unit) {
    private val main = Handler(Looper.getMainLooper())
    private val cola = ArrayDeque<File>()
    private var mp: MediaPlayer? = null
    private var vol = 1f
    private var n = 0
    var sonando = false
        private set

    fun encolar(mp3: ByteArray) {
        val f = File(ctx.cacheDir, "voz_${n++ % 32}.mp3")
        f.writeBytes(mp3)
        main.post { cola.addLast(f); if (mp == null) siguiente() }
    }

    private fun siguiente() {
        val f = cola.removeFirstOrNull()
        if (f == null) {
            if (sonando) { sonando = false; vol = 1f; alCambiar(false); alVaciarse() }
            return
        }
        val p = MediaPlayer()
        try {
            p.setAudioAttributes(AudioAttributes.Builder()
                .setUsage(AudioAttributes.USAGE_VOICE_COMMUNICATION)
                .setContentType(AudioAttributes.CONTENT_TYPE_SPEECH).build())
            p.setDataSource(f.absolutePath)
            p.setOnCompletionListener { it.release(); if (mp === it) mp = null; siguiente() }
            p.setOnErrorListener { m, _, _ -> m.release(); if (mp === m) mp = null; siguiente(); true }
            p.prepare()
            p.setVolume(vol, vol)
            p.start()
            mp = p
            if (!sonando) { sonando = true; alCambiar(true) }
        } catch (e: Exception) {
            p.release(); mp = null; siguiente()
        }
    }

    /** Edson le habló encima: se calla todo lo que tenía en fila. */
    fun callar() = main.post {
        cola.clear()
        mp?.let { try { it.stop() } catch (_: Exception) {}; it.release() }
        mp = null; vol = 1f
        if (sonando) { sonando = false; alCambiar(false) }
    }

    /** Empezó a hablar Edson mientras el Profeta habla: baja el volumen hasta saber si era su eco. */
    fun bajar() = main.post { vol = 0.18f; mp?.setVolume(vol, vol) }

    fun subir() = main.post { vol = 1f; mp?.setVolume(vol, vol) }
}
