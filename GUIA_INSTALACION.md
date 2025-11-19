# GUÍA DE INSTALACIÓN Y VERIFICACIÓN

## Requisitos Previos

- Docker y Docker Compose instalados
- Ollama instalado localmente
- Git
- Mínimo 4GB de RAM disponible
- Puertos 5173 y 8000 disponibles

---

## PASO 1: Instalar y Verificar Ollama con smollm:360m

```bash
# Instalar Ollama (si no está instalado)
# Windows: Descargar de https://ollama.ai/download
# Linux/Mac:
curl -fsSL https://ollama.ai/install.sh | sh

# Verificar instalación de Ollama
ollama --version

# Descargar el modelo smollm:360m
ollama pull smollm:360m

# Verificar que el modelo está instalado
ollama list

# Probar el modelo
ollama run smollm:360m "Hola, ¿cómo estás?"
```

**Verificación**: Debes ver la lista de modelos con `smollm:360m` y obtener una respuesta coherente.

---

## PASO 2: Clonar el Repositorio

```bash
# Clonar el proyecto
git clone [URL_DEL_REPOSITORIO]
cd AuditoriaHelpDeskIA

# Verificar estructura
ls -la
```

**Verificación**: Debes ver las carpetas `backend/`, `frontend/`, y archivos `docker-compose.yml`.

---

## PASO 3: Configurar el Backend para smollm:360m

### 3.1 Verificar/Actualizar backend/main.py

Buscar y modificar la configuración del modelo:

```python
# Buscar líneas como:
llm = Ollama(model="llama3.1")  # CAMBIAR

# Cambiar por:
llm = Ollama(model="smollm:360m")
```

### 3.2 Verificar backend/requirements.txt

Asegurar que contiene las dependencias necesarias:

```txt
fastapi
uvicorn
langchain
langchain-community
chromadb
ollama
sentence-transformers
pydantic
sqlite3
```

---

## PASO 4: Preparar la Base de Conocimiento

```bash
# Ir al directorio backend
cd backend

# Verificar que existe la carpeta knowledge_base
ls knowledge_base/

# Si no existe, crearla y agregar documentos de prueba
mkdir -p knowledge_base
echo "Este es un documento de prueba para la base de conocimiento." > knowledge_base/test.txt
```

---

## PASO 5: Opción A - Levantar con Docker Compose (Recomendado)

```bash
# Desde la raíz del proyecto
docker-compose up --build

# O en modo detached (segundo plano)
docker-compose up -d --build
```

**Verificación de logs**:
```bash
# Ver logs del backend
docker-compose logs -f backend

# Ver logs del frontend
docker-compose logs -f frontend
```

### Servicios que deben estar corriendo:

- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **Documentación API**: http://localhost:8000/docs

---

## PASO 6: Opción B - Levantar Manualmente (Sin Docker)

### Backend:

```bash
cd backend

# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar ingesta de documentos
python ingest.py

# Configurar base de datos
python database_setup.py

# Levantar API
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend (en otra terminal):

```bash
cd frontend

# Instalar dependencias
npm install

# Levantar servidor de desarrollo
npm run dev
```

---

## PASO 7: Verificación Funcional Completa

### 7.1 Verificar Backend

```bash
# Probar endpoint de salud
curl http://localhost:8000/health

# Probar endpoint de pregunta
curl -X POST http://localhost:8000/api/ask \
  -H "Content-Type: application/json" \
  -d '{"message": "Hola, ¿cómo funciona el sistema?"}'
```

**Esperado**: Respuesta JSON con el mensaje del bot.

### 7.2 Verificar Frontend

1. Abrir navegador en http://localhost:5173
2. Debes ver la interfaz del chatbot
3. Escribir mensaje: "Hola"
4. Verificar respuesta del bot

### 7.3 Verificar Base de Datos de Tickets

```bash
# Acceder a la base de datos SQLite
sqlite3 backend/tickets.db

# Consultar tabla de tickets
SELECT * FROM tickets;

# Salir
.exit
```

### 7.4 Verificar ChromaDB (Vector Store)

```bash
# Verificar que existe el directorio
ls backend/chroma_db/

# Ver logs de ingesta
cat backend/ingest.log  # Si existe
```

---

## PASO 8: Prueba End-to-End Completa

### Flujo de Prueba:

1. **Acceder a http://localhost:5173**
2. **Escribir pregunta general**: 
   - Input: "¿Qué es este sistema?"
   - Esperado: Respuesta usando RAG de la base de conocimiento

3. **Reportar un problema**:
   - Input: "Tengo un problema con mi computadora"
   - Esperado: Bot ofrece solución

4. **Indicar que persiste el problema**:
   - Input: "No funcionó, el problema persiste"
   - Esperado: Bot habilita opción de crear ticket

5. **Crear ticket**:
   - Click en botón "Crear Ticket"
   - Completar formulario
   - Enviar

6. **Verificar ticket en BD**:
   ```bash
   sqlite3 backend/tickets.db "SELECT * FROM tickets ORDER BY id DESC LIMIT 1;"
   ```

**Resultado Esperado**: Ticket registrado con ID, descripción, estado, fecha.

---

## PASO 9: Checklist de Verificación

Marcar cada item verificado:

- [ ] Ollama instalado y funcionando
- [ ] Modelo smollm:360m descargado
- [ ] Backend levantado sin errores (puerto 8000)
- [ ] Frontend levantado sin errores (puerto 5173)
- [ ] Ingesta de documentos ejecutada correctamente
- [ ] Base de datos SQLite creada
- [ ] ChromaDB con documentos indexados
- [ ] Endpoint /api/ask responde correctamente
- [ ] Interfaz web carga correctamente
- [ ] Router de intenciones clasifica correctamente
- [ ] Sistema RAG recupera información
- [ ] Creación de tickets funciona
- [ ] Tickets se registran en base de datos

---

## Solución de Problemas Comunes

### Error: "Ollama connection refused"

```bash
# Verificar que Ollama está corriendo
ollama list

# Reiniciar servicio Ollama
# Windows: Reiniciar desde servicios
# Linux/Mac:
systemctl restart ollama
```

### Error: "Model smollm:360m not found"

```bash
# Volver a descargar el modelo
ollama pull smollm:360m
```

### Error: "Port 8000 already in use"

```bash
# Windows - Encontrar proceso usando puerto
netstat -ano | findstr :8000

# Linux/Mac
lsof -i :8000

# Matar proceso
kill -9 [PID]
```

### Error: "ChromaDB not initialized"

```bash
# Ejecutar manualmente la ingesta
cd backend
python ingest.py
```

### Error: "No such table: tickets"

```bash
# Ejecutar setup de base de datos
cd backend
python database_setup.py
```

---

## Comandos Útiles

```bash
# Ver logs en tiempo real (Docker)
docker-compose logs -f

# Reiniciar servicios
docker-compose restart

# Detener servicios
docker-compose down

# Limpiar todo (incluyendo volúmenes)
docker-compose down -v

# Reconstruir desde cero
docker-compose up --build --force-recreate
```

---

## Contacto para Verificación

**Llamar al docente cuando**:
- ✅ Todos los items del checklist estén marcados
- ✅ El flujo end-to-end funcione correctamente
- ✅ Los tickets se registren en la base de datos

---

## Siguiente Paso

Una vez que el sistema funcione al 100%, proceder con:
1. Captura de evidencias (screenshots, videos)
2. Creación de carpeta `/evidencias/`
3. Elaboración del Informe de Auditoría en `readme.md`
4. Exportación a PDF
5. Push al repositorio AUDITORIA_EXAMEN_3
