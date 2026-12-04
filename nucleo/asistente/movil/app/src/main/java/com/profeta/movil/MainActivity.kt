package com.profeta.movil

import android.Manifest
import android.content.pm.PackageManager
import android.graphics.BitmapFactory
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.imePadding
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.lazy.rememberLazyListState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.KeyboardActions
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.Send
import androidx.compose.material.icons.filled.Close
import androidx.compose.material.icons.filled.Headset
import androidx.compose.material.icons.filled.Mic
import androidx.compose.material.icons.filled.MicOff
import androidx.compose.material.icons.filled.PowerSettingsNew
import androidx.compose.material.icons.filled.VolumeUp
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.OutlinedTextFieldDefaults
import androidx.compose.material3.Text
import androidx.compose.material3.darkColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.produceState
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.ImageBitmap
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.ImeAction
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.core.content.ContextCompat
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import org.json.JSONObject

private val FONDO = Color(0xFF0E0B16)
private val PANEL = Color(0xFF1A1526)
private val BORDE = Color(0xFF2E2640)
private val ORO = Color(0xFFE8C46A)
private val VIOLETA = Color(0xFF7A5CFF)
private val TEXTO = Color(0xFFEDE8F7)
private val TENUE = Color(0xFF8C84A3)

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        val prefs = Prefs(this)
        setContent {
            MaterialTheme(colorScheme = darkColorScheme(primary = ORO, background = FONDO, surface = PANEL)) {
                var emparejado by remember { mutableStateOf(prefs.clave != null) }
                val permisos = rememberLauncherForActivityResult(ActivityResultContracts.RequestMultiplePermissions()) { r ->
                    if (r[Manifest.permission.RECORD_AUDIO] == true && emparejado) ProfetaService.encender(this)
                }
                LaunchedEffect(emparejado) {
                    val faltan = listOf(Manifest.permission.RECORD_AUDIO, Manifest.permission.POST_NOTIFICATIONS,
                        Manifest.permission.BLUETOOTH_CONNECT)
                        .filter { ContextCompat.checkSelfPermission(this@MainActivity, it) != PackageManager.PERMISSION_GRANTED }
                    if (faltan.isNotEmpty()) permisos.launch(faltan.toTypedArray())
                    else if (emparejado && (prefs.encendido || ProfetaService.vivo == null)) ProfetaService.encender(this@MainActivity)
                }
                Box(Modifier.fillMaxSize().background(FONDO)) {
                    if (!emparejado) Emparejar(prefs) { emparejado = true; ProfetaService.encender(this@MainActivity) }
                    else Principal(prefs)
                }
            }
        }
    }
}

@Composable
private fun Emparejar(prefs: Prefs, listo: () -> Unit) {
    val ctx = androidx.compose.ui.platform.LocalContext.current
    val scope = rememberCoroutineScope()
    var msg by remember { mutableStateOf("Conéctate al wifi de la casa (el mismo de la PC) y toca Emparejar. Solo se hace una vez: después funciona desde cualquier lado.") }
    var ocupado by remember { mutableStateOf(false) }
    Column(Modifier.fillMaxSize().statusBarsPadding().padding(28.dp), verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally) {
        Orbe("dormido", 0f, false, Modifier.size(150.dp)) {}
        Spacer(Modifier.height(24.dp))
        Text("Profeta", color = ORO, fontSize = 34.sp, fontWeight = FontWeight.Bold)
        Spacer(Modifier.height(12.dp))
        Text(msg, color = TEXTO, textAlign = TextAlign.Center, fontSize = 16.sp)
        Spacer(Modifier.height(28.dp))
        Button(onClick = {
            ocupado = true; msg = "Buscando la PC en el wifi…"
            scope.launch {
                val err = Red(ctx, prefs).emparejar()
                ocupado = false
                if (err == null) listo() else msg = err
            }
        }, enabled = !ocupado, colors = ButtonDefaults.buttonColors(containerColor = ORO, contentColor = FONDO),
            modifier = Modifier.fillMaxWidth().height(54.dp)) {
            Text(if (ocupado) "Buscando…" else "Emparejar", fontSize = 18.sp, fontWeight = FontWeight.Bold)
        }
    }
}

@Composable
private fun Principal(prefs: Prefs) {
    val ctx = androidx.compose.ui.platform.LocalContext.current
    val conexion by Estado.conexion.collectAsState()
    val detalle by Estado.detalleConexion.collectAsState()
    val profeta by Estado.profeta.collectAsState()
    val nivel by Estado.nivel.collectAsState()
    val oyendo by Estado.oyendo.collectAsState()
    val mudo by Estado.mudo.collectAsState()
    val sonando by Estado.sonando.collectAsState()
    val mensajes by Estado.mensajes.collectAsState()
    val tarjetas by Estado.tarjetas.collectAsState()
    val pizarra by Estado.pizarra.collectAsState()
    val aviso by Estado.aviso.collectAsState()
    var texto by remember { mutableStateOf("") }
    var bocina by remember { mutableStateOf(prefs.bocina) }
    val lista = rememberLazyListState()
    LaunchedEffect(mensajes.size, mensajes.lastOrNull()?.texto) { if (mensajes.isNotEmpty()) lista.animateScrollToItem(mensajes.size - 1) }

    Column(Modifier.fillMaxSize().statusBarsPadding().navigationBarsPadding().imePadding()) {
        // ---- arriba: nombre, conexión, apagar
        Row(Modifier.fillMaxWidth().padding(horizontal = 16.dp, vertical = 8.dp), verticalAlignment = Alignment.CenterVertically) {
            Text("PROFETA", color = ORO, fontWeight = FontWeight.Bold, fontSize = 20.sp, letterSpacing = 3.sp)
            Spacer(Modifier.width(10.dp))
            val (txt, col) = when (conexion) {
                Estado.Conexion.CASA -> "🏠 En casa" to Color(0xFF3DDC97)
                Estado.Conexion.FUERA -> "🌐 Por internet" to Color(0xFF5AB4FF)
                Estado.Conexion.SIN_RED -> "✖ Sin internet" to Color(0xFFFF6B6B)
                Estado.Conexion.APAGADO -> "⏻ Apagado" to TENUE
                else -> "⏳ ${detalle.ifBlank { "Conectando…" }}" to ORO
            }
            Text(txt, color = col, fontSize = 13.sp, maxLines = 1, overflow = TextOverflow.Ellipsis,
                modifier = Modifier.weight(1f).clip(RoundedCornerShape(50)).background(col.copy(alpha = .12f))
                    .padding(horizontal = 10.dp, vertical = 4.dp))
            IconButton(onClick = {
                bocina = !bocina; ProfetaService.vivo?.cambiarBocina(bocina) ?: run { prefs.bocina = bocina }
            }) { Icon(if (bocina) Icons.Filled.VolumeUp else Icons.Filled.Headset, "bocina", tint = TENUE) }
            IconButton(onClick = {
                if (conexion == Estado.Conexion.APAGADO) ProfetaService.encender(ctx) else ProfetaService.apagar(ctx)
            }) { Icon(Icons.Filled.PowerSettingsNew, "apagar", tint = if (conexion == Estado.Conexion.APAGADO) ORO else TENUE) }
        }

        // ---- el orbe
        Column(Modifier.fillMaxWidth().padding(top = 4.dp, bottom = 6.dp), horizontalAlignment = Alignment.CenterHorizontally) {
            val estadoVisible = when {
                mudo -> "mudo"
                oyendo -> "oyendo"
                sonando -> "hablando"
                else -> profeta
            }
            Orbe(estadoVisible, nivel, conexion == Estado.Conexion.CASA || conexion == Estado.Conexion.FUERA, Modifier.size(132.dp)) {
                val s = ProfetaService.vivo ?: return@Orbe
                if (sonando || profeta == "hablando") s.callar() else s.accion("hablar")
            }
            Spacer(Modifier.height(6.dp))
            Text(when (estadoVisible) {
                "mudo" -> "Micrófono silenciado"
                "oyendo" -> "Te oigo…"
                "hablando" -> "Hablando · tócalo o háblale encima para callarlo"
                "pensando" -> "Pensando…"
                "escuchando" -> "Te escucho"
                "espera" -> "En espera · di «Profeta»"
                "dormido" -> "Dormido · di «Profeta» o toca el orbe"
                else -> estadoVisible
            }, color = TENUE, fontSize = 13.sp)
        }

        // ---- tarjetas: investigaciones y sesiones
        if (tarjetas.isNotEmpty()) {
            LazyRow(Modifier.fillMaxWidth().padding(bottom = 6.dp), contentPadding = androidx.compose.foundation.layout.PaddingValues(horizontal = 12.dp),
                horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                items(tarjetas, key = { it.clave }) { t -> TarjetaVista(t) }
            }
        }

        // ---- pizarra
        pizarra?.let { PizarraVista(it, Modifier.padding(horizontal = 12.dp, vertical = 4.dp)) }

        // ---- conversación
        LazyColumn(Modifier.weight(1f).fillMaxWidth(), state = lista,
            contentPadding = androidx.compose.foundation.layout.PaddingValues(12.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
            if (mensajes.isEmpty()) item {
                Text("Háblale o escríbele. Pídele lo que sea: «¿cómo va todo?», «investiga…», «abre una sesión para…». " +
                    "Mientras investiga puedes seguir platicando.", color = TENUE, fontSize = 14.sp, modifier = Modifier.padding(8.dp))
            }
            items(mensajes, key = { it.id }) { m -> Globo(m) }
        }

        aviso?.let {
            Text(it, color = Color(0xFFFFB86B), fontSize = 13.sp, modifier = Modifier.fillMaxWidth()
                .clickable { Estado.aviso.value = null }.background(Color(0x22FFB86B)).padding(10.dp))
        }

        // ---- abajo: escribir, informe, micrófono
        Row(Modifier.fillMaxWidth().padding(horizontal = 10.dp, vertical = 8.dp), verticalAlignment = Alignment.CenterVertically) {
            IconButton(onClick = { ProfetaService.vivo?.alternarMudo() ?: run { Estado.mudo.value = !mudo } },
                modifier = Modifier.clip(CircleShape).background(if (mudo) Color(0x33FF6B6B) else PANEL)) {
                Icon(if (mudo) Icons.Filled.MicOff else Icons.Filled.Mic, "micrófono", tint = if (mudo) Color(0xFFFF6B6B) else ORO)
            }
            Spacer(Modifier.width(8.dp))
            OutlinedTextField(value = texto, onValueChange = { texto = it }, modifier = Modifier.weight(1f),
                placeholder = { Text("Escríbele…", color = TENUE) }, maxLines = 4,
                keyboardOptions = KeyboardOptions(imeAction = ImeAction.Send),
                keyboardActions = KeyboardActions(onSend = { if (texto.isNotBlank()) { ProfetaService.vivo?.enviarTexto(texto.trim()); texto = "" } }),
                colors = OutlinedTextFieldDefaults.colors(focusedTextColor = TEXTO, unfocusedTextColor = TEXTO,
                    focusedBorderColor = VIOLETA, unfocusedBorderColor = BORDE, cursorColor = ORO),
                shape = RoundedCornerShape(22.dp))
            Spacer(Modifier.width(6.dp))
            if (texto.isNotBlank()) {
                IconButton(onClick = { ProfetaService.vivo?.enviarTexto(texto.trim()); texto = "" },
                    modifier = Modifier.clip(CircleShape).background(ORO)) {
                    Icon(Icons.AutoMirrored.Filled.Send, "enviar", tint = FONDO)
                }
            } else {
                Text("Informe", color = FONDO, fontWeight = FontWeight.Bold, fontSize = 14.sp,
                    modifier = Modifier.clip(RoundedCornerShape(20.dp)).background(ORO)
                        .clickable { ProfetaService.vivo?.enviarTexto("Profeta, dame un informe de todo: qué sesiones están trabajando, cuáles terminaron y qué esperan de mí.") }
                        .padding(horizontal = 14.dp, vertical = 12.dp))
            }
        }
    }
}

@Composable
private fun Orbe(estado: String, nivel: Float, conectado: Boolean, modifier: Modifier, alTocar: () -> Unit) {
    val pulso by rememberInfiniteTransition(label = "pulso").animateFloat(0f, 1f,
        infiniteRepeatable(tween(if (estado == "pensando") 900 else 2400), RepeatMode.Reverse), label = "p")
    val n by animateFloatAsState(nivel, tween(90), label = "n")
    val color = when {
        !conectado -> Color(0xFF4A4458)
        estado == "mudo" -> Color(0xFF6B5560)
        estado == "oyendo" -> Color(0xFF3DDC97)
        estado == "hablando" -> ORO
        estado == "pensando" -> VIOLETA
        estado == "escuchando" -> Color(0xFF5AB4FF)
        else -> Color(0xFF6E6390)
    }
    Canvas(modifier.clickable(onClick = alTocar)) {
        val r = size.minDimension / 2
        val c = Offset(size.width / 2, size.height / 2)
        val escala = 0.62f + 0.06f * pulso + 0.22f * n
        drawCircle(Brush.radialGradient(listOf(color.copy(alpha = .35f), Color.Transparent), c, r), r, c)
        drawCircle(color.copy(alpha = .25f), r * (escala + 0.12f), c)
        drawCircle(Brush.radialGradient(listOf(Color.White.copy(alpha = .9f), color, color.copy(alpha = .7f)),
            Offset(c.x - r * .18f, c.y - r * .22f), r * escala * 1.3f), r * escala, c)
    }
}

@Composable
private fun TarjetaVista(t: Estado.Tarjeta) {
    Column(Modifier.widthIn(max = 260.dp).clip(RoundedCornerShape(14.dp)).background(PANEL)
        .border(1.dp, if (t.vivo) VIOLETA.copy(alpha = .6f) else BORDE, RoundedCornerShape(14.dp)).padding(10.dp)) {
        Text("${t.icono} ${t.titulo}", color = TEXTO, fontSize = 13.sp, fontWeight = FontWeight.SemiBold, maxLines = 1, overflow = TextOverflow.Ellipsis)
        Text(t.detalle, color = TENUE, fontSize = 12.sp, maxLines = 2, overflow = TextOverflow.Ellipsis)
    }
}

@Composable
private fun Globo(m: Estado.Msg) {
    val mio = m.quien == "edson"
    Row(Modifier.fillMaxWidth(), horizontalArrangement = if (mio) Arrangement.End else Arrangement.Start) {
        Text(m.texto, color = if (m.tenue) TENUE else TEXTO, fontSize = 15.sp, lineHeight = 21.sp,
            modifier = Modifier.widthIn(max = 300.dp)
                .clip(RoundedCornerShape(topStart = 18.dp, topEnd = 18.dp, bottomStart = if (mio) 18.dp else 4.dp, bottomEnd = if (mio) 4.dp else 18.dp))
                .background(if (mio) VIOLETA.copy(alpha = if (m.tenue) .12f else .35f) else PANEL)
                .border(1.dp, if (mio) Color.Transparent else ORO.copy(alpha = .25f),
                    RoundedCornerShape(topStart = 18.dp, topEnd = 18.dp, bottomStart = if (mio) 18.dp else 4.dp, bottomEnd = if (mio) 4.dp else 18.dp))
                .padding(horizontal = 14.dp, vertical = 10.dp))
    }
}

/** Pizarra del Profeta en versión teléfono: título, números, barras como filas, lista, tabla y fotos. */
@Composable
private fun PizarraVista(p: JSONObject, modifier: Modifier) {
    Column(modifier.fillMaxWidth().clip(RoundedCornerShape(16.dp)).background(PANEL)
        .border(1.dp, ORO.copy(alpha = .4f), RoundedCornerShape(16.dp)).padding(12.dp)) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Text(p.optString("titulo"), color = ORO, fontWeight = FontWeight.Bold, fontSize = 16.sp, modifier = Modifier.weight(1f))
            Icon(Icons.Filled.Close, "cerrar", tint = TENUE, modifier = Modifier.size(22.dp).clickable { Estado.pizarra.value = null })
        }
        p.optString("subtitulo").takeIf { it.isNotBlank() }?.let { Text(it, color = TENUE, fontSize = 13.sp) }
        Spacer(Modifier.height(6.dp))
        val filas = mutableListOf<Pair<String, String>>()
        p.optJSONArray("numeros")?.let { a -> for (i in 0 until a.length()) a.optJSONObject(i)?.let {
            filas += it.optString("etiqueta") to (it.opt("valor")?.toString().orEmpty() + it.optString("nota").takeIf { n -> n.isNotBlank() }?.let { n -> " · $n" }.orEmpty())
        } }
        val et = p.optJSONArray("etiquetas")
        p.optJSONArray("series")?.optJSONObject(0)?.optJSONArray("valores")?.let { v ->
            for (i in 0 until minOf(v.length(), 12)) filas += (et?.optString(i) ?: "#${i + 1}") to v.opt(i).toString()
        }
        p.optJSONArray("items")?.let { a -> for (i in 0 until a.length()) a.optJSONObject(i)?.let {
            filas += (it.optString("icono", "•") + " " + it.optString("texto")) to it.optString("detalle")
        } }
        p.optJSONArray("filas")?.let { a -> for (i in 0 until a.length()) a.optJSONArray(i)?.let { f ->
            filas += f.optString(0) to (1 until f.length()).joinToString(" · ") { f.optString(it) }
        } }
        filas.take(12).forEach { (a, b) ->
            Row(Modifier.fillMaxWidth().padding(vertical = 2.dp)) {
                Text(a, color = TEXTO, fontSize = 13.sp, modifier = Modifier.weight(1f), maxLines = 2, overflow = TextOverflow.Ellipsis)
                if (b.isNotBlank()) Text(b, color = ORO, fontSize = 13.sp, textAlign = TextAlign.End, modifier = Modifier.widthIn(max = 160.dp))
            }
        }
        p.optJSONArray("imagenes")?.let { a ->
            LazyRow(horizontalArrangement = Arrangement.spacedBy(8.dp), modifier = Modifier.padding(top = 6.dp)) {
                items((0 until minOf(a.length(), 6)).toList()) { i ->
                    val im = a.optJSONObject(i) ?: return@items
                    FotoRemota(im.optString("url"), im.optString("texto"))
                }
            }
        }
        p.optString("nota").takeIf { it.isNotBlank() }?.let { Text(it, color = TENUE, fontSize = 11.sp, modifier = Modifier.padding(top = 4.dp)) }
    }
}

@Composable
private fun FotoRemota(url: String, pie: String) {
    val ctx = androidx.compose.ui.platform.LocalContext.current
    val img by produceState<ImageBitmap?>(null, url) {
        value = withContext(Dispatchers.IO) {
            Red(ctx, Prefs(ctx)).bajar(url)?.let { BitmapFactory.decodeByteArray(it, 0, it.size)?.asImageBitmap() }
        }
    }
    Column(Modifier.width(150.dp)) {
        Box(Modifier.size(150.dp, 96.dp).clip(RoundedCornerShape(10.dp)).background(BORDE)) {
            img?.let { Image(it, pie, contentScale = ContentScale.Crop, modifier = Modifier.fillMaxSize()) }
        }
        Text(pie, color = TENUE, fontSize = 11.sp, maxLines = 1, overflow = TextOverflow.Ellipsis)
    }
}
