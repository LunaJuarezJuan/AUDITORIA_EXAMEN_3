"""
Script para configurar el sistema para usar smollm:360m
Modifica automáticamente todos los archivos necesarios
"""

import os
import re
from pathlib import Path

# Colores
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'

def print_header(text):
    print(f"\n{BLUE}{'='*70}{RESET}")
    print(f"{BLUE}{text:^70}{RESET}")
    print(f"{BLUE}{'='*70}{RESET}\n")

def print_success(text):
    print(f"{GREEN}✓ {text}{RESET}")

def print_error(text):
    print(f"{RED}✗ {text}{RESET}")

def print_warning(text):
    print(f"{YELLOW}⚠ {text}{RESET}")

def backup_file(filepath):
    """Crea backup del archivo original"""
    backup_path = f"{filepath}.backup"
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    with open(backup_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print_success(f"Backup creado: {backup_path}")

def replace_model_in_file(filepath, old_models, new_model):
    """Reemplaza referencias de modelos antiguos por el nuevo"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        changes_made = []
        
        # Patrones a reemplazar
        patterns = [
            (r'model\s*=\s*["\']llama3\.1:8b["\']', f'model="{new_model}"'),
            (r'model\s*=\s*["\']llama3\.1["\']', f'model="{new_model}"'),
            (r'model\s*=\s*["\']llama[^"\']*["\']', f'model="{new_model}"'),
            (r'Ollama\s*\(\s*model\s*=\s*["\']llama[^"\']*["\']', f'Ollama(model="{new_model}"'),
            (r'MODEL_NAME\s*=\s*["\']llama[^"\']*["\']', f'MODEL_NAME="{new_model}"'),
        ]
        
        for pattern, replacement in patterns:
            matches = re.findall(pattern, content)
            if matches:
                content = re.sub(pattern, replacement, content)
                changes_made.append(f"Patrón '{pattern[:30]}...' reemplazado")
        
        if content != original_content:
            # Crear backup antes de modificar
            backup_file(filepath)
            
            # Escribir nuevo contenido
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            
            print_success(f"Archivo modificado: {filepath}")
            for change in changes_made:
                print(f"  - {change}")
            return True
        else:
            print_warning(f"No se encontraron cambios necesarios en: {filepath}")
            return False
            
    except Exception as e:
        print_error(f"Error al procesar {filepath}: {e}")
        return False

def verify_ollama_model():
    """Verifica que el modelo smollm:360m esté disponible en Ollama"""
    print_header("VERIFICANDO MODELO OLLAMA")
    
    try:
        import subprocess
        result = subprocess.run(['ollama', 'list'], capture_output=True, text=True)
        
        if 'smollm:360m' in result.stdout:
            print_success("Modelo smollm:360m encontrado en Ollama")
            return True
        else:
            print_warning("Modelo smollm:360m NO encontrado en Ollama")
            print_warning("Ejecuta: ollama pull smollm:360m")
            return False
    except Exception as e:
        print_error(f"No se pudo verificar Ollama: {e}")
        print_warning("Asegúrate de tener Ollama instalado")
        return False

def main():
    print_header("CONFIGURACIÓN AUTOMÁTICA PARA smollm:360m")
    
    new_model = "smollm:360m"
    old_models = ["llama3.1:8b", "llama3.1", "llama"]
    
    # Archivos a modificar
    files_to_check = [
        'backend/main.py',
        'backend/ingest.py',
    ]
    
    modified_files = []
    
    for filepath in files_to_check:
        if os.path.exists(filepath):
            print(f"\n{YELLOW}Procesando: {filepath}{RESET}")
            if replace_model_in_file(filepath, old_models, new_model):
                modified_files.append(filepath)
        else:
            print_error(f"Archivo no encontrado: {filepath}")
    
    # Verificar modelo en Ollama
    verify_ollama_model()
    
    # Resumen
    print_header("RESUMEN DE CAMBIOS")
    
    if modified_files:
        print_success(f"Archivos modificados: {len(modified_files)}")
        for f in modified_files:
            print(f"  ✓ {f} (backup en {f}.backup)")
    else:
        print_warning("No se modificaron archivos")
    
    print("\n" + "="*70)
    print(f"{GREEN}CONFIGURACIÓN COMPLETADA{RESET}")
    print("="*70)
    
    print(f"\n{YELLOW}PASOS SIGUIENTES:{RESET}")
    print("1. Verificar que Ollama tenga el modelo:")
    print(f"   {BLUE}ollama pull smollm:360m{RESET}")
    print("\n2. Probar el modelo:")
    print(f"   {BLUE}ollama run smollm:360m \"Hola\"{RESET}")
    print("\n3. Levantar el sistema:")
    print(f"   {BLUE}docker-compose up --build{RESET}")
    print("\n4. Verificar funcionamiento:")
    print(f"   {BLUE}http://localhost:5173{RESET}")

if __name__ == "__main__":
    main()
