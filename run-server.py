#!/usr/bin/env python3
"""
GED Notarial SaaS - Production Server Startup Script
====================================================
Script para iniciar o sistema em PRODUÇÃO no servidor VPS.

Servidor: 31.220.80.40 (Contabo)
Autor: Anderson Luiz Chipak
Versão: 1.0
"""

import os
import sys
import subprocess
import time
import signal
from pathlib import Path

# Cores para output
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

# Diretórios
PROJECT_ROOT = Path(__file__).parent
DEPLOY_DIR = PROJECT_ROOT / ".deploy"

def print_header(message: str):
    print(f"\n{Colors.HEADER}{Colors.BOLD}{'='*70}{Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}{message.center(70)}{Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}{'='*70}{Colors.ENDC}\n")

def print_success(message: str):
    print(f"{Colors.OKGREEN}✓ {message}{Colors.ENDC}")

def print_error(message: str):
    print(f"{Colors.FAIL}✗ {message}{Colors.ENDC}")

def print_info(message: str):
    print(f"{Colors.OKCYAN}ℹ {message}{Colors.ENDC}")

def print_warning(message: str):
    print(f"{Colors.WARNING}⚠ {message}{Colors.ENDC}")

def check_docker():
    """Verifica se Docker está instalado"""
    try:
        subprocess.run(
            ["docker", "--version"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=True
        )
        return True
    except:
        return False

def check_docker_compose():
    """Verifica se Docker Compose está instalado"""
    try:
        subprocess.run(
            ["docker-compose", "--version"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=True
        )
        return True
    except:
        return False

def check_env_file():
    """Verifica se .env.prod existe"""
    env_file = PROJECT_ROOT / ".env.prod"

    if not env_file.exists():
        print_error(".env.prod não encontrado!")
        print_info("Crie o arquivo .env.prod com as variáveis de produção.")
        print_info("Use .deploy/.env.example como base.")
        return False

    # Verificar se variáveis críticas foram configuradas
    with open(env_file, 'r') as f:
        content = f.read()

    critical_vars = ['DB_PASS', 'JWT_SECRET', 'REDIS_PASSWORD']
    unconfigured = []

    for var in critical_vars:
        if f'{var}=CHANGE_' in content or f'{var}=GERE_' in content:
            unconfigured.append(var)

    if unconfigured:
        print_warning(f"Variáveis não configuradas: {', '.join(unconfigured)}")
        print_info("Por favor, configure estas variáveis antes de continuar.")
        response = input(f"\n{Colors.WARNING}Deseja continuar mesmo assim? (s/N): {Colors.ENDC}")
        if response.lower() != 's':
            return False

    return True

def stop_containers():
    """Para containers anteriores"""
    print_info("Parando containers anteriores...")
    os.chdir(PROJECT_ROOT)
    subprocess.run(
        ["docker-compose", "-f", ".deploy/docker-compose.prod.yml", "down"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

def pull_latest_code():
    """Atualiza código do Git"""
    print_info("Atualizando código do repositório...")
    result = subprocess.run(
        ["git", "pull", "origin", "main"],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print_warning("Não foi possível fazer git pull. Continuando com código atual...")
    else:
        print_success("Código atualizado!")

def build_images():
    """Build das imagens Docker"""
    print_info("Fazendo build das imagens Docker...")
    print_info("Isso pode levar alguns minutos...")

    os.chdir(PROJECT_ROOT)
    result = subprocess.run(
        ["docker-compose", "-f", ".deploy/docker-compose.prod.yml", "build"],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print_error("Falha ao fazer build das imagens!")
        print(result.stderr)
        return False

    print_success("Build concluído!")
    return True

def start_containers():
    """Inicia os containers"""
    print_info("Iniciando containers de produção...")

    os.chdir(PROJECT_ROOT)
    result = subprocess.run(
        ["docker-compose", "-f", ".deploy/docker-compose.prod.yml", "up", "-d"],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print_error("Falha ao iniciar containers!")
        print(result.stderr)
        return False

    print_success("Containers iniciados!")
    return True

def wait_for_services():
    """Aguarda serviços ficarem prontos"""
    print_info("Aguardando serviços iniciarem...")

    services = ['postgres', 'redis', 'backend', 'frontend', 'nginx']
    max_attempts = 30

    for attempt in range(max_attempts):
        time.sleep(2)
        result = subprocess.run(
            ["docker-compose", "-f", ".deploy/docker-compose.prod.yml", "ps"],
            capture_output=True,
            text=True
        )

        running_count = result.stdout.count('Up')
        if running_count >= len(services):
            print_success("Todos os serviços estão rodando!")
            return True

        print(f"Aguardando... ({attempt + 1}/{max_attempts})", end='\r')

    print_warning("\nAlguns serviços podem não ter iniciado completamente.")
    return True

def show_status():
    """Mostra status dos containers"""
    print_info("Status dos containers:")
    os.chdir(PROJECT_ROOT)
    subprocess.run(
        ["docker-compose", "-f", ".deploy/docker-compose.prod.yml", "ps"]
    )

def show_logs():
    """Mostra logs recentes"""
    print_info("\nLogs recentes (últimas 20 linhas):")
    os.chdir(PROJECT_ROOT)
    subprocess.run(
        ["docker-compose", "-f", ".deploy/docker-compose.prod.yml", "logs", "--tail=20"]
    )

def print_production_info():
    """Imprime informações de produção"""
    print_header("SISTEMA EM PRODUÇÃO - ATIVO!")

    print(f"{Colors.OKGREEN}{Colors.BOLD}🚀 SERVIÇOS DISPONÍVEIS:{Colors.ENDC}\n")

    print(f"{Colors.OKCYAN}  • Frontend        → http://31.220.80.40{Colors.ENDC}")
    print(f"{Colors.OKCYAN}  • Backend API     → http://31.220.80.40/api{Colors.ENDC}")
    print(f"{Colors.OKCYAN}  • Swagger Docs    → http://31.220.80.40/api/docs{Colors.ENDC}")

    print(f"\n{Colors.WARNING}{Colors.BOLD}📊 MONITORAMENTO:{Colors.ENDC}")
    print(f"{Colors.WARNING}  Ver logs:         docker-compose -f .deploy/docker-compose.prod.yml logs -f{Colors.ENDC}")
    print(f"{Colors.WARNING}  Ver status:       docker-compose -f .deploy/docker-compose.prod.yml ps{Colors.ENDC}")
    print(f"{Colors.WARNING}  Reiniciar:        docker-compose -f .deploy/docker-compose.prod.yml restart{Colors.ENDC}")

    print(f"\n{Colors.FAIL}{Colors.BOLD}⚠️  PARAR SISTEMA:{Colors.ENDC}")
    print(f"{Colors.FAIL}  docker-compose -f .deploy/docker-compose.prod.yml down{Colors.ENDC}\n")

def cleanup(signum=None, frame=None):
    """Cleanup em caso de interrupção"""
    print(f"\n\n{Colors.WARNING}Processo interrompido.{Colors.ENDC}")
    print_info("Os containers continuarão rodando em background.")
    print_info("Use 'docker-compose -f .deploy/docker-compose.prod.yml down' para parar.")
    sys.exit(0)

def main():
    """Função principal"""
    signal.signal(signal.SIGINT, cleanup)
    signal.signal(signal.SIGTERM, cleanup)

    try:
        print_header("GED NOTARIAL SaaS - PRODUCTION DEPLOYMENT")

        # 1. Verificar Docker
        print_header("VERIFICANDO AMBIENTE")
        if not check_docker():
            print_error("Docker não está instalado!")
            print_info("Instale com: curl -fsSL https://get.docker.com | sh")
            sys.exit(1)
        print_success("Docker instalado")

        if not check_docker_compose():
            print_error("Docker Compose não está instalado!")
            sys.exit(1)
        print_success("Docker Compose instalado")

        # 2. Verificar .env.prod
        if not check_env_file():
            sys.exit(1)
        print_success("Arquivo .env.prod configurado")

        # 3. Parar containers anteriores
        print_header("PREPARANDO DEPLOY")
        stop_containers()

        # 4. Atualizar código (opcional)
        if os.path.exists(PROJECT_ROOT / ".git"):
            pull_latest_code()

        # 5. Build das imagens
        print_header("BUILD DAS IMAGENS")
        if not build_images():
            sys.exit(1)

        # 6. Iniciar containers
        print_header("INICIANDO SERVIÇOS")
        if not start_containers():
            sys.exit(1)

        # 7. Aguardar serviços
        wait_for_services()

        # 8. Mostrar status
        print_header("STATUS DOS SERVIÇOS")
        show_status()

        # 9. Mostrar logs
        show_logs()

        # 10. Informações finais
        print_production_info()

        print_success("\n✅ Deploy concluído com sucesso!")
        print_info("Os containers estão rodando em background.")

    except Exception as e:
        print_error(f"\nErro durante o deploy: {e}")
        print_info("Verifique os logs para mais detalhes.")
        sys.exit(1)

if __name__ == "__main__":
    main()
