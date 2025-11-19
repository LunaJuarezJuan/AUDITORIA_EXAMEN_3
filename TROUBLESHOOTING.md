# SOLUCIÓN DE PROBLEMAS - TROUBLESHOOTING

## ❌ PROBLEMA: Solo Ollama está corriendo

### Síntoma
```powershell
docker ps
# Solo muestra: auditoriahelpdeskia-ollama-1
# Faltan: backend-1, frontend-1, proxy-1
```

---

## DIAGNÓSTICO

### Paso 1: Ver todos los contenedores (incluidos fallidos)

```powershell
docker ps -a
```

**Busca contenedores con STATUS:**
- `Exited (1)` → Error al iniciar
- `Exited (0)` → Se detuvo limpiamente
- `Restarting` → Reiniciándose constantemente

---

### Paso 2: Ver logs de cada servicio

```powershell
# Logs del backend
docker-compose logs backend

# Logs del frontend  
docker-compose logs frontend

# Logs del proxy
docker-compose logs proxy
```

---

## SOLUCIONES COMUNES

### Solución A: Reiniciar desde cero

```powershell
# 1. Detener todo
docker-compose down

# 2. Limpiar contenedores
docker-compose rm -f

# 3. Limpiar volúmenes (CUIDADO: borra datos)
docker-compose down -v

# 4. Reconstruir e iniciar
docker-compose up --build
```

---

### Solución B: Verificar puertos ocupados

```powershell
# Verificar puerto 8000 (backend)
netstat -ano | findstr :8000

# Verificar puerto 5173 (frontend/proxy)
netstat -ano | findstr :5173

# Si están ocupados, matar proceso:
taskkill /PID [NUMERO] /F
```

---

### Solución C: Verificar logs del backend

**Error común 1: ChromaDB no inicializado**
```
ERROR: Could not find chroma_db directory
```

**Solución:**
```powershell
docker-compose exec backend python ingest.py
```

---

**Error común 2: Ollama no accesible**
```
ERROR: Could not connect to Ollama at host.docker.internal:11434
```

**Solución:**
```powershell
# Verificar que Ollama local está corriendo
ollama list

# Reiniciar servicio Ollama
# Windows: Buscar "Ollama" en servicios y reiniciar
```

---

**Error común 3: Modelo no encontrado**
```
ERROR: Model smollm:360m not found
```

**Solución:**
```powershell
# Cargar modelo en Ollama del contenedor
docker-compose exec ollama ollama pull smollm:360m

# O en tu Ollama local
ollama pull smollm:360m
```

---

### Solución D: Levantar servicios uno por uno

```powershell
# Terminal 1: Solo Ollama
docker-compose up ollama

# Terminal 2: Solo Backend (después que Ollama esté listo)
docker-compose up backend

# Terminal 3: Solo Frontend (después que Backend esté listo)
docker-compose up frontend

# Terminal 4: Solo Proxy
docker-compose up proxy

# Si todos funcionan, entonces:
# Ctrl+C en todas las terminales
docker-compose down
docker-compose up
```

---

### Solución E: Verificar configuración de red Docker

```powershell
# Ver redes Docker
docker network ls

# Inspeccionar la red del proyecto
docker network inspect auditoriahelpdeskia_default

# Recrear red si es necesario
docker-compose down
docker network prune
docker-compose up
```

---

### Solución F: Verificar espacio en disco

```powershell
# Ver espacio usado por Docker
docker system df

# Limpiar espacio (CUIDADO: elimina imágenes no usadas)
docker system prune

# Limpiar TODO (incluyendo volúmenes)
docker system prune -a --volumes
```

---

## ERRORES ESPECÍFICOS Y SOLUCIONES

### Error: "bind: address already in use"

```
Error: bind: An attempt was made to access a socket in a way 
forbidden by its access permissions. 0.0.0.0:8000
```

**Solución:**
```powershell
# Encontrar qué proceso usa el puerto
netstat -ano | findstr :8000

# Matar el proceso
taskkill /PID [NUMERO] /F

# Reintentar
docker-compose up
```

---

### Error: "no such file or directory"

```
Error: COPY failed: file not found in build context
```

**Solución:**
```powershell
# Verificar que estás en el directorio correcto
pwd
# Debe mostrar: ...\AuditoriaHelpDeskIA

# Verificar estructura
ls backend
ls frontend

# Reconstruir desde cero
docker-compose build --no-cache
docker-compose up
```

---

### Error: "permission denied"

```
Error: Got permission denied while trying to connect to the Docker daemon
```

**Solución:**
```powershell
# Ejecutar PowerShell como Administrador
# Luego reintentar:
docker-compose up
```

---

## COMANDO DE DIAGNÓSTICO COMPLETO

Ejecuta este comando y guarda el output:

```powershell
# Diagnóstico completo
$timestamp = Get-Date -Format "yyyyMMdd_HHmmss"
$logFile = "diagnostico_$timestamp.txt"

Write-Output "=== DIAGNÓSTICO DEL SISTEMA ===" | Out-File $logFile
Write-Output "`n1. CONTENEDORES:" | Out-File $logFile -Append
docker ps -a | Out-File $logFile -Append

Write-Output "`n2. IMÁGENES:" | Out-File $logFile -Append
docker images | Out-File $logFile -Append

Write-Output "`n3. REDES:" | Out-File $logFile -Append
docker network ls | Out-File $logFile -Append

Write-Output "`n4. VOLÚMENES:" | Out-File $logFile -Append
docker volume ls | Out-File $logFile -Append

Write-Output "`n5. LOGS BACKEND:" | Out-File $logFile -Append
docker-compose logs backend | Out-File $logFile -Append

Write-Output "`n6. LOGS FRONTEND:" | Out-File $logFile -Append
docker-compose logs frontend | Out-File $logFile -Append

Write-Output "`n7. PUERTOS EN USO:" | Out-File $logFile -Append
netstat -ano | Select-String "8000|5173|11434" | Out-File $logFile -Append

Write-Output "`nDiagnóstico guardado en: $logFile"
notepad $logFile
```

---

## SOLUCIÓN RÁPIDA (RECOMENDADA)

Si nada funciona, ejecuta esto:

```powershell
# RESET COMPLETO
docker-compose down -v
docker system prune -f
docker-compose build --no-cache
docker-compose up

# Espera 2-3 minutos
# Luego verifica:
docker ps
```

Deberías ver 4 contenedores corriendo.

---

## ¿QUÉ HACER AHORA?

1. Ejecuta: `docker ps -a` y pégame el resultado
2. Ejecuta: `docker-compose logs backend` y pégame los últimos 50 líneas
3. Te diré exactamente cuál es el problema y cómo solucionarlo
