Write-Host "===== DIAGNÓSTICO DEL SISTEMA =====" -ForegroundColor Cyan

Write-Host "`n[1] Verificando contenedores..." -ForegroundColor Yellow
docker ps --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"

Write-Host "`n[2] Probando conexión a Ollama desde backend..." -ForegroundColor Yellow
docker-compose exec backend curl -s http://ollama:11434/api/tags | Select-String "models"

Write-Host "`n[3] Verificando modelo en Ollama del contenedor..." -ForegroundColor Yellow
docker-compose exec ollama ollama list

Write-Host "`n[4] Probando endpoint directo..." -ForegroundColor Yellow
try {
    $response = Invoke-WebRequest -Uri "http://localhost:8000/ask?question=test" -ErrorAction Stop
    Write-Host "Status Code: $($response.StatusCode)" -ForegroundColor Green
    Write-Host "Response: $($response.Content)" -ForegroundColor White
} catch {
    Write-Host "ERROR: $($_.Exception.Message)" -ForegroundColor Red
}

Write-Host "`n[5] Últimos 20 logs del backend con errores..." -ForegroundColor Yellow
docker-compose logs backend --tail=20 | Select-String -Pattern "error|Error|ERROR|Exception|Traceback"

Write-Host "`n[6] Verificando ChromaDB..." -ForegroundColor Yellow
docker-compose exec backend ls -la chroma_db

Write-Host "`n===== FIN DEL DIAGNÓSTICO =====" -ForegroundColor Cyan
