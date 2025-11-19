Write-Host "=====================================" -ForegroundColor Cyan
Write-Host "  INICIO RÁPIDO - CORPORATE EPIS" -ForegroundColor Cyan
Write-Host "=====================================" -ForegroundColor Cyan

Write-Host "`n[1/3] Deteniendo contenedores anteriores..." -ForegroundColor Yellow
docker-compose down
Write-Host "✓ Contenedores detenidos" -ForegroundColor Green

Write-Host "`n[2/3] Iniciando servicios (sin rebuild)..." -ForegroundColor Yellow
docker-compose up -d
Write-Host "✓ Servicios iniciados" -ForegroundColor Green

Write-Host "`n[3/3] Verificando estado..." -ForegroundColor Yellow
Start-Sleep -Seconds 5

docker ps --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"

Write-Host "`n=====================================" -ForegroundColor Green
Write-Host "  Accede a:" -ForegroundColor Cyan
Write-Host "  Frontend: http://localhost:5173" -ForegroundColor White
Write-Host "  API Docs: http://localhost:8000/docs" -ForegroundColor White
Write-Host "`nPara ver logs:" -ForegroundColor Yellow
Write-Host "  docker-compose logs -f backend" -ForegroundColor White
Write-Host "=====================================" -ForegroundColor Green
