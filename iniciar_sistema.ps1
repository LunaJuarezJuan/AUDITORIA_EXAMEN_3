Write-Host "=====================================" -ForegroundColor Cyan
Write-Host "  INICIANDO CORPORATE EPIS PILOT" -ForegroundColor Cyan
Write-Host "=====================================" -ForegroundColor Cyan

Write-Host "`n[1/5] Verificando Ollama..." -ForegroundColor Yellow
$ollamaCheck = ollama list 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: Ollama no está corriendo" -ForegroundColor Red
    Write-Host "Inicia Ollama y vuelve a intentar" -ForegroundColor Red
    exit 1
}

if ($ollamaCheck -notmatch "smollm:360m") {
    Write-Host "Modelo smollm:360m no encontrado. Descargando..." -ForegroundColor Yellow
    ollama pull smollm:360m
}
Write-Host "✓ Ollama OK" -ForegroundColor Green

Write-Host "`n[2/5] Limpiando contenedores anteriores..." -ForegroundColor Yellow
docker-compose down -v
Write-Host "✓ Limpieza completada" -ForegroundColor Green

Write-Host "`n[3/5] Construyendo imágenes Docker..." -ForegroundColor Yellow
docker-compose build --no-cache
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: Falló la construcción" -ForegroundColor Red
    exit 1
}
Write-Host "✓ Imágenes construidas" -ForegroundColor Green

Write-Host "`n[4/5] Iniciando servicios..." -ForegroundColor Yellow
docker-compose up -d
Write-Host "✓ Servicios iniciados" -ForegroundColor Green

Write-Host "`n[5/5] Verificando estado de servicios..." -ForegroundColor Yellow
Start-Sleep -Seconds 10

$containers = docker ps --format "{{.Names}}"
$expectedContainers = @("backend", "frontend", "ollama")
$allRunning = $true

foreach ($expected in $expectedContainers) {
    $found = $containers | Where-Object { $_ -match $expected }
    if ($found) {
        Write-Host "✓ $expected corriendo" -ForegroundColor Green
    } else {
        Write-Host "✗ $expected NO está corriendo" -ForegroundColor Red
        $allRunning = $false
    }
}

if ($allRunning) {
    Write-Host "`n=====================================" -ForegroundColor Green
    Write-Host "  SISTEMA LISTO ✓" -ForegroundColor Green
    Write-Host "=====================================" -ForegroundColor Green
    Write-Host "`nAccede a:" -ForegroundColor Cyan
    Write-Host "  Frontend: http://localhost:5173" -ForegroundColor White
    Write-Host "  API Docs: http://localhost:8000/docs" -ForegroundColor White
    Write-Host "`nPara ver logs:" -ForegroundColor Yellow
    Write-Host "  docker-compose logs -f" -ForegroundColor White
} else {
    Write-Host "`nERROR: Algunos servicios no iniciaron" -ForegroundColor Red
    Write-Host "Ver logs con: docker-compose logs" -ForegroundColor Yellow
}
