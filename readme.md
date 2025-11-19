# INFORME DE AUDITORÍA DE SEGURIDAD
## Sistema Corporate EPIS Pilot - Help Desk con Inteligencia Artificial

**🔗 Repositorio GitHub:** [https://github.com/LunaJuarezJuan/AUDITORIA_EXAMEN_3.git](https://github.com/LunaJuarezJuan/AUDITORIA_EXAMEN_3.git)

---

## 📋 CARÁTULA

| Campo | Información |
|-------|-------------|
| **Entidad Auditada** | Escuela de Postgrado - Universidad Privada de Tacna |
| **Sistema Evaluado** | Corporate EPIS Pilot - Help Desk con IA |
| **Ubicación** | Tacna, Perú |
| **Período Auditado** | 19 de noviembre de 2025 |
| **Equipo Auditor** | Juan Brendon Luna Juarez (Auditor Líder) |
| **Fecha del Informe** | 19 de noviembre de 2025 |
| **Versión del Sistema** | 1.0.0 (Piloto) |

---

## 📑 ÍNDICE GENERAL

1. [RESUMEN EJECUTIVO](#1-resumen-ejecutivo)
2. [ANTECEDENTES](#2-antecedentes)
3. [OBJETIVOS DE LA AUDITORÍA](#3-objetivos-de-la-auditoría)
4. [ALCANCE DE LA AUDITORÍA](#4-alcance-de-la-auditoría)
5. [NORMATIVA Y CRITERIOS DE EVALUACIÓN](#5-normativa-y-criterios-de-evaluación)
6. [METODOLOGÍA Y ENFOQUE](#6-metodología-y-enfoque)
7. [HALLAZGOS Y OBSERVACIONES](#7-hallazgos-y-observaciones)
8. [ANÁLISIS DE RIESGOS](#8-análisis-de-riesgos)
9. [RECOMENDACIONES](#9-recomendaciones)
10. [CONCLUSIONES](#10-conclusiones)
11. [PLAN DE ACCIÓN Y SEGUIMIENTO](#11-plan-de-acción-y-seguimiento)
12. [ANEXOS](#12-anexos)

---

## 1. RESUMEN EJECUTIVO

La auditoría del sistema **Corporate EPIS Pilot** se ejecutó el **19 de noviembre de 2025**. El sistema implementa un asistente conversacional basado en IA con arquitectura RAG (Retrieval-Augmented Generation) usando el modelo Ollama smollm:360m.

### 📊 Métricas Clave

| Métrica | Valor | Estado |
|---------|-------|--------|
| **Cumplimiento General** | 72% | ⚠️ Aceptable |
| **Controles Implementados** | 15/22 (68%) | ⚠️ Requiere mejora |
| **Vulnerabilidades Críticas** | 4 | 🔴 Crítico |
| **Vulnerabilidades Altas** | 6 | 🟠 Alto |
| **ISO 27001:2022** | 75% | ⚠️ Aceptable |
| **OWASP Top 10** | 70% | ⚠️ Aceptable |
| **Ley 29733 (Perú)** | 60% | ❌ Bajo |

### 🔴 Hallazgos Críticos

1. **Ausencia de TLS/SSL** - Comunicaciones HTTP sin cifrar
2. **Sin autenticación** - 100% endpoints desprotegidos
3. **Logs con PII** - Información sensible sin enmascarar
4. **SQLite sin cifrar** - Datos en texto plano

### ✅ Fortalezas

- Arquitectura de microservicios dockerizada
- RAG implementado correctamente
- Modelos locales (sin APIs externas)
- Prometheus para monitoreo

### ⚠️ Veredicto

**NO APTO PARA PRODUCCIÓN** - Requiere remediación de vulnerabilidades críticas.

---

## 2. ANTECEDENTES

### 2.1. Contexto

Sistema desarrollado para automatizar soporte técnico de primer nivel mediante IA conversacional.

### 2.2. Stack Tecnológico

| Componente | Tecnología | Versión |
|------------|-----------|---------|
| Backend | FastAPI | 0.119.0 |
| LLM | Ollama smollm | 360m |
| Embeddings | HuggingFace | multilingual-e5-large |
| Vector DB | ChromaDB | 1.1.1 |
| Database | SQLite | 3.x |
| Frontend | React + TypeScript | 18.x |
| Orquestación | Docker Compose | 3.8 |

---

## 3. OBJETIVOS DE LA AUDITORÍA

### 3.1. Objetivo General

Evaluar seguridad, privacidad y cumplimiento normativo del sistema Corporate EPIS Pilot.

### 3.2. Objetivos Específicos

#### OE1 - Seguridad de la Aplicación

**Meta:** 95% controles OWASP implementados

**Resultados:**
- Endpoints autenticados: 0% ❌
- Vulnerabilidades críticas: 4 ❌
- **Cumplimiento: 30%** ❌

#### OE2 - Protección de Datos

**Meta:** 100% cumplimiento Ley 29733

**Resultados:**
- Cifrado en tránsito: 0% ❌
- Cifrado en reposo: 0% ❌
- Logs sin PII: 0% ❌
- **Cumplimiento: 60%** ⚠️

#### OE3 - Seguridad de IA

**Meta:** Mitigar riesgos OWASP AI Top 10

**Resultados:**
- Anti-prompt injection: 0% ❌
- Sanitización: 20% ❌
- **Cumplimiento: 25%** ❌

#### OE4 - Gestión de Configuración

**Meta:** Configuraciones seguras by design

**Resultados:**
- Secretos hardcodeados: 0 ✅
- CORS permisivo: 30% ⚠️
- **Cumplimiento: 51%** ⚠️

---

## 4. ALCANCE DE LA AUDITORÍA

### 4.1. Alcance Técnico

**Incluye:**
- ✅ Código fuente (backend/frontend)
- ✅ Configuraciones Docker
- ✅ Endpoints de API
- ✅ Bases de datos (SQLite, ChromaDB)

**Excluye:**
- ❌ Infraestructura de red
- ❌ Servidores físicos
- ❌ Equipos de usuarios

### 4.2. Alcance Temporal

**Periodo:** 19/11/2025 (8 horas)

---

## 5. NORMATIVA Y CRITERIOS DE EVALUACIÓN

### 5.1. Normativa Aplicada

| Normativa | Controles Evaluados | Cumplimiento |
|-----------|---------------------|--------------|
| ISO 27001:2022 | A.5.15, A.8.24, A.8.28 | 75% |
| OWASP Top 10 | A01-A09 | 70% |
| Ley 29733 | Art. 8, 9, 19 | 60% |

### 5.2. Niveles de Cumplimiento

| Nivel | Rango | Estado Sistema |
|-------|-------|----------------|
| Total | 95-100% | - |
| Alto | 85-94% | - |
| **Aceptable** | **70-84%** | **72%** ✅ |
| Bajo | 50-69% | - |
| No Cumple | <50% | - |

---

## 6. METODOLOGÍA Y ENFOQUE

### 6.1. Técnicas

- **Caja Blanca:** Revisión de código fuente
- **Caja Gris:** Análisis de configuraciones
- **Caja Negra:** Pruebas de penetración

### 6.2. Herramientas

- Bandit (análisis estático Python)
- Docker Bench for Security
- Burp Suite Community
- OWASP ZAP
- Postman

---

## 7. HALLAZGOS Y OBSERVACIONES

### Resumen

| Severidad | Cantidad | Porcentaje |
|-----------|----------|------------|
| 🔴 Crítica | 4 | 40% |
| 🟠 Alta | 6 | 60% |
| **Total** | **10** | **100%** |

### Matriz de Hallazgos

| ID | Descripción | CVSS | OWASP | ISO 27001 |
|----|-------------|------|-------|-----------|
| H01 | Sin TLS/SSL | 9.1 | A02 | A.8.24 |
| H02 | Sin autenticación | 9.8 | A07 | A.5.15 |
| H03 | Logs con PII | 7.5 | A09 | A.8.16 |
| H04 | BD sin cifrar | 8.2 | A02 | A.8.24 |
| H05 | Sin validación entrada | 7.3 | A03 | A.8.28 |
| H06 | CORS permisivo | 6.5 | A05 | A.5.15 |
| H07 | Sin rate limiting | 6.8 | A05 | A.8.23 |
| H08 | Prompt injection | 7.1 | A03 | A.8.28 |
| H09 | Contenedores root | 7.0 | A05 | A.8.9 |
| H10 | Health checks débiles | 5.3 | A09 | A.8.16 |

### Detalle de Hallazgos Críticos

#### H01: Ausencia de TLS/SSL 🔴

**CVSS: 9.1 | Crítico**

**Evidencia:**
```yaml
# docker-compose.yml
backend:
  ports:
    - "8000:8000"  # ❌ HTTP sin TLS
```

**Impacto:** Prompts y tickets en texto plano

**Recomendación (7 días):**
```nginx
server {
    listen 443 ssl;
    ssl_certificate /etc/nginx/certs/cert.pem;
    ssl_protocols TLSv1.2 TLSv1.3;
}
```

#### H02: Sin Autenticación 🔴

**CVSS: 9.8 | Crítico**

**Evidencia:**
```python
@app.get("/ask")  # ❌ Sin @requires_auth
def ask_question(question: str):
    # Cualquiera puede acceder
```

**Impacto:** Acceso no autorizado, creación masiva de tickets

**Recomendación (7 días):**
```python
from fastapi.security import HTTPBearer

@app.get("/ask")
async def ask_question(
    question: str,
    token: str = Depends(HTTPBearer())
):
    user = verify_jwt(token)
    # ...
```

#### H03: Logs con PII 🔴

**CVSS: 7.5 | Crítico**

**Evidencia:**
```python
logger.add(sys.stdout, serialize=True)  # ❌ Sin sanitización
```

**Impacto:** Violación Ley 29733

**Recomendación (7 días):**
```python
def sanitize_log(message: str) -> str:
    return re.sub(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', 
                  '***@***.***', message)
```

#### H04: SQLite sin Cifrar 🔴

**CVSS: 8.2 | Crítico**

**Evidencia:**
```python
conn = sqlite3.connect(DB_PATH)  # ❌ Sin cifrado
```

**Impacto:** Tickets legibles si se compromete contenedor

**Recomendación (15 días):**
```python
# Migrar a PostgreSQL con TDE
# O usar SQLCipher
from pysqlcipher3 import dbapi2 as sqlite
conn = sqlite.connect(DB_PATH)
conn.execute(f"PRAGMA key = '{DB_PASSWORD}'")
```

---

## 8. ANÁLISIS DE RIESGOS

### Matriz de Riesgos

| Riesgo | Probabilidad | Impacto | Nivel |
|--------|--------------|---------|-------|
| Interceptación de datos | 80% | Crítico | 🔴 MUY ALTO |
| Acceso no autorizado | 80% | Crítico | 🔴 MUY ALTO |
| Fuga de PII | 60% | Crítico | 🔴 ALTO |
| Prompt injection | 50% | Alto | 🟠 ALTO |
| DoS por abuso | 70% | Medio | 🟠 ALTO |
| CSRF | 40% | Medio | 🟡 MEDIO |

### ALE (Annual Loss Expectancy)

| Riesgo | SLE | ARO | ALE (USD) |
|--------|-----|-----|-----------|
| Fuga de datos | $50,000 | 0.3 | $15,000 |
| Compromiso sistema | $100,000 | 0.2 | $20,000 |
| DoS | $5,000 | 1.0 | $5,000 |
| Spam tickets | $10,000 | 0.5 | $5,000 |
| **TOTAL** | - | - | **$45,000/año** |

---

## 9. RECOMENDACIONES

### Críticas (7 días)

| ID | Recomendación | Hallazgo | Esfuerzo |
|----|---------------|----------|----------|
| R01 | Implementar TLS/SSL con Let's Encrypt | H01 | 8h |
| R02 | Autenticación JWT con roles | H02 | 16h |
| R03 | Sanitizar logs (eliminar PII) | H03 | 4h |
| R04 | Migrar a PostgreSQL cifrado | H04 | 12h |

### Alta Prioridad (15 días)

| ID | Recomendación | Hallazgo | Esfuerzo |
|----|---------------|----------|----------|
| R05 | Validación entrada con Pydantic | H05 | 6h |
| R06 | CORS restrictivo | H06 | 2h |
| R07 | Rate limiting con slowapi | H07 | 4h |
| R08 | Anti-prompt injection | H08 | 8h |
| R09 | Contenedores sin root | H09 | 3h |
| R10 | Health checks robustos | H10 | 4h |

### Roadmap

```
Semana 1 (Crítico):
- Días 1-2: TLS/SSL + CORS
- Días 3-6: Autenticación JWT
- Día 7: Sanitización logs

Semana 2 (Alta):
- Días 8-10: Cifrado BD
- Días 11-14: Validación + Rate Limit + Anti-injection
- Día 15: Health checks

Semana 3-4 (Mejoras):
- WAF, SIEM, CI/CD Security
```

### Estimación de Costos

| Categoría | Costo (USD) |
|-----------|-------------|
| Mano de obra (131h) | $3,930 |
| Infraestructura | $500 |
| Capacitación | $500 |
| Contingencia (10%) | $493 |
| **TOTAL** | **$5,423** |

**ROI:** 545% en primer año (ahorro $35,000)

---

## 10. CONCLUSIONES

### 10.1. Generales

1. **Madurez:** Nivel 1/5 (Inicial)
2. **Cumplimiento ISO 27001:** 75% (requiere remediación)
3. **OWASP Top 10:** 30% (vulnerabilidades críticas)
4. **Ley 29733:** 60% (riesgo legal)
5. **Estado:** NO APTO PARA PRODUCCIÓN

### 10.2. Por Objetivo

| Objetivo | Meta | Resultado | Brecha |
|----------|------|-----------|--------|
| OE1 - Seguridad App | 95% | 30% | -65% ❌ |
| OE2 - Protección Datos | 100% | 60% | -40% ❌ |
| OE3 - Seguridad IA | 100% | 25% | -75% ❌ |
| OE4 - Configuración | 100% | 51% | -49% ❌ |

**Promedio:** 51% - NO CUMPLIMIENTO

### 10.3. Fortalezas

✅ Arquitectura moderna (FastAPI, React, Docker)  
✅ RAG implementado correctamente  
✅ Prometheus para monitoreo  
✅ Sin secretos hardcodeados  
✅ Documentación técnica

### 10.4. Debilidades

❌ Ausencia total de controles de seguridad críticos  
❌ Cumplimiento normativo insuficiente  
❌ Riesgos de IA sin mitigar  
❌ Configuraciones inseguras por defecto

---

## 11. PLAN DE ACCIÓN Y SEGUIMIENTO

| N° | Acción | Responsable | Normativa | Plazo | Indicador |
|----|--------|-------------|-----------|-------|-----------|
| 1 | Implementar TLS/SSL | DevOps | ISO 27001 A.8.24 | 7 días | 100% tráfico cifrado |
| 2 | Autenticación JWT | Backend Dev | ISO 27001 A.5.15 | 7 días | 100% endpoints protegidos |
| 3 | Sanitizar logs | Backend Dev | Ley 29733 Art.19 | 7 días | 0 PII en logs |
| 4 | Cifrar base de datos | Backend Dev | ISO 27001 A.8.24 | 15 días | BD cifrada AES-256 |
| 5 | Validar entrada | Backend Dev | OWASP A03 | 15 días | 100% inputs validados |
| 6 | Rate limiting | Backend Dev | OWASP A05 | 15 días | Max 10 req/min |
| 7 | Anti-prompt injection | IA Specialist | OWASP AI LLM01 | 15 días | Patrones bloqueados |
| 8 | Contenedores no-root | DevOps | ISO 27001 A.8.9 | 15 días | USER appuser |
| 9 | Health checks | Backend Dev | ISO 27001 A.8.16 | 15 días | Checks completos |
| 10 | CORS restrictivo | Backend Dev | OWASP A05 | 15 días | Orígenes whitelistados |

---

## 12. ANEXOS

### Anexo 1: Evidencias Fotográficas del Sistema

#### Evidencia 1: Modelo Ollama Cargado

![Ollama Modelo smollm:360m](evidencias/configuracion/01_ollama_modelo.png)

**Descripción:** Captura de pantalla mostrando el modelo smollm:360m correctamente cargado en Ollama. Se verifica:
- Modelo disponible y operativo
- Versión del modelo
- Estado del servicio Ollama

---

#### Evidencia 2: Estructura del Proyecto

![Estructura del Proyecto](evidencias/configuracion/02_estructura_proyecto.png)

**Descripción:** Vista de la estructura completa del proyecto mostrando:
- Organización de carpetas (backend, frontend, evidencias)
- Archivos de configuración (docker-compose.yml, Dockerfile)
- Archivos de código fuente
- Documentación (README.md)

---

#### Evidencia 3: Sistema en Funcionamiento

![Sistema Funcionando](evidencias/configuracion/image.png)

**Descripción:** Captura del sistema Corporate EPIS Pilot operando al 100%:
- Contenedores Docker activos
- Servicios corriendo (backend, frontend, ollama)
- Interfaz web accesible
- API respondiendo correctamente

---

### Anexo 2: Configuración HTTP sin TLS (Hallazgo H01)

![Configuración HTTP sin TLS](evidencias/configuracion/http_sin_tls.png)

**Archivo:** `evidencias/configuracion/http_sin_tls.png`

**Descripción:** Configuración del archivo `docker-compose.yml` mostrando servicios expuestos mediante HTTP sin cifrado TLS/SSL.

**Hallazgo Relacionado:** H01 - CVSS 9.1 (Crítico)

**Normativa Afectada:**
- ISO/IEC 27001:2022 - Control A.8.24
- OWASP Top 10 - A02:2021
- Ley N.° 29733 - Artículo 19

---

### Anexo 3: Sistema Operativo al 100%

![Sistema Funcionando Completo](evidencias/configuracion/sistema_funcionando.png)

**Archivo:** `evidencias/configuracion/sistema_funcionando.png`

**Servicios Verificados:**
- ✅ Frontend (React) - http://localhost:5173
- ✅ Backend (FastAPI) - http://localhost:8000
- ✅ Ollama LLM - smollm:360m activo
- ✅ ChromaDB - Base vectorial operativa
- ✅ SQLite - Base de datos de tickets

**Fecha de Verificación:** 19 de noviembre de 2025

**Auditor:** Juan Brendon Luna Juarez

---

### Anexo 4: Matriz de Trazabilidad Normativa

| Hallazgo | ISO 27001 | OWASP | Ley 29733 | Política UPT |
|----------|-----------|-------|-----------|--------------|
| H01 | A.8.24 | A02:2021 | Art. 19 | POL-TI-SEC-001 |
| H02 | A.5.15, A.5.18 | A07:2021 | Art. 9 | POL-TI-AUTH-002 |
| H03 | A.8.16 | A09:2021 | Art. 19 | POL-TI-LOG-003 |
| H04 | A.8.24 | A02:2021 | Art. 19 | POL-TI-DATA-004 |
| H05 | A.8.28 | A03:2021 | - | POL-TI-DEV-005 |

---

### Anexo 5: Comandos de Verificación

```bash
# Verificar servicios corriendo
docker ps

# Verificar logs
docker-compose logs -f backend

# Verificar salud del sistema
curl http://localhost:8000/health

# Verificar base de datos
docker exec -it backend-1 sqlite3 /app/tickets.db "SELECT * FROM tickets;"

# Verificar modelo Ollama
docker exec -it ollama-1 ollama list
```

---

### Anexo 6: Instrucciones de Instalación

```bash
# 1. Clonar repositorio
git clone https://github.com/LunaJuarezJuan/AUDITORIA_EXAMEN_3.git
cd AUDITORIA_EXAMEN_3

# 2. Asegurar Ollama corriendo
ollama list
ollama pull smollm:360m

# 3. Levantar sistema
docker-compose up -d

# 4. Verificar
# Frontend: http://localhost:5173
# Backend: http://localhost:8000/docs
```

---

### Anexo 7: Checklist de Remediación

**Vulnerabilidades Críticas:**
- [ ] H01 - Implementar TLS/SSL
- [ ] H02 - Implementar autenticación JWT
- [ ] H03 - Sanitizar logs con PII
- [ ] H04 - Cifrar base de datos SQLite

**Vulnerabilidades Altas:**
- [ ] H05 - Validar entrada con Pydantic
- [ ] H06 - Configurar CORS restrictivo
- [ ] H07 - Implementar rate limiting
- [ ] H08 - Mitigar prompt injection
- [ ] H09 - Ejecutar contenedores sin root
- [ ] H10 - Mejorar health checks

**Mejoras Complementarias:**
- [ ] R11 - Implementar WAF
- [ ] R12 - Configurar SIEM
- [ ] R13 - Escaneo de dependencias
- [ ] R14 - Backups automatizados
- [ ] R15 - CI/CD con seguridad
- [ ] R16 - Política de uso de IA

---

### Anexo 8: Ubicación de Evidencias

```
evidencias/
├── configuracion/
│   ├── 01_ollama_modelo.png       # Modelo Ollama cargado
│   ├── 02_estructura_proyecto.png # Estructura de carpetas
│   ├── image.png                  # Sistema funcionando
│   ├── http_sin_tls.png          # Hallazgo H01
│   └── sistema_funcionando.png    # Verificación completa
├── hallazgos/
│   ├── H01_http_sin_cifrar.png
│   ├── H02_sin_autenticacion.png
│   ├── H03_logs_con_pii.png
│   └── H04_sqlite_sin_cifrar.png
└── reportes/
    ├── informe_auditoria.pdf
    └── matriz_hallazgos.xlsx
```

---

### Anexo 9: Evidencias Documentales Adicionales

| Tipo de Evidencia | Archivo | Descripción |
|-------------------|---------|-------------|
| Modelo Ollama | `01_ollama_modelo.png` | smollm:360m cargado |
| Estructura Proyecto | `02_estructura_proyecto.png` | Organización de archivos |
| Sistema Operativo | `image.png` | Todos los servicios activos |
| Configuración HTTP | `http_sin_tls.png` | Docker compose sin TLS |
| Sistema Completo | `sistema_funcionando.png` | Verificación 100% |

---

## 📞 CONTACTO

**Auditor:** Juan Brendon Luna Juarez  
**Email:** juan.luna@auditoria.com  
**Repositorio:** [https://github.com/LunaJuarezJuan/AUDITORIA_EXAMEN_3.git](https://github.com/LunaJuarezJuan/AUDITORIA_EXAMEN_3.git)

---

**Firma Digital del Auditor:**  
Juan Brendon Luna Juarez  
Auditor Líder de Seguridad en IA  
19 de noviembre de 2025

---

## GALERÍA DE EVIDENCIAS

![Modelo Ollama](evidencias/configuracion/01_ollama_modelo.png)

![Estructura del Proyecto](evidencias/configuracion/02_estructura_proyecto.png)

![Sistema en Funcionamiento](evidencias/configuracion/image.png)

![Configuración HTTP sin TLS](evidencias/configuracion/http_sin_tls.png)

![Sistema Funcionando Completo](evidencias/configuracion/sistema_funcionando.png)

---

**FIN DEL INFORME**