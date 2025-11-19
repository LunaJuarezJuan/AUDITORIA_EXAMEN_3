# CHECKLIST DE VERIFICACIÓN DEL SISTEMA

## ✅ SISTEMA LEVANTADO EXITOSAMENTE

Según los logs, el sistema se construyó correctamente:
- ✅ Backend build completado (531.8s)
- ✅ Frontend build completado
- ✅ Ollama container iniciado
- ✅ Todos los servicios corriendo

---

## PASOS INMEDIATOS

### 1. Verificar que los servicios están respondiendo

Abre **NUEVA terminal PowerShell** (deja la otra corriendo con Docker) y ejecuta:

```powershell
# Verificar servicios Docker
docker ps

# Deberías ver 4 contenedores corriendo:
# - auditoriahelpdeskia-backend-1
# - auditoriahelpdeskia-frontend-1
# - auditoriahelpdeskia-ollama-1
# - auditoriahelpdeskia-proxy-1
```

📸 **CAPTURA EVIDENCIA 06**: Screenshot de `docker ps`

---

### 2. Verificar Backend

```powershell
# Probar que el backend responde
curl http://localhost:8000/docs

# O simplemente abrir en navegador:
# http://localhost:8000/docs
```

📸 **CAPTURA EVIDENCIA 09**: Screenshot de http://localhost:8000/docs

---

### 3. Verificar Frontend

```powershell
# Abrir en navegador
start http://localhost:5173
```

📸 **CAPTURA EVIDENCIA 08**: Screenshot de http://localhost:5173

---

## PRUEBAS FUNCIONALES

### Prueba 1: Pregunta General

1. En http://localhost:5173
2. Escribir: **"¿Qué es ACME?"**
3. Esperar respuesta (puede tardar 10-30 segundos la primera vez)

📸 **CAPTURA EVIDENCIA 10**: Screenshot de la conversación

---

### Prueba 2: Reporte de Problema

1. Nueva pregunta: **"Tengo problemas con mi red WiFi, no me conecto"**
2. El bot debe ofrecer una solución

📸 **CAPTURA EVIDENCIA 11**: Screenshot de la solución

---

### Prueba 3: Crear Ticket

1. Responder: **"No funcionó, el problema persiste"**
2. El bot debe ofrecer crear ticket
3. Crear el ticket con descripción

📸 **CAPTURA EVIDENCIA 13 y 14**: Screenshots del formulario y confirmación

---

### Prueba 4: Verificar en Base de Datos

```powershell
# Método 1: Dentro del contenedor
docker-compose exec backend sqlite3 tickets.db "SELECT * FROM tickets;"

# Método 2: Si el anterior no funciona
docker-compose exec backend bash
# Dentro del contenedor:
sqlite3 tickets.db
SELECT * FROM tickets;
.exit
exit
```

📸 **CAPTURA EVIDENCIA 15**: Screenshot de los tickets en la BD

---

## EXPORTAR LOGS

```powershell
# Crear carpetas si no existen
mkdir evidencias\logs -Force

# Exportar logs del backend
docker-compose logs backend > evidencias\logs\07_backend_logs.txt

# Exportar logs del frontend
docker-compose logs frontend > evidencias\logs\20_frontend_logs.txt

# Exportar logs de ollama
docker-compose logs ollama > evidencias\logs\ollama_logs.txt
```

---

## CHECKLIST FINAL

Marca cada ítem completado:

- [ ] ✅ Docker ps muestra 4 contenedores corriendo
- [ ] ✅ Backend responde en http://localhost:8000/docs
- [ ] ✅ Frontend carga en http://localhost:5173
- [ ] ✅ Bot responde preguntas generales
- [ ] ✅ Bot ofrece soluciones a problemas
- [ ] ✅ Se puede crear un ticket
- [ ] ✅ Ticket se registra en SQLite
- [ ] ✅ Logs exportados
- [ ] ✅ Mínimo 8 evidencias capturadas

---

## SI HAY PROBLEMAS

### Backend no responde
```powershell
# Ver logs del backend
docker-compose logs backend

# Buscar errores
docker-compose logs backend | Select-String "ERROR"
```

### Frontend muestra error
```powershell
# Ver logs del frontend
docker-compose logs frontend
```

### Ollama no carga el modelo
```powershell
# Verificar que Ollama está corriendo
docker-compose logs ollama

# Si es necesario, cargar el modelo manualmente
docker-compose exec ollama ollama pull smollm:360m
```

---

## SIGUIENTE PASO

Una vez completado el checklist:

1. ✅ Organizar todas las evidencias en carpetas
2. ✅ Verificar que tienes al menos 8 evidencias
3. ✅ Preparar para crear el Informe de Auditoría
4. ✅ Llamar al docente para verificación

---

## COMANDOS ÚTILES

```powershell
# Ver estado de contenedores
docker ps

# Ver logs en tiempo real
docker-compose logs -f backend

# Ver uso de recursos
docker stats

# Reiniciar un servicio específico
docker-compose restart backend

# Detener todo
docker-compose down
```
