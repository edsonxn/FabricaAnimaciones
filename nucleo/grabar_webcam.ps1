# Graba la webcam HD 4MP con su microfono (15-dic-2026) y, con -EnVivo, saca del MISMO ffmpeg un en vivo HLS (540p) para el
# puente privado (nucleo/webcam_vivo.py + cloudflared). La camara solo se puede abrir una vez: por eso todo sale de un ffmpeg.
# Si la camara falla (15-dic 14:47: "I/O error" a los 5 min), espera 5 s y sigue en una PARTE nueva hasta la hora de fin.
# Uso: powershell -ExecutionPolicy Bypass -File nucleo\grabar_webcam.ps1 [-Horas 2] [-EnVivo]
# Parar antes: nucleo\parar_webcam.ps1 (o q / Ctrl+C en su ventana). Cada parte es .mkv: lo grabado sirve aunque se corte.
param([double]$Horas = 2, [switch]$EnVivo, [string]$Carpeta = "C:\Users\jaire\Videos\Webcam")
New-Item -ItemType Directory -Force $Carpeta | Out-Null
$vivo = Join-Path $Carpeta "_vivo"
$base = "webcam_" + (Get-Date -Format "yyyy-MM-dd_HH-mm")
$fin = (Get-Date).AddHours($Horas)
$video = '@device_pnp_\\?\usb#vid_1bcf&pid_2281&mi_00#7&35fb1a3b&1&0000#{65e8773d-8f56-11d0-a3b9-00a0c9223196}\global'
$audio = '@device_cm_{33D9A762-90C8-11D0-BD43-00A0C911CE86}\wave_{ED3825E3-41DA-498A-AE8C-947F3B0BF1E9}'
$parte = 1
Write-Host "Grabando hasta $($fin.ToString('HH:mm')) en $Carpeta\$base*.mkv"
while ((Get-Date) -lt $fin) {
  $seg = [int]($fin - (Get-Date)).TotalSeconds
  if ($seg -lt 5) { break }
  $archivo = Join-Path $Carpeta ($base + "_parte" + $parte + ".mkv")
  $a = @("-hide_banner", "-loglevel", "warning", "-stats",
         "-f", "dshow", "-rtbufsize", "512M", "-vcodec", "mjpeg", "-video_size", "1920x1080", "-framerate", "30",
         "-i", "video=$($video):audio=$($audio)", "-t", "$seg")
  if ($EnVivo) {
    if (Test-Path $vivo) { Remove-Item "$vivo\*" -Force -ErrorAction SilentlyContinue } else { New-Item -ItemType Directory $vivo | Out-Null }
    $a += @("-filter_complex", "[0:v]split=2[g][v];[v]scale=-2:540,fps=15[w]",
            "-map", "[g]", "-map", "0:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "27", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "128k", $archivo,
            "-map", "[w]", "-map", "0:a", "-c:v", "libx264", "-preset", "veryfast", "-tune", "zerolatency", "-b:v", "900k",
            "-maxrate", "1200k", "-bufsize", "1800k", "-g", "30", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "64k", "-ac", "1",
            "-f", "hls", "-hls_time", "2", "-hls_list_size", "8", "-hls_flags", "delete_segments+omit_endlist",
            (Join-Path $vivo "vivo.m3u8"))
  } else {
    $a += @("-c:v", "libx264", "-preset", "veryfast", "-crf", "27", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", $archivo)
  }
  Write-Host "Parte $parte -> $archivo ($seg s)"
  & C:\ffmpeg\bin\ffmpeg.exe @a
  if ((Get-Date) -lt $fin.AddSeconds(-5)) { Write-Host "La camara se corto; reintento en 5 s"; Start-Sleep 5; $parte++ }
}
Write-Host "Listo: $Carpeta\$base*.mkv"
