# Para la grabacion de la webcam (el bucle de grabar_webcam.ps1 y su ffmpeg) y/o cierra el puente en vivo.
# Solo toca procesos cuyo comando nombra la webcam: los ffmpeg de los renders y los python del panel no se tocan.
#   parar_webcam.ps1            -> para grabacion + puente
#   parar_webcam.ps1 -SoloPuente -> cierra el puente (tunel ngrok "webcam" + webcam_vivo.py); la grabacion sigue
param([switch]$SoloPuente)
$todos = Get-CimInstance Win32_Process
$puente = $todos | Where-Object { ($_.Name -eq 'cloudflared.exe' -and $_.CommandLine -like '*127.0.0.1:8790*') -or
                                  ($_.Name -like 'python*' -and $_.CommandLine -like '*webcam_vivo.py*') }
$graba = $todos | Where-Object { ($_.Name -like 'powershell*' -and $_.CommandLine -like '*grabar_webcam.ps1*') -or
                                 ($_.Name -eq 'ffmpeg.exe' -and $_.CommandLine -like '*Videos\Webcam*') }
# el puente sale por el ngrok del panel remoto (tunel extra "webcam"): se quita SOLO ese tunel, el del panel sigue
try { Invoke-RestMethod -Method Delete http://127.0.0.1:4040/api/tunnels/webcam | Out-Null; Write-Host 'Tunel ngrok webcam cerrado.' } catch { }
$lista = if ($SoloPuente) { $puente } else { @($graba) + @($puente) }
if (-not $lista) { Write-Host "No hay nada de la webcam corriendo."; exit }
$lista | Where-Object { $_ } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue; Write-Host "Parado: $($_.Name) (pid $($_.ProcessId))" }
