#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GED Notarial SaaS - Startup Script
===================================
Script de inicializa--o autom-tica do ambiente de desenvolvimento.

Autor: Anderson Luiz Chipak
Projeto: Sistema GED Notarial SaaS
Vers-o: 1.0
"""

import os
import sys
import subprocess
import time
import signal
from pathlib import Path
from typing import List, Optional

# Cores para output no terminal
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

# Diret-rios do projeto
PROJECT_ROOT = Path(__file__).parent
SYSTEM_DIR = PROJECT_ROOT / "system"
BACKEND_DIR = SYSTEM_DIR / "backend"
FRONTEND_DIR = SYSTEM_DIR / "frontend"
DATABASE_DIR = SYSTEM_DIR / "database"

# Processos em execu--o
processes: List[subprocess.Popen] = []

# Docker Compose command (will be detected)
DOCKER_COMPOSE_CMD = []

def print_header(message: str):
    """Imprime cabe-alho formatado"""
    print(f"\n{Colors.HEADER}{Colors.BOLD}{'='*70}{Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}{message.center(70)}{Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}{'='*70}{Colors.ENDC}\n")

def print_success(message: str):
    """Imprime mensagem de sucesso"""
    print(f"{Colors.OKGREEN} {message}{Colors.ENDC}")

def print_error(message: str):
    """Imprime mensagem de erro"""
    print(f"{Colors.FAIL} {message}{Colors.ENDC}")

def print_info(message: str):
    """Imprime mensagem informativa"""
    print(f"{Colors.OKCYAN}9 {message}{Colors.ENDC}")

def print_warning(message: str):
    """Imprime mensagem de aviso"""
    print(f"{Colors.WARNING}- {message}{Colors.ENDC}")

def check_command(command: str) -> bool:
    """Verifica se um comando est- dispon-vel no PATH"""
    try:
        subprocess.run(
            [command, "--version"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=True
        )
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False

def detect_docker_compose():
    """Detecta qual comando do Docker Compose est- dispon-vel"""
    global DOCKER_COMPOSE_CMD

    # Try docker compose (v2)
    try:
        subprocess.run(
            ["docker", "compose", "version"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=True
        )
        DOCKER_COMPOSE_CMD = ["docker", "compose"]
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        pass

    # Try docker-compose (v1)
    try:
        subprocess.run(
            ["docker-compose", "--version"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=True
        )
        DOCKER_COMPOSE_CMD = ["docker-compose"]
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        pass

    return False

def check_dependencies():
    """Verifica se todas as depend-ncias necess-rias est-o instaladas"""
    print_header("VERIFICANDO DEPEND-NCIAS")

    all_ok = True

    # Check Docker
    if check_command("docker"):
        print_success("Docker instalado")
    else:
        print_error("Docker N-O encontrado")
        all_ok = False

    # Check Docker Compose (v1 or v2)
    if detect_docker_compose():
        print_success("Docker Compose instalado")
    else:
        print_error("Docker Compose N-O encontrado")
        all_ok = False

    # Check Node.js
    if check_command("node"):
        print_success("Node.js instalado")
    else:
        print_error("Node.js N-O encontrado")
        all_ok = False

    # Check npm
    if check_command("npm"):
        print_success("npm instalado")
    else:
        print_error("npm N-O encontrado")
        all_ok = False

    if not all_ok:
        print_error("\nAlgumas depend-ncias est-o faltando!")
        print_info("Por favor, instale todas as depend-ncias antes de continuar.")
        sys.exit(1)

    print_success("\nTodas as depend-ncias est-o instaladas!")

def check_env_file():
    """Verifica se o arquivo .env existe"""
    env_file = DATABASE_DIR / ".env"
    env_example = DATABASE_DIR / ".env.example"

    if not env_file.exists():
        if env_example.exists():
            print_warning(f"Arquivo .env n-o encontrado em {DATABASE_DIR}")
            print_info("Copiando .env.example para .env...")

            with open(env_example, 'r') as src:
                content = src.read()

            with open(env_file, 'w') as dst:
                dst.write(content)

            print_success(".env criado!")
            print_warning("-  IMPORTANTE: Configure as vari-veis no arquivo .env antes de continuar!")
            print_info(f"Arquivo localizado em: {env_file}")

            response = input(f"\n{Colors.WARNING}Deseja continuar mesmo assim? (s/N): {Colors.ENDC}")
            if response.lower() != 's':
                print_info("Abortado pelo usu-rio.")
                sys.exit(0)
        else:
            print_error(f".env.example n-o encontrado em {DATABASE_DIR}")
            sys.exit(1)

def start_docker():
    """Inicia os containers Docker"""
    print_header("INICIANDO INFRAESTRUTURA (DOCKER)")

    os.chdir(DATABASE_DIR)

    print_info("Parando containers anteriores (se houver)...")
    subprocess.run(
        DOCKER_COMPOSE_CMD + ["down"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    print_info("Iniciando PostgreSQL, Redis e pgAdmin...")
    result = subprocess.run(
        DOCKER_COMPOSE_CMD + ["up", "-d"],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print_error("Falha ao iniciar Docker!")
        print(result.stderr)
        sys.exit(1)

    print_success("Containers Docker iniciados!")

    # Aguardar banco de dados ficar pronto
    print_info("Aguardando PostgreSQL ficar pronto...")
    max_attempts = 30
    for attempt in range(max_attempts):
        time.sleep(1)
        result = subprocess.run(
            ["docker", "exec", "saas_db", "pg_isready", "-U", "admin"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        if result.returncode == 0:
            print_success("PostgreSQL est- pronto!")
            break
        print(f"Tentativa {attempt + 1}/{max_attempts}...", end='\r')
    else:
        print_error("\nPostgreSQL n-o ficou pronto no tempo esperado!")
        sys.exit(1)

def setup_backend():
    """Configura e inicia o backend"""
    print_header("CONFIGURANDO BACKEND (NestJS)")

    os.chdir(BACKEND_DIR)

    # Verificar se node_modules existe
    if not (BACKEND_DIR / "node_modules").exists():
        print_info("Instalando depend-ncias do backend...")
        result = subprocess.run(["npm", "install"], capture_output=True, text=True)
        if result.returncode != 0:
            print_error("Falha ao instalar depend-ncias!")
            print(result.stderr)
            sys.exit(1)
        print_success("Depend-ncias instaladas!")

    # Gerar Prisma Client
    print_info("Gerando Prisma Client...")
    result = subprocess.run(
        ["npx", "prisma", "generate"],
        capture_output=True,
        text=True
    )
    if result.returncode != 0:
        print_error("Falha ao gerar Prisma Client!")
        print(result.stderr)
        sys.exit(1)
    print_success("Prisma Client gerado!")

    # Rodar migrations
    print_info("Executando migrations do banco de dados...")
    result = subprocess.run(
        ["npx", "prisma", "migrate", "dev", "--name", "init"],
        capture_output=True,
        text=True
    )
    if result.returncode != 0:
        # Pode falhar se j- rodou antes, n-o - cr-tico
        print_warning("Migrations j- podem ter sido executadas anteriormente")
    else:
        print_success("Migrations executadas!")

    # Iniciar backend em background
    print_info("Iniciando servidor backend...")
    backend_process = subprocess.Popen(
        ["npm", "run", "start:dev"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    processes.append(backend_process)

    # Aguardar backend ficar pronto
    print_info("Aguardando backend inicializar...")
    time.sleep(5)  # Dar tempo para NestJS iniciar

    if backend_process.poll() is None:
        print_success("Backend iniciado com sucesso!")
    else:
        print_error("Backend falhou ao iniciar!")
        sys.exit(1)

def setup_frontend():
    """Configura e inicia o frontend"""
    print_header("CONFIGURANDO FRONTEND (Angular)")

    os.chdir(FRONTEND_DIR)

    # Verificar se node_modules existe
    if not (FRONTEND_DIR / "node_modules").exists():
        print_info("Instalando depend-ncias do frontend...")
        result = subprocess.run(["npm", "install"], capture_output=True, text=True)
        if result.returncode != 0:
            print_error("Falha ao instalar depend-ncias!")
            print(result.stderr)
            sys.exit(1)
        print_success("Depend-ncias instaladas!")

    # Iniciar frontend em background
    print_info("Iniciando servidor frontend...")
    frontend_process = subprocess.Popen(
        ["npm", "start"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    processes.append(frontend_process)

    print_success("Frontend iniciando...")

def print_status():
    """Imprime o status final e URLs"""
    print_header("AMBIENTE INICIADO COM SUCESSO!")

    print(f"{Colors.OKGREEN}{Colors.BOLD}=- SERVI-OS DISPON-VEIS:{Colors.ENDC}\n")

    services = [
        ("Frontend (Angular)", "http://localhost:4200", Colors.OKCYAN),
        ("Backend (NestJS)", "http://localhost:3000", Colors.OKBLUE),
        ("Swagger API Docs", "http://localhost:3000/api/docs", Colors.OKBLUE),
        ("pgAdmin", "http://localhost:5050", Colors.WARNING),
        ("PostgreSQL", "localhost:5432", Colors.OKGREEN),
        ("Redis", "localhost:6379", Colors.OKGREEN),
    ]

    for name, url, color in services:
        print(f"{color}  {name:20} -> {url}{Colors.ENDC}")

    print(f"\n{Colors.WARNING}{Colors.BOLD}== CREDENCIAIS pgAdmin:{Colors.ENDC}")
    print(f"{Colors.WARNING}  Email: admin@saas.com{Colors.ENDC}")
    print(f"{Colors.WARNING}  Senha: admin{Colors.ENDC}")

    print(f"\n{Colors.FAIL}{Colors.BOLD}-  PARA PARAR TODOS OS SERVI-OS:{Colors.ENDC}")
    print(f"{Colors.FAIL}  Pressione Ctrl+C{Colors.ENDC}\n")

def cleanup(signum=None, frame=None):
    """Limpa recursos e para todos os processos"""
    print(f"\n\n{Colors.WARNING}Encerrando servicos...{Colors.ENDC}")

    # Parar processos Node
    for proc in processes:
        try:
            proc.terminate()
            proc.wait(timeout=5)
        except:
            proc.kill()

    # Parar Docker
    print_info("Parando containers Docker...")
    os.chdir(DATABASE_DIR)
    subprocess.run(
        DOCKER_COMPOSE_CMD + ["down"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    print_success("\n Todos os servi-os foram encerrados!")
    sys.exit(0)

def main():
    """Fun--o principal"""
    # Configurar handler para Ctrl+C
    signal.signal(signal.SIGINT, cleanup)
    signal.signal(signal.SIGTERM, cleanup)

    try:
        print_header("GED NOTARIAL SaaS - STARTUP SCRIPT v1.0")

        # 1. Verificar depend-ncias
        check_dependencies()

        # 2. Verificar arquivo .env
        check_env_file()

        # 3. Iniciar Docker
        start_docker()

        # 4. Configurar e iniciar backend
        setup_backend()

        # 5. Configurar e iniciar frontend
        setup_frontend()

        # 6. Exibir status
        time.sleep(3)  # Dar tempo para tudo inicializar
        print_status()

        # 7. Manter rodando
        print_info("Mantendo servi-os em execu--o... (Pressione Ctrl+C para parar)")
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        cleanup()
    except Exception as e:
        print_error(f"\nErro inesperado: {e}")
        cleanup()

if __name__ == "__main__":
    main()
