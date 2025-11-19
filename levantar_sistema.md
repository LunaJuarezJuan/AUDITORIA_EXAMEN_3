# GUÍA RÁPIDA - LEVANTAR EL SISTEMA

## Estado Actual ✅

- ✅ Modelo configurado: **smollm:360m**
- ✅ docker-compose.yml correcto
- ✅ backend/main.py modificado
- ✅ Base de conocimiento con 6 documentos
- ✅ Ollama con smollm:360m instalado

---

## PASO 1: Verificar Ollama

```bash
# Verificar que Ollama está corriendo
ollama list

# Deberías ver:
# NAME            ID              SIZE    MODIFIED
# smollm:360m     ...             ...     ...
```

**Si no aparece el modelo:**
```bash
ollama pull smollm:360m
```

---

## PASO 2: Levantar el Sistema con Docker

```bash
# Desde la raíz del proyecto
docker-compose up --build
```

**Espera a ver estos mensajes:**
- ✅ `backend_1   | INFO:     Started server process`
- ✅ `backend_1   | INFO:     Uvicorn running on http://0.0.0.0:8000`
- ✅ `frontend_1  | VITE ... ready in ... ms`

---

## PASO 3: Verificar Servicios

### Backend API
```bash
# En otra terminal
curl http://localhost:8000/docs
```
O abrir en navegador: http://localhost:8000/docs

### Frontend
Abrir en navegador: http://localhost:5173

---

## PASO 4: Prueba Funcional Completa

### 4.1 Probar Pregunta General

1. Ir a http://localhost:5173
2. Escribir: **"¿Qué es ACME?"**
3. Esperar respuesta del bot (debe usar información de los PDFs)

### 4.2 Probar Reporte de Problema

1. Escribir: **"Tengo un problema con mi red"**
2. El bot debe ofrecer una solución
3. Responder: **"No funcionó"**
4. Debe aparecer opción para crear ticket

### 4.3 Crear Ticket

1. Click en **"Crear Ticket"**
2. Llenar formulario
3. Enviar
4. Verificar mensaje de confirmación

### 4.4 Verificar en Base de Datos

```bash
# Acceder al contenedor del backend
docker-compose exec backend bash

# Dentro del contenedor
sqlite3 tickets.db "SELECT * FROM tickets;"

# Salir
exit
```

**Deberías ver el ticket registrado con:**
- ID
- Descripción
- Estado (open/pending)

---

## PASO 5: Capturar Evidencias

### Screenshots a capturar:

1. **Terminal con servicios corriendo**
   ```bash
   # Captura de: docker-compose up
   ```

2. **Frontend funcionando**
   - Captura de http://localhost:5173

3. **Conversación con el bot**
   - Pregunta general con respuesta
   - Reporte de problema
   - Creación de ticket

4. **Base de datos**
   ```bash
   sqlite3 backend/tickets.db "SELECT * FROM tickets;"
   ```

5. **API Docs**
   - http://localhost:8000/docs

6. **Logs del backend**
   ```bash
   docker-compose logs backend | tail -50
   ```

### Guardar evidencias en:
```
evidencias/
├── 01_docker_compose_running.png
├── 02_frontend_interfaz.png
├── 03_conversacion_pregunta.png
├── 04_conversacion_problema.png
├── 05_crear_ticket.png
├── 06_ticket_en_bd.png
├── 07_api_docs.png
├── 08_logs_backend.txt
└── 09_flujo_completo.mp4 (opcional)
```

---

## PASO 6: Detener el Sistema

```bash
# Ctrl+C para detener
# O en otra terminal:
docker-compose down

# Para limpiar todo (incluyendo volúmenes):
docker-compose down -v
```

---

## Troubleshooting

### Error: "Port 8000 already in use"
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID [PID] /F

# Linux/Mac
lsof -i :8000
kill -9 [PID]
```

### Error: "Ollama connection refused"
```bash
# Verificar que Ollama está corriendo
ollama serve

# En otra terminal
ollama list
```

### Error: "ChromaDB not found"
```bash
# Reconstruir backend
docker-compose build backend
docker-compose up backend
```

---

## Verificación Final ✅

Antes de llamar al docente, verificar:

- [ ] Frontend carga en http://localhost:5173
- [ ] Backend responde en http://localhost:8000/docs
- [ ] Bot responde preguntas generales
- [ ] Bot maneja reportes de problemas
- [ ] Se pueden crear tickets
- [ ] Tickets se guardan en SQLite
- [ ] Todas las evidencias capturadas
- [ ] Sistema funciona al 100%

---

## ¡SISTEMA LISTO! 🎉

El sistema está completamente funcional con **smollm:360m**.

**Siguiente paso**: Crear el Informe de Auditoría en `readme.md`
