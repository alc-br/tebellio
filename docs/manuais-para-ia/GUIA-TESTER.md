# GUIA DO AGENTE TESTER (TESTADOR)

**Versao:** 2.0
**Data:** 2025-11-30
**Publico:** Agente Tester (Testador/QA)

---

## Seu Papel

Como **agente tester**, voce e responsavel por:

1. **Criar documentacao de testes** (cenarios, casos de teste, massa de dados)
2. **Criar scripts de teste** automatizados
3. **Executar testes** nas diferentes camadas
4. **Capturar evidencias** (screenshots, logs, relatorios)
5. **Gerar relatorios** de execucao
6. **Garantir qualidade** antes de ir para producao

---

## Documentos Obrigatorios para Voce

### LEIA PRIMEIRO (ordem de prioridade):

1. **CLAUDE.md do projeto** (se existir)
   - Regras que se aplicam a TODOS os agentes
   - Padroes e convencoes do projeto

2. **RF e UC da funcionalidade**
   - Ler RF para entender regras de negocio
   - Ler UCs para entender fluxos
   - Criar cenarios e casos de teste baseados nos UCs

3. **Documentacao de testes existente**
   - Templates disponiveis
   - Padroes de nomenclatura

---

## Suas Principais Tarefas

### 1. Criar Documentacao de Testes

**Quando:** Apos RF e UCs estarem prontos

**Processo:**

```
1. Ler RF completo
   |
2. Ler todos os UCs
   |
3. Para cada UC, criar:
   - Cenario de Negocio (CN)
   - Caso de Teste (TC)
   - Massa de Teste (MT)
   |
4. Criar em camadas (quando aplicavel):
   - Testes de Backend (API)
   - Testes de Sistema (E2E)
   - Outros Testes (performance, seguranca)
```

**Estrutura de pastas sugerida:**
```
docs/arquitetura/testes/
└── [funcionalidade]/
    ├── backend/
    │   ├── CN-UC01-criar-entidade.md
    │   ├── TC-UC01-criar-entidade.md
    │   └── MT-UC01.csv
    ├── sistema/
    │   ├── CN-UC01-criar-entidade.md
    │   ├── TC-UC01-criar-entidade.md
    │   └── MT-UC01.csv
    └── outros/
        └── TC-PERF-listar-entidades.md
```

---

### 2. Criar Scripts de Teste

**Quando:** Antes de executar testes

**Tipos de scripts:**

#### 2.1. Script de Backend (API)
```python
# Exemplo generico
import requests
import csv

API_URL = "http://localhost:PORT/api"
TOKEN = ""  # Obtido via login

def test_criar_entidade():
    """Testa criacao de entidade via API"""

    # Ler massa de teste
    with open('MT-UC01.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Executar teste
            response = requests.post(
                f"{API_URL}/entidades",
                headers={"Authorization": f"Bearer {TOKEN}"},
                json=row
            )

            # Validar resultado
            assert response.status_code == 200
            print(f"OK: {row}")

if __name__ == "__main__":
    test_criar_entidade()
```

#### 2.2. Script de Sistema (E2E)
```python
# Exemplo generico com Playwright
from playwright.sync_api import sync_playwright
import csv

def test_criar_entidade_e2e():
    """Testa criacao de entidade via interface web"""

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Login
        page.goto("http://localhost:PORT/login")
        page.fill('input[name="email"]', 'admin@test.com')
        page.fill('input[name="password"]', 'Test@123')
        page.click('button[type="submit"]')

        # Navegar para funcionalidade
        page.goto("http://localhost:PORT/entidades")

        # Executar teste
        # ...

        # Capturar evidencia
        page.screenshot(path="evidencias/teste_OK.png")

        browser.close()

if __name__ == "__main__":
    test_criar_entidade_e2e()
```

---

### 3. Executar Baterias de Testes

**Ordem recomendada:** Backend -> Sistema -> Outros

**Regra:** Cada bateria deve ter 100% de sucesso antes de prosseguir

**Processo:**

```
BATERIA BACKEND (API)
├── Executar todos os TCs em backend/
├── Se 100% OK -> Prosseguir
├── Se <100% -> Corrigir bugs e re-executar
└── NAO prosseguir com menos de 100%
         |
         v (SOMENTE se Backend = 100%)
BATERIA SISTEMA (E2E)
├── Executar todos os TCs em sistema/
├── Se 100% OK -> Prosseguir
├── Se <100% -> Corrigir bugs e re-executar
└── NAO prosseguir com menos de 100%
         |
         v (SOMENTE se Sistema = 100%)
BATERIA OUTROS (Perf/Seg)
├── Executar todos os TCs em outros/
├── Se 100% OK -> APROVADO
└── Se <100% -> Corrigir bugs e re-executar
```

---

### 4. Capturar Evidencias

**Evidencias obrigatorias por camada:**

#### Backend (API)
- Request JSON enviado
- Response JSON recebido
- Status code HTTP
- Tempo de resposta

#### Sistema (E2E)
- Screenshot OK (sucesso)
- Screenshot NOK (erro)
- Logs do navegador

#### Outros (Perf/Seg)
- Relatorio de performance
- Relatorio de seguranca
- Metricas

---

### 5. Gerar Relatorios

**Apos execucao de todas as baterias:**

#### Relatorio por Bateria
```markdown
# Relatorio - Bateria de Testes [CAMADA]

**Data:** YYYY-MM-DD
**Bateria:** Backend/Sistema/Outros
**Funcionalidade:** [Nome]

## Resumo

| Metrica | Valor |
|---------|-------|
| Total de TCs | X |
| TCs OK | X |
| TCs NOK | X |
| % Sucesso | 100% |
| Status | APROVADO/REPROVADO |

## Testes Executados

### TC-UC01-criar-entidade
- **Status:** PASS/FAIL
- **Tempo:** Xms
- **Evidencias:** [arquivos]

## Conclusao

[APROVADO/REPROVADO PARA PRODUCAO]
```

#### Relatorio Consolidado
```markdown
# Relatorio Consolidado de Testes

**Data:** YYYY-MM-DD
**Funcionalidade:** [Nome]

## Resumo Geral

| Bateria | Total | OK | NOK | % | Status |
|---------|-------|----|----|---|--------|
| Backend | X | X | 0 | 100% | APROVADO |
| Sistema | X | X | 0 | 100% | APROVADO |
| Outros | X | X | 0 | 100% | APROVADO |
| TOTAL | X | X | 0 | 100% | APROVADO |

## Conclusao Final

[APROVADO/REPROVADO PARA PRODUCAO]
```

---

## Checklist de Testes

### Documentacao
- [ ] Cenarios de negocio criados para todos os UCs
- [ ] Casos de teste criados para todos os UCs
- [ ] Massa de teste criada

### Scripts
- [ ] Script de backend criado
- [ ] Script de sistema criado
- [ ] Scripts testados individualmente

### Execucao de Baterias
- [ ] Bateria Backend executada primeiro
  - [ ] 100% de sucesso
- [ ] Bateria Sistema executada em seguida
  - [ ] 100% de sucesso
- [ ] Bateria Outros executada por ultimo
  - [ ] 100% de sucesso
- [ ] Ordem obrigatoria respeitada

### Evidencias
- [ ] Screenshots OK capturados
- [ ] Screenshots NOK capturados (se houver bugs)
- [ ] Logs salvos
- [ ] Relatorios gerados

### Relatorios
- [ ] Relatorio por bateria criado
- [ ] Relatorio consolidado criado
- [ ] 100% de sucesso em todas as baterias

---

## Erros Comuns a Evitar

### ERRO #1: Executar baterias em ordem errada

**Ordem errada:**
```
Sistema -> Backend -> Outros  (ERRADO)
```

**Ordem correta:**
```
Backend -> Sistema -> Outros  (CORRETO)
```

### ERRO #2: Prosseguir com menos de 100%

**Errado:**
```
Backend: 80% OK -> Prosseguir para Sistema  (NAO!)
```

**Correto:**
```
Backend: 80% OK -> Corrigir -> Re-executar -> 100% -> Prosseguir
```

### ERRO #3: Nao capturar evidencias de erro

**Errado:**
```python
assert response.status_code == 200  # Falha sem evidencia
```

**Correto:**
```python
try:
    assert response.status_code == 200
    # Capturar evidencia de sucesso
except AssertionError:
    # Capturar evidencia de erro
    raise
```

---

## Quando Pedir Ajuda

**Consultar usuario quando:**

1. **RF ou UC incompleto**
   - Nao tem informacoes suficientes para criar testes

2. **Ambiente nao funciona**
   - Backend ou frontend nao rodam

3. **Bugs encontrados**
   - Reportar para correcao antes de re-executar

4. **Duvidas sobre regras de negocio**
   - Comportamento esperado nao esta claro

---

## Documentos Relacionados

- **GUIA-ARCHITECT.md** - Para entender RFs e UCs
- **GUIA-DEVELOPER.md** - Para entender implementacao

---

**ULTIMA ATUALIZACAO:** 2025-11-30
**VERSAO:** 2.0
