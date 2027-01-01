@echo off
title Priyadarshi Edutech Current Affairs Portal - Local Server
cd /d "%~dp0"
echo ====================================================================
echo   Priyadarshi Edutech Current Affairs Portal (Local Offline Server)
echo ====================================================================
echo.
echo   Keep this black window OPEN while reading PDFs offline.
echo   Portal URL: http://localhost:8000/index.html
echo.

where python >nul 2>&1
if %errorlevel%==0 (
  echo [OK] Starting local server with Python...
  start "" http://localhost:8000/index.html
  python -m http.server 8000
  goto :end
)

where py >nul 2>&1
if %errorlevel%==0 (
  echo [OK] Starting local server with Python Launcher...
  start "" http://localhost:8000/index.html
  py -m http.server 8000
  goto :end
)

echo [OK] Python not found - starting built-in Windows PowerShell server...
start "" http://localhost:8000/index.html
powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "$root = (Get-Location).Path; " ^
  "$listener = New-Object System.Net.HttpListener; " ^
  "$listener.Prefixes.Add('http://localhost:8000/'); " ^
  "$listener.Start(); " ^
  "Write-Host 'Server running at http://localhost:8000/ - Press Ctrl+C to stop.' -ForegroundColor Green; " ^
  "$mime = @{ '.html'='text/html; charset=utf-8'; '.htm'='text/html; charset=utf-8'; '.js'='application/javascript; charset=utf-8'; '.json'='application/json; charset=utf-8'; '.css'='text/css; charset=utf-8'; '.pdf'='application/pdf'; '.svg'='image/svg+xml'; '.png'='image/png'; '.jpg'='image/jpeg'; '.ico'='image/x-icon' }; " ^
  "try { while ($listener.IsListening) { " ^
  "  $ctx = $listener.GetContext(); " ^
  "  $rel = [System.Uri]::UnescapeDataString($ctx.Request.Url.AbsolutePath.TrimStart('/')); " ^
  "  if ([string]::IsNullOrEmpty($rel)) { $rel = 'index.html' }; " ^
  "  $full = Join-Path $root ($rel -replace '/', '\'); " ^
  "  if ((Test-Path $full) -and -not (Get-Item $full).PSIsContainer) { " ^
  "    $ext = [System.IO.Path]::GetExtension($full).ToLower(); " ^
  "    $ctx.Response.ContentType = if ($mime.ContainsKey($ext)) { $mime[$ext] } else { 'application/octet-stream' }; " ^
  "    $bytes = [System.IO.File]::ReadAllBytes($full); " ^
  "    $ctx.Response.ContentLength64 = $bytes.Length; " ^
  "    $ctx.Response.OutputStream.Write($bytes, 0, $bytes.Length); " ^
  "  } else { $ctx.Response.StatusCode = 404 }; " ^
  "  $ctx.Response.OutputStream.Close(); " ^
  "} } finally { $listener.Stop() }"

:end
pause
