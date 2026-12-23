# Starts llama-server in router mode: one endpoint on :8080, models swapped on demand.
# Models and per-model flags live in models\abliterated\presets.ini.
Stop-Process -Name llama-server -ErrorAction SilentlyContinue
Start-Sleep 2
Start-Process -FilePath "C:\Dev\local-llm\bin\llamacpp-b13638\llama-server.exe" `
  -ArgumentList '--models-preset "C:\Dev\local-llm\models\abliterated\presets.ini" --models-max 1 --port 8080' `
  -WorkingDirectory "C:\Dev\local-llm\bin\llamacpp-b13638" -WindowStyle Minimized
