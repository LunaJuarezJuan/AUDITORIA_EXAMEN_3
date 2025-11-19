"""
Script de Revisión Completa del Sistema Corporate EPIS Pilot
Analiza toda la estructura, archivos y configuraciones
"""

import os
import re
from pathlib import Path
import json

# Colores para output
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
CYAN = '\033[96m'
MAGENTA = '\033[95m'
RESET = '\033[0m'

def print_header(text):
    print(f"\n{BLUE}{'='*70}{RESET}")
    print(f"{BLUE}{text:^70}{RESET}")
    print(f"{BLUE}{'='*70}{RESET}\n")

def print_section(text):
    print(f"\n{CYAN}{'─'*70}{RESET}")
    print(f"{CYAN}{text}{RESET}")
    print(f"{CYAN}{'─'*70}{RESET}")

def print_success(text):
    print(f"{GREEN}✓ {text}{RESET}")

def print_error(text):
    print(f"{RED}✗ {text}{RESET}")

def print_warning(text):
    print(f"{YELLOW}⚠ {text}{RESET}")

def print_info(text):
    print(f"{MAGENTA}ℹ {text}{RESET}")

class SystemAnalyzer:
    def __init__(self, base_path='.'):
        self.base_path = Path(base_path)
        self.report = {
            'estructura': {},
            'archivos_python': [],
            'archivos_config': [],
            'modelos_encontrados': [],
            'dependencias': [],
            'problemas': [],
            'recomendaciones': []
        }
    
    def scan_directory_structure(self):
        """Escanea y muestra la estructura de directorios"""
        print_header("ESTRUCTURA DE DIRECTORIOS")
        
        structure = {}
        
        for root, dirs, files in os.walk(self.base_path):
            # Ignorar directorios de node_modules, venv, __pycache__
            dirs[:] = [d for d in dirs if d not in ['node_modules', 'venv', '__pycache__', '.git', 'dist', 'build']]
            
            level = root.replace(str(self.base_path), '').count(os.sep)
            indent = ' ' * 2 * level
            folder_name = os.path.basename(root)
            
            if level == 0:
                print(f"{CYAN}📁 {self.base_path.name}/{RESET}")
            else:
                print(f"{indent}{CYAN}📁 {folder_name}/{RESET}")
            
            subindent = ' ' * 2 * (level + 1)
            for file in sorted(files):
                file_path = os.path.join(root, file)
                file_size = os.path.getsize(file_path)
                
                # Iconos según tipo de archivo
                if file.endswith('.py'):
                    icon = '🐍'
                elif file.endswith(('.yml', '.yaml')):
                    icon = '⚙️'
                elif file.endswith('.json'):
                    icon = '📄'
                elif file.endswith('.md'):
                    icon = '📝'
                elif file.endswith('.txt'):
                    icon = '📃'
                elif file.endswith(('.js', '.jsx', '.ts', '.tsx')):
                    icon = '⚛️'
                elif file == 'Dockerfile':
                    icon = '🐳'
                else:
                    icon = '📄'
                
                print(f"{subindent}{icon} {file} ({file_size} bytes)")
    
    def analyze_python_files(self):
        """Analiza todos los archivos Python del proyecto"""
        print_header("ANÁLISIS DE ARCHIVOS PYTHON")
        
        python_files = list(self.base_path.rglob('*.py'))
        
        if not python_files:
            print_error("No se encontraron archivos Python")
            return
        
        print_info(f"Archivos Python encontrados: {len(python_files)}")
        
        for py_file in python_files:
            if 'venv' in str(py_file) or '__pycache__' in str(py_file):
                continue
                
            print_section(f"Archivo: {py_file.relative_to(self.base_path)}")
            
            try:
                with open(py_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                    lines = content.split('\n')
                
                # Información básica
                print(f"  Líneas de código: {len(lines)}")
                
                # Buscar imports
                imports = [line.strip() for line in lines if line.strip().startswith(('import ', 'from '))]
                if imports:
                    print(f"  Imports encontrados: {len(imports)}")
                    for imp in imports[:5]:  # Mostrar primeros 5
                        print(f"    - {imp}")
                    if len(imports) > 5:
                        print(f"    ... y {len(imports) - 5} más")
                
                # Buscar configuraciones de modelo
                model_patterns = [
                    (r'model\s*=\s*["\']([^"\']+)["\']', 'Model assignment'),
                    (r'Ollama\s*\([^)]*model\s*=\s*["\']([^"\']+)["\']', 'Ollama model'),
                    (r'MODEL_NAME\s*=\s*["\']([^"\']+)["\']', 'MODEL_NAME constant'),
                ]
                
                for pattern, desc in model_patterns:
                    matches = re.findall(pattern, content)
                    if matches:
                        for match in matches:
                            if 'llama' in match.lower() or 'smollm' in match.lower():
                                print(f"  {YELLOW}🤖 Modelo encontrado ({desc}): {match}{RESET}")
                                self.report['modelos_encontrados'].append({
                                    'archivo': str(py_file.relative_to(self.base_path)),
                                    'modelo': match,
                                    'tipo': desc
                                })
                
                # Buscar funciones y clases
                functions = re.findall(r'def\s+(\w+)\s*\(', content)
                classes = re.findall(r'class\s+(\w+)\s*[:(]', content)
                
                if functions:
                    print(f"  Funciones: {', '.join(functions[:5])}")
                    if len(functions) > 5:
                        print(f"    ... y {len(functions) - 5} más")
                
                if classes:
                    print(f"  Clases: {', '.join(classes)}")
                
                self.report['archivos_python'].append({
                    'path': str(py_file.relative_to(self.base_path)),
                    'lines': len(lines),
                    'imports': len(imports),
                    'functions': len(functions),
                    'classes': len(classes)
                })
                
            except Exception as e:
                print_error(f"Error al leer archivo: {e}")
    
    def analyze_requirements(self):
        """Analiza archivos requirements.txt"""
        print_header("ANÁLISIS DE DEPENDENCIAS")
        
        req_files = list(self.base_path.rglob('requirements.txt'))
        
        for req_file in req_files:
            print_section(f"Archivo: {req_file.relative_to(self.base_path)}")
            
            try:
                with open(req_file, 'r', encoding='utf-8') as f:
                    lines = [line.strip() for line in f if line.strip() and not line.startswith('#')]
                
                print(f"  Total de dependencias: {len(lines)}")
                
                # Categorizar dependencias
                critical_deps = ['fastapi', 'langchain', 'ollama', 'chromadb', 'uvicorn']
                found_critical = []
                other_deps = []
                
                for line in lines:
                    dep_name = re.split(r'[=<>~]', line)[0].lower()
                    if any(crit in dep_name for crit in critical_deps):
                        found_critical.append(line)
                    else:
                        other_deps.append(line)
                
                if found_critical:
                    print(f"\n  {GREEN}Dependencias críticas encontradas:{RESET}")
                    for dep in found_critical:
                        print(f"    ✓ {dep}")
                
                missing_critical = [crit for crit in critical_deps if not any(crit in dep.lower() for dep in lines)]
                if missing_critical:
                    print(f"\n  {RED}Dependencias críticas FALTANTES:{RESET}")
                    for dep in missing_critical:
                        print(f"    ✗ {dep}")
                        self.report['problemas'].append(f"Falta dependencia: {dep}")
                
                if other_deps:
                    print(f"\n  Otras dependencias ({len(other_deps)}):")
                    for dep in other_deps[:10]:
                        print(f"    - {dep}")
                    if len(other_deps) > 10:
                        print(f"    ... y {len(other_deps) - 10} más")
                
                self.report['dependencias'].extend(lines)
                
            except Exception as e:
                print_error(f"Error al leer requirements.txt: {e}")
    
    def analyze_docker_files(self):
        """Analiza archivos Docker"""
        print_header("ANÁLISIS DE CONFIGURACIÓN DOCKER")
        
        # Docker Compose
        docker_compose_files = list(self.base_path.glob('docker-compose.yml')) + \
                              list(self.base_path.glob('docker-compose.yaml'))
        
        for dc_file in docker_compose_files:
            print_section(f"Archivo: {dc_file.name}")
            
            try:
                with open(dc_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Buscar servicios
                services = re.findall(r'^\s{2}(\w+):\s*$', content, re.MULTILINE)
                if services:
                    print(f"  Servicios definidos: {', '.join(services)}")
                
                # Buscar puertos
                ports = re.findall(r'-\s*["\']?(\d+:\d+)["\']?', content)
                if ports:
                    print(f"  Puertos expuestos: {', '.join(ports)}")
                
                # Buscar variables de entorno relacionadas con modelos
                env_vars = re.findall(r'-\s*(\w+)=([^\n]+)', content)
                for var, value in env_vars:
                    if 'model' in var.lower():
                        print(f"  {YELLOW}Variable de entorno: {var}={value}{RESET}")
                        if 'llama' in value.lower():
                            print_warning(f"    ⚠ Detectado modelo Llama, debería ser smollm:360m")
                            self.report['problemas'].append(f"docker-compose.yml usa {value} en lugar de smollm:360m")
                        elif 'smollm' in value.lower():
                            print_success(f"    ✓ Modelo correcto: {value}")
                
            except Exception as e:
                print_error(f"Error al leer docker-compose.yml: {e}")
        
        # Dockerfiles
        dockerfiles = list(self.base_path.rglob('Dockerfile'))
        
        for dockerfile in dockerfiles:
            if 'node_modules' in str(dockerfile):
                continue
                
            print_section(f"Dockerfile: {dockerfile.relative_to(self.base_path)}")
            
            try:
                with open(dockerfile, 'r', encoding='utf-8') as f:
                    lines = f.readlines()
                
                print(f"  Líneas: {len(lines)}")
                
                # Buscar imagen base
                from_line = next((line for line in lines if line.startswith('FROM')), None)
                if from_line:
                    print(f"  Imagen base: {from_line.strip()}")
                
                # Buscar COPY y RUN commands
                copy_count = sum(1 for line in lines if line.startswith('COPY'))
                run_count = sum(1 for line in lines if line.startswith('RUN'))
                
                print(f"  Comandos COPY: {copy_count}")
                print(f"  Comandos RUN: {run_count}")
                
            except Exception as e:
                print_error(f"Error al leer Dockerfile: {e}")
    
    def analyze_frontend(self):
        """Analiza archivos del frontend"""
        print_header("ANÁLISIS DE FRONTEND")
        
        frontend_path = self.base_path / 'frontend'
        
        if not frontend_path.exists():
            print_error("Carpeta frontend no encontrada")
            return
        
        # package.json
        package_json = frontend_path / 'package.json'
        if package_json.exists():
            print_section("package.json")
            try:
                with open(package_json, 'r', encoding='utf-8') as f:
                    pkg = json.load(f)
                
                if 'dependencies' in pkg:
                    print(f"  Dependencias de producción: {len(pkg['dependencies'])}")
                    for dep, version in list(pkg['dependencies'].items())[:5]:
                        print(f"    - {dep}: {version}")
                
                if 'devDependencies' in pkg:
                    print(f"  Dependencias de desarrollo: {len(pkg['devDependencies'])}")
                
                if 'scripts' in pkg:
                    print(f"\n  Scripts disponibles:")
                    for script, command in pkg['scripts'].items():
                        print(f"    - npm run {script}: {command}")
                
            except Exception as e:
                print_error(f"Error al leer package.json: {e}")
        
        # Archivos TypeScript/JavaScript
        ts_files = list(frontend_path.rglob('*.ts')) + list(frontend_path.rglob('*.tsx'))
        js_files = list(frontend_path.rglob('*.js')) + list(frontend_path.rglob('*.jsx'))
        
        all_files = [f for f in ts_files + js_files if 'node_modules' not in str(f)]
        
        if all_files:
            print_section(f"Archivos fuente ({len(all_files)} archivos)")
            
            # Buscar configuración de API
            for file in all_files:
                try:
                    with open(file, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    # Buscar URLs de API
                    api_urls = re.findall(r'["\']https?://[^"\']+["\']', content)
                    if api_urls:
                        print(f"\n  {file.name}:")
                        for url in set(api_urls):
                            print(f"    API URL: {url}")
                    
                    # Buscar llamadas a /api/
                    api_calls = re.findall(r'["\'](/api/[^"\']+)["\']', content)
                    if api_calls:
                        print(f"\n  {file.name}:")
                        for call in set(api_calls):
                            print(f"    Endpoint: {call}")
                
                except Exception as e:
                    continue
    
    def check_knowledge_base(self):
        """Verifica la base de conocimiento"""
        print_header("ANÁLISIS DE BASE DE CONOCIMIENTO")
        
        kb_path = self.base_path / 'backend' / 'knowledge_base'
        
        if not kb_path.exists():
            print_error("Carpeta knowledge_base no encontrada")
            self.report['problemas'].append("No existe carpeta knowledge_base")
            self.report['recomendaciones'].append("Crear carpeta backend/knowledge_base con documentos")
            return
        
        files = list(kb_path.glob('*'))
        doc_files = [f for f in files if f.suffix in ['.txt', '.pdf', '.md']]
        
        if not doc_files:
            print_warning("No hay documentos en knowledge_base/")
            self.report['problemas'].append("knowledge_base está vacía")
            self.report['recomendaciones'].append("Agregar documentos .txt, .pdf o .md a knowledge_base")
        else:
            print_success(f"Documentos encontrados: {len(doc_files)}")
            
            total_size = 0
            for doc in doc_files:
                size = doc.stat().st_size
                total_size += size
                print(f"  📄 {doc.name} ({size} bytes)")
            
            print(f"\n  Tamaño total: {total_size} bytes ({total_size/1024:.2f} KB)")
    
    def generate_summary(self):
        """Genera resumen final"""
        print_header("RESUMEN DEL ANÁLISIS")
        
        print_section("Estadísticas")
        print(f"  Archivos Python analizados: {len(self.report['archivos_python'])}")
        print(f"  Modelos de IA encontrados: {len(self.report['modelos_encontrados'])}")
        print(f"  Dependencias totales: {len(self.report['dependencias'])}")
        print(f"  Problemas detectados: {len(self.report['problemas'])}")
        print(f"  Recomendaciones: {len(self.report['recomendaciones'])}")
        
        if self.report['modelos_encontrados']:
            print_section("Modelos de IA Detectados")
            for modelo in self.report['modelos_encontrados']:
                if 'llama' in modelo['modelo'].lower():
                    print_warning(f"  ⚠ {modelo['archivo']}: {modelo['modelo']} → Cambiar a smollm:360m")
                elif 'smollm' in modelo['modelo'].lower():
                    print_success(f"  ✓ {modelo['archivo']}: {modelo['modelo']}")
                else:
                    print_info(f"  ℹ {modelo['archivo']}: {modelo['modelo']}")
        
        if self.report['problemas']:
            print_section("Problemas Detectados")
            for i, problema in enumerate(self.report['problemas'], 1):
                print_error(f"  {i}. {problema}")
        
        if self.report['recomendaciones']:
            print_section("Recomendaciones")
            for i, rec in enumerate(self.report['recomendaciones'], 1):
                print_info(f"  {i}. {rec}")
        
        # Generar checklist
        print_section("CHECKLIST DE CONFIGURACIÓN")
        
        checklist = [
            ("Carpeta backend/ existe", (self.base_path / 'backend').exists()),
            ("Carpeta frontend/ existe", (self.base_path / 'frontend').exists()),
            ("requirements.txt existe", (self.base_path / 'backend' / 'requirements.txt').exists()),
            ("docker-compose.yml existe", any(self.base_path.glob('docker-compose.y*ml'))),
            ("knowledge_base/ existe", (self.base_path / 'backend' / 'knowledge_base').exists()),
            ("Hay documentos en knowledge_base", len(list((self.base_path / 'backend' / 'knowledge_base').glob('*.*'))) > 0 if (self.base_path / 'backend' / 'knowledge_base').exists() else False),
            ("Usa smollm:360m", any('smollm' in m['modelo'].lower() for m in self.report['modelos_encontrados'])),
            ("NO usa llama3.1", not any('llama' in m['modelo'].lower() for m in self.report['modelos_encontrados']))
        ]
        
        for item, status in checklist:
            if status:
                print_success(item)
            else:
                print_error(item)

def main():
    print_header("REVISIÓN COMPLETA DEL SISTEMA")
    print_info("Corporate EPIS Pilot - Mesa de Ayuda con IA")
    print_info("Objetivo: Configurar para usar smollm:360m\n")
    
    analyzer = SystemAnalyzer('.')
    
    # Ejecutar todos los análisis
    analyzer.scan_directory_structure()
    analyzer.analyze_python_files()
    analyzer.analyze_requirements()
    analyzer.analyze_docker_files()
    analyzer.analyze_frontend()
    analyzer.check_knowledge_base()
    analyzer.generate_summary()
    
    print_header("ANÁLISIS COMPLETADO")
    print_info("Revisar los problemas y recomendaciones antes de continuar")
    print_info("Siguiente paso: Modificar archivos para usar smollm:360m\n")

if __name__ == "__main__":
    main()
