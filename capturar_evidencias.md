# GUÍA DE CAPTURA DE EVIDENCIAS

## ¿Qué son las evidencias?

Las evidencias son **pruebas visuales** de que el sistema funciona correctamente. Son capturas de pantalla, logs y archivos que demuestran cada funcionalidad del sistema durante la auditoría.

---

## PREPARACIÓN

### 1. Crear carpeta de evidencias

```bash
# Crear carpeta
mkdir evidencias

# Crear subcarpetas organizadas
mkdir evidencias\configuracion
mkdir evidencias\funcionamiento
mkdir evidencias\base_de_datos
mkdir evidencias\logs
```

---

## EVIDENCIAS A CAPTURAR

### GRUPO 1: Configuración del Sistema (ANTES de levantar)

#### 📸 Evidencia 01: Verificación de Ollama
**Archivo:** `evidencias/configuracion/01_ollama_modelo.png`

**Qué hacer:**
1. Abrir PowerShell
2. Ejecutar: `ollama list`
3. **Capturar pantalla** mostrando que `smollm:360m` está instalado

**Qué debe verse:**
```
NAME            ID              SIZE    MODIFIED
smollm:360m     abc123...       200MB   2 hours ago
```

---

#### 📸 Evidencia 02: Estructura del Proyecto
**Archivo:** `evidencias/configuracion/02_estructura_proyecto.png`

**Qué hacer:**
1. En PowerShell ejecutar: `tree /F`
2. O usar: `dir backend, frontend`
3. **Capturar pantalla** mostrando carpetas backend/, frontend/, docker-compose.yml

---

#### 📸 Evidencia 03: Configuración de main.py
**Archivo:** `evidencias/configuracion/03_main_py_modelo.png`

**Qué hacer:**
1. Abrir `backend/main.py` en editor
2. Buscar la línea con `model="smollm:360m"`
3. **Capturar pantalla** mostrando el código

**Qué debe verse:**
```python
llm = Ollama(model="smollm:360m")
```

---

#### 📸 Evidencia 04: docker-compose.yml
**Archivo:** `evidencias/configuracion/04_docker_compose.png`

**Qué hacer:**
1. Abrir `docker-compose.yml`
2. **Capturar pantalla** mostrando `MODEL_NAME=smollm:360m`

---

### GRUPO 2: Levantando el Sistema

#### 📸 Evidencia 05: Docker Compose Build
**Archivo:** `evidencias/funcionamiento/05_docker_build.png`

**Qué hacer:**
1. Ejecutar: `docker-compose up --build`
2. **Capturar pantalla** cuando se vean los mensajes:
   - `Building backend...`
   - `Building frontend...`
   - `Successfully built...`

---

#### 📸 Evidencia 06: Servicios Corriendo
**Archivo:** `evidencias/funcionamiento/06_servicios_running.png`

**Qué hacer:**
1. Esperar a que todos los servicios estén listos
2. **Capturar pantalla** mostrando:
   - `backend_1   | INFO: Uvicorn running on http://0.0.0.0:8000`
   - `frontend_1  | VITE ready in ... ms`
   - `ollama_1    | Ollama is running`

---

#### 📸 Evidencia 07: Logs del Backend
**Archivo:** `evidencias/logs/07_backend_startup_logs.txt`

**Qué hacer:**
1. En otra terminal ejecutar:
   ```bash
   docker-compose logs backend > evidencias/logs/07_backend_startup_logs.txt
   ```

---

### GRUPO 3: Frontend Funcionando

#### 📸 Evidencia 08: Interfaz Cargada
**Archivo:** `evidencias/funcionamiento/08_frontend_interfaz.png`

**Qué hacer:**
1. Abrir navegador en http://localhost:5173
2. **Capturar pantalla completa** mostrando:
   - La interfaz del chat
   - La URL en la barra del navegador
   - El mensaje de bienvenida

---

#### 📸 Evidencia 09: API Documentation
**Archivo:** `evidencias/funcionamiento/09_api_docs.png`

**Qué hacer:**
1. Abrir http://localhost:8000/docs
2. **Capturar pantalla** mostrando:
   - Swagger UI con los endpoints
   - Endpoint `/api/ask` visible

---

### GRUPO 4: Pruebas Funcionales

#### 📸 Evidencia 10: Pregunta General
**Archivo:** `evidencias/funcionamiento/10_pregunta_general.png`

**Qué hacer:**
1. En el chat escribir: **"¿Qué es ACME?"**
2. Esperar respuesta del bot
3. **Capturar pantalla** mostrando:
   - Tu pregunta
   - La respuesta del bot con información de los PDFs

---

#### 📸 Evidencia 11: Reporte de Problema
**Archivo:** `evidencias/funcionamiento/11_reporte_problema.png`

**Qué hacer:**
1. Escribir: **"Tengo problemas con mi red WiFi"**
2. **Capturar pantalla** mostrando:
   - Tu mensaje
   - La solución que ofrece el bot

---

#### 📸 Evidencia 12: Problema Persiste
**Archivo:** `evidencias/funcionamiento/12_problema_persiste.png`

**Qué hacer:**
1. Escribir: **"No funcionó, el problema persiste"**
2. **Capturar pantalla** mostrando:
   - Que el bot pregunta si quieres crear un ticket
   - Botón o opción para crear ticket

---

#### 📸 Evidencia 13: Formulario de Ticket
**Archivo:** `evidencias/funcionamiento/13_formulario_ticket.png`

**Qué hacer:**
1. Click en "Crear Ticket" o enviar acción
2. **Capturar pantalla** del formulario de ticket
3. Llenar con:
   - Descripción: "Problemas con WiFi - sin conexión"
   - Otros campos necesarios

---

#### 📸 Evidencia 14: Ticket Creado
**Archivo:** `evidencias/funcionamiento/14_ticket_confirmacion.png`

**Qué hacer:**
1. Enviar el formulario
2. **Capturar pantalla** mostrando:
   - Mensaje de confirmación
   - Número de ticket creado

---

### GRUPO 5: Verificación en Base de Datos

#### 📸 Evidencia 15: Acceso a Base de Datos
**Archivo:** `evidencias/base_de_datos/15_sqlite_query.png`

**Qué hacer:**
1. En PowerShell ejecutar:
   ```bash
   docker-compose exec backend sqlite3 tickets.db "SELECT * FROM tickets;"
   ```
2. **Capturar pantalla** mostrando los tickets registrados

**O alternativa (si el comando anterior no funciona):**
```bash
# Copiar la base de datos del contenedor
docker cp [CONTAINER_ID]:/app/tickets.db ./evidencias/base_de_datos/tickets.db

# Consultar localmente
sqlite3 evidencias/base_de_datos/tickets.db "SELECT * FROM tickets;"
```

---

#### 📄 Evidencia 16: Exportar Tickets
**Archivo:** `evidencias/base_de_datos/16_tickets_export.txt`

**Qué hacer:**
```bash
docker-compose exec backend sqlite3 tickets.db "SELECT * FROM tickets;" > evidencias/base_de_datos/16_tickets_export.txt
```

---

### GRUPO 6: Arquitectura RAG

#### 📸 Evidencia 17: ChromaDB Vectorstore
**Archivo:** `evidencias/funcionamiento/17_chromadb_vector_store.png`

**Qué hacer:**
1. Verificar que existe la carpeta:
   ```bash
   ls backend/chroma_db
   ```
2. **Capturar pantalla** mostrando los archivos de ChromaDB

---

#### 📸 Evidencia 18: Documentos Indexados
**Archivo:** `evidencias/configuracion/18_knowledge_base.png`

**Qué hacer:**
1. Ejecutar:
   ```bash
   dir backend\knowledge_base
   ```
2. **Capturar pantalla** mostrando los 6 documentos PDF/TXT

---

### GRUPO 7: Logs Completos

#### 📄 Evidencia 19: Logs Completos del Backend
**Archivo:** `evidencias/logs/19_backend_full_logs.txt`

**Qué hacer:**
```bash
docker-compose logs backend > evidencias/logs/19_backend_full_logs.txt
```

---

#### 📄 Evidencia 20: Logs del Frontend
**Archivo:** `evidencias/logs/20_frontend_logs.txt`

**Qué hacer:**
```bash
docker-compose logs frontend > evidencias/logs/20_frontend_logs.txt
```

---

### BONUS: Video (Opcional pero Recomendado)

#### 🎥 Evidencia 21: Flujo Completo
**Archivo:** `evidencias/21_flujo_completo.mp4`

**Qué hacer:**
1. Usar OBS Studio, ShareX, o grabadora de Windows (Win + G)
2. Grabar video de 2-3 minutos mostrando:
   - Abrir http://localhost:5173
   - Hacer pregunta general
   - Reportar problema
   - Crear ticket
   - Verificar en base de datos
3. Guardar como `21_flujo_completo.mp4`

---

## RESUMEN DE EVIDENCIAS MÍNIMAS REQUERIDAS

| # | Evidencia | Tipo | Ubicación |
|---|-----------|------|-----------|
| 01 | Ollama modelo instalado | Screenshot | configuracion/ |
| 08 | Frontend funcionando | Screenshot | funcionamiento/ |
| 10 | Pregunta general respondida | Screenshot | funcionamiento/ |
| 11 | Reporte de problema | Screenshot | funcionamiento/ |
| 14 | Ticket creado | Screenshot | funcionamiento/ |
| 15 | Ticket en base de datos | Screenshot | base_de_datos/ |
| 09 | API Docs | Screenshot | funcionamiento/ |
| 06 | Servicios corriendo | Screenshot | funcionamiento/ |

**Total mínimo:** 8 evidencias críticas

---

## CHECKLIST DE CAPTURA

Antes de proceder con el informe, verificar:

- [ ] Carpeta `evidencias/` creada
- [ ] Al menos 8 evidencias capturadas
- [ ] Screenshots son claras y legibles
- [ ] Se ve la URL en las capturas del navegador
- [ ] Logs exportados a archivos .txt
- [ ] Tickets visibles en base de datos
- [ ] Todos los archivos tienen nombres descriptivos

---

## HERRAMIENTAS PARA CAPTURAR

### Screenshots
- **Windows:** Win + Shift + S (Recortes)
- **Snipping Tool**
- **ShareX** (recomendado - gratuito)

### Logs
```bash
# Exportar logs
docker-compose logs [servicio] > evidencias/logs/nombre.txt
```

### Video (Opcional)
- **Windows:** Win + G (Xbox Game Bar)
- **OBS Studio** (gratuito)
- **ShareX** (incluye grabación)

---

## ¡IMPORTANTE!

❗ **CAPTURA EVIDENCIAS MIENTRAS EL SISTEMA ESTÁ FUNCIONANDO**

No puedes capturar evidencias después de detener Docker.

**Orden recomendado:**
1. Levantar sistema
2. Ir capturando evidencias según cada prueba
3. Al final, exportar logs
4. Detener sistema
5. Organizar evidencias
6. Crear informe de auditoría

---

## SIGUIENTE PASO

Una vez tengas las evidencias capturadas:

```bash
# Verificar que tienes las evidencias
dir evidencias /s

# Continuar con el informe de auditoría
```

Ahora sí podrás documentar en el `readme.md` con referencias reales a tus evidencias.
