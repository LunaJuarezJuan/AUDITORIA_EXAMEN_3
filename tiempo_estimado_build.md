# TIEMPOS ESPERADOS - DOCKER COMPOSE BUILD

## ¿Es normal que demore tanto?

**SÍ, ES COMPLETAMENTE NORMAL** ✅

---

## Tiempos Estimados por Fase

### PRIMERA VEZ (Build completo)

#### Backend (5-15 minutos)
```
[+] Building backend
 => [1/6] FROM python:3.12-slim                    ⏱️ 2-5 min
 => [2/6] COPY requirements.txt                    ⏱️ 5 seg
 => [3/6] RUN pip install -r requirements.txt      ⏱️ 3-8 min ⚠️ MÁS LENTO
 => [4/6] COPY . .                                 ⏱️ 10 seg
 => [5/6] RUN python ingest.py                     ⏱️ 1-3 min ⚠️ PROCESA PDFs
 => [6/6] RUN python database_setup.py             ⏱️ 5 seg
```

**Total Backend:** 5-15 minutos

**Por qué demora:**
- Descarga imagen base de Python (500MB+)
- Instala dependencias pesadas:
  - `transformers` (~1GB)
  - `torch` (~2GB)
  - `langchain` y dependencias
  - `sentence-transformers`
- `ingest.py` procesa 6 PDFs y crea embeddings

---

#### Frontend (3-8 minutos)
```
[+] Building frontend
 => [1/8] FROM node:22                             ⏱️ 2-4 min
 => [2/8] COPY package*.json                       ⏱️ 5 seg
 => [3/8] RUN npm install                          ⏱️ 2-5 min ⚠️ MÁS LENTO
 => [4/8] COPY . .                                 ⏱️ 10 seg
 => [5/8] RUN npm run build                        ⏱️ 30 seg
```

**Total Frontend:** 3-8 minutos

**Por qué demora:**
- Descarga imagen Node.js (1GB+)
- `npm install` descarga cientos de paquetes
- Compila TypeScript a JavaScript

---

#### Ollama (1-2 minutos)
```
[+] Pulling ollama/ollama:latest
 => Pulling fs layer                               ⏱️ 30 seg
 => Download complete                              ⏱️ 1 min
```

**Total Ollama:** 1-2 minutos

---

### TIEMPO TOTAL PRIMERA VEZ
⏱️ **10-25 minutos** (dependiendo de tu conexión a internet y CPU)

---

## Señales de que TODO VA BIEN

### 1. Backend descargando dependencias
```
#5 [3/6] RUN pip install -r requirements.txt
#5 14.52 Collecting fastapi
#5 15.23 Downloading fastapi-0.104.1-py3-none-any.whl
#5 89.45 Collecting torch>=1.6.0
#5 127.8 Downloading torch-2.1.0-cp311-cp311-linux_x86_64.whl (776.3 MB)
```
✅ **Esto es normal, torch es muy pesado**

---

### 2. Procesando documentos (ingest.py)
```
#6 [5/6] RUN python ingest.py
#6 12.45 Processing knowledge_base/Contacto_acme.pdf...
#6 45.23 Creating embeddings... (this may take a while)
#6 78.91 Saving to ChromaDB...
```
✅ **Esto puede tomar 2-3 minutos**

---

### 3. Frontend instalando paquetes
```
#8 [3/8] RUN npm install
#8 45.23 npm WARN deprecated @babel/plugin-proposal-optional-chaining@7.21.0
#8 123.4 added 1243 packages, and audited 1244 packages in 2m
```
✅ **Completamente normal**

---

## Señales de PROBLEMAS

### ❌ Error: "failed to solve"
```
ERROR [backend 3/6] RUN pip install -r requirements.txt
ERROR: Could not find a version that satisfies the requirement
```
**Solución:** Verificar requirements.txt

---

### ❌ Error: "connection timeout"
```
ERROR: failed to fetch metadata: dial tcp: lookup registry-1.docker.io: 
i/o timeout
```
**Solución:** Problema de red, reintentar

---

### ❌ Stuck en "Downloading..."
```
#5 127.8 Downloading torch-2.1.0... (776.3 MB)
#5 127.8 ................................................ (stuck)
```
**Solución:** Esperar o verificar conexión a internet

---

## ¿Qué hacer MIENTRAS ESPERAS?

### Opción 1: Monitorear el progreso
```bash
# En otra terminal, ver logs en tiempo real
docker-compose logs -f backend
docker-compose logs -f frontend
```

---

### Opción 2: Ver uso de recursos
```bash
# Ver contenedores y recursos
docker stats
```

---

### Opción 3: Preparar carpetas de evidencias
```bash
# Crear estructura mientras esperas
mkdir evidencias
mkdir evidencias\configuracion
mkdir evidencias\funcionamiento
mkdir evidencias\base_de_datos
mkdir evidencias\logs
```

---

### Opción 4: Capturar evidencias del build
```bash
# Captura screenshot de la terminal mostrando el build en progreso
# Esto será evidencia de que compilaste el sistema
```

📸 **Evidencia 05: Docker Compose Build en progreso**

---

## SEGUNDA VEZ (Rebuild)

Si vuelves a ejecutar `docker-compose up --build`:

⏱️ **2-5 minutos** (usa caché de Docker)

```
[+] Building backend
 => CACHED [1/6] FROM python:3.12-slim             ⏱️ 0 seg
 => CACHED [2/6] COPY requirements.txt             ⏱️ 0 seg
 => CACHED [3/6] RUN pip install                   ⏱️ 0 seg ✅ CACHÉ
 => [4/6] COPY . .                                 ⏱️ 5 seg
 => [5/6] RUN python ingest.py                     ⏱️ 1 min
```

---

## SIN BUILD (solo up)

Si ejecutas `docker-compose up` (sin `--build`):

⏱️ **30 segundos - 1 minuto**

```
[+] Running 4/4
 ✔ Container backend_1   Started                   ⏱️ 2 seg
 ✔ Container frontend_1  Started                   ⏱️ 2 seg
 ✔ Container ollama_1    Started                   ⏱️ 1 seg
 ✔ Container proxy_1     Started                   ⏱️ 1 seg
```

---

## Fases del Build - Timeline Visual

```
MINUTO 0-2:   [████░░░░░░░░░░░░░░░░] Descargando imágenes base
MINUTO 2-8:   [████████░░░░░░░░░░░░] Instalando dependencias Python
MINUTO 8-10:  [████████████░░░░░░░░] Procesando PDFs (ingest.py)
MINUTO 10-15: [████████████████░░░░] Instalando npm packages
MINUTO 15-17: [██████████████████░░] Compilando frontend
MINUTO 17-18: [████████████████████] Iniciando servicios
```

---

## ¿Cuándo PREOCUPARSE?

⚠️ Si pasan **más de 30 minutos** sin avance
⚠️ Si aparecen errores en rojo que detienen el proceso
⚠️ Si el CPU está al 0% durante más de 5 minutos

---

## Comando para Ver Progreso Detallado

```bash
# Ver todo el proceso en detalle
docker-compose up --build --progress=plain

# O para ver solo errores
docker-compose up --build 2>&1 | grep -i error
```

---

## RESUMEN

| Escenario | Tiempo Estimado |
|-----------|-----------------|
| Primera vez (build completo) | 10-25 minutos ✅ NORMAL |
| Segunda vez (rebuild) | 2-5 minutos |
| Solo iniciar (sin build) | 30 segundos |
| Depende de: | Internet, CPU, RAM |

---

## ¡PACIENCIA! ☕

**Es completamente normal que el primer build tome 10-25 minutos.**

Mientras tanto:
1. ☕ Toma un café
2. 📸 Captura screenshots del proceso
3. 📁 Prepara carpetas de evidencias
4. 📖 Revisa la guía de captura de evidencias

---

## Cuando termine verás:

```
backend_1   | INFO:     Started server process [1]
backend_1   | INFO:     Waiting for application startup.
backend_1   | INFO:     Application startup complete.
backend_1   | INFO:     Uvicorn running on http://0.0.0.0:8000

frontend_1  |   VITE v5.0.8  ready in 423 ms
frontend_1  |   ➜  Local:   http://localhost:5173/
frontend_1  |   ➜  Network: http://172.18.0.3:5173/
```

✅ **¡LISTO PARA USAR!**
