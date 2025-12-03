# Matriz de Rastreabilidade - RF072 - Backend

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF072 - Validacao de Paginacao
**Camada:** Backend
**Status:** Planejamento

---

## Visao Geral

### Objetivo
Garantir cobertura completa de testes para todas as regras de negocio e casos de uso do RF072 no backend.

### Escopo
- Logica de validacao de paginacao
- Calculos matematicos (formulas duplex)
- Deteccao de inconsistencias
- Correcoes e auditoria

---

## Matriz Principal: UC x Cenarios x Testes

| Caso de Uso | Cenario | Caso de Teste | Regra de Negocio | Status |
|-------------|---------|---------------|------------------|--------|
| UC01 - Validar Insercao Simplex | CN01-BE | TC01.01 | RN-072.1 | Pendente |
| UC01 - Validar Insercao Simplex | CN02-BE | TC01.02 | RN-072.1 | Pendente |
| UC01 - Validar Insercao Simplex | CN03-BE | TC01.03 | RN-072.1 | Pendente |
| UC01 - Validar Insercao Simplex | CN04-BE | TC01.04 | RN-072.1 | Pendente |
| UC01 - Validar Insercao Simplex | CN05-BE | TC01.05 | RN-072.1 | Pendente |
| UC02 - Validar Insercao Duplex | CN06-BE | TC02.01 | RN-072.2 | Pendente |
| UC02 - Validar Insercao Duplex | CN07-BE | TC02.02 | RN-072.2 | Pendente |
| UC02 - Validar Insercao Duplex | CN08-BE | TC02.03 | RN-072.2 | Pendente |
| UC02 - Validar Insercao Duplex | CN09-BE | TC02.04 | RN-072.3 | Pendente |
| UC02 - Validar Insercao Duplex | CN10-BE | TC02.05 | RN-072.2 | Pendente |
| UC03 - Detectar Lacunas | CN11-BE | TC03.01 | RN-072.4 | Pendente |
| UC03 - Detectar Lacunas | CN12-BE | TC03.02 | RN-072.4 | Pendente |
| UC03 - Detectar Lacunas | CN13-BE | TC03.03 | RN-072.4 | Pendente |
| UC03 - Detectar Lacunas | CN14-BE | TC03.04 | RN-072.4 | Pendente |
| UC03 - Detectar Lacunas | CN15-BE | TC03.05 | RN-072.4 | Pendente |
| UC04 - Corrigir Sequencia | CN16-BE | TC04.01 | RN-072.4 | Pendente |
| UC04 - Corrigir Sequencia | CN17-BE | TC04.02 | RN-072.4 | Pendente |
| UC04 - Corrigir Sequencia | CN18-BE | TC04.03 | RN-072.4 | Pendente |
| UC04 - Corrigir Sequencia | CN19-BE | TC04.04 | RN-072.4 | Pendente |
| UC04 - Corrigir Sequencia | CN20-BE | TC04.05 | RN-072.4 | Pendente |
| Validacao de Calculos | CN21-BE | TC05.01 | RN-072.2 | Pendente |
| Validacao de Calculos | CN22-BE | TC05.02 | RN-072.2, RN-072.3 | Pendente |
| Validacao de Calculos | CN23-BE | TC05.03 | RN-072.1, RN-072.2 | Pendente |

**Total:** 23 casos de teste

---

## Cobertura por Regra de Negocio

### RN-072.1: Simplex nao aceita verso

| Cenario | Teste | Validacao |
|---------|-------|-----------|
| CN01-BE | TC01.01 | Insercao normal aceita apenas FRENTE |
| CN02-BE | TC01.02 | Multiplas insercoes sequenciais FRENTE |
| CN03-BE | TC01.03 | Rejeicao explicita de VERSO |
| CN04-BE | TC01.04 | Posicao especifica apenas FRENTE |
| CN05-BE | TC01.05 | Duplicidade em FRENTE |
| CN23-BE | TC05.03 | Calculo proxima pagina (simplex) |

**Cobertura:** 6 testes

---

### RN-072.2: Duplex exige sequencia frente-verso

| Cenario | Teste | Validacao |
|---------|-------|-----------|
| CN06-BE | TC02.01 | Insercao de FRENTE cria folha PARCIAL |
| CN07-BE | TC02.02 | Insercao de VERSO completa folha |
| CN08-BE | TC02.03 | VERSO sem FRENTE e bloqueado |
| CN10-BE | TC02.05 | Sequencia correta multiplas folhas |
| CN21-BE | TC05.01 | Formulas matematicas duplex |
| CN22-BE | TC05.02 | Estados de folha (VAZIA, PARCIAL, COMPLETA) |
| CN23-BE | TC05.03 | Calculo proxima pagina (duplex) |

**Cobertura:** 7 testes

---

### RN-072.3: Permite verso em branco

| Cenario | Teste | Validacao |
|---------|-------|-----------|
| CN09-BE | TC02.04 | Marcacao de verso como EM_BRANCO |
| CN17-BE | TC04.02 | Correcao marcando verso branco |
| CN22-BE | TC05.02 | Estado folha com verso branco |

**Cobertura:** 3 testes

---

### RN-072.4: Deteccao e correcao de inconsistencias

| Cenario | Teste | Validacao |
|---------|-------|-----------|
| CN11-BE | TC03.01 | Deteccao pagina faltante (simplex) |
| CN12-BE | TC03.02 | Deteccao verso faltante (duplex) |
| CN13-BE | TC03.03 | Deteccao duplicidade |
| CN14-BE | TC03.04 | Relatorio completo de integridade |
| CN15-BE | TC03.05 | Livro integro (sem lacunas) |
| CN16-BE | TC04.01 | Correcao por insercao |
| CN17-BE | TC04.02 | Correcao por marcacao branco |
| CN18-BE | TC04.03 | Correcao por renumeracao |
| CN19-BE | TC04.04 | Rejeicao de correcao invalida |
| CN20-BE | TC04.05 | Auditoria de correcoes |

**Cobertura:** 10 testes

---

## Cobertura por Componente Backend

### Models

| Componente | Cenarios | Testes | Metodos Testados |
|------------|----------|--------|------------------|
| Pagina | CN01-CN05, CN06-CN10 | TC01.01-TC02.05 | create, validate, save |
| Folha | CN06-CN10, CN21-CN22 | TC02.01-TC02.05, TC05.02 | adicionar_frente, adicionar_verso, calcular_estado |
| Livro | CN01-CN23 | TC01.01-TC05.03 | proxima_pagina, validar_integridade |

**Cobertura Esperada:** 90%+

---

### Services

| Service | Cenarios | Testes | Metodos Testados |
|---------|----------|--------|------------------|
| PaginacaoService | CN01-CN10 | TC01.01-TC02.05 | inserir_pagina, validar_tipo_pagina |
| ValidacaoService | CN11-CN15 | TC03.01-TC03.05 | detectar_lacunas, gerar_relatorio |
| CorrecaoService | CN16-CN20 | TC04.01-TC04.05 | inserir_faltante, renumerar, auditar |
| CalculoService | CN21-CN23 | TC05.01-TC05.03 | calcular_pagina_frente, calcular_pagina_verso, calcular_folha |

**Cobertura Esperada:** 95%+

---

### Validators

| Validator | Cenarios | Testes | Validacoes |
|-----------|----------|--------|------------|
| SimplexValidator | CN01-CN05 | TC01.01-TC01.05 | validar_tipo, validar_duplicidade |
| DuplexValidator | CN06-CN10 | TC02.01-TC02.05 | validar_sequencia, validar_frente_existe |
| IntegridadeValidator | CN11-CN15 | TC03.01-TC03.05 | validar_sequencia_completa, detectar_tipos_lacuna |

**Cobertura Esperada:** 95%+

---

### API Views

| Endpoint | Cenarios | Testes | HTTP Methods |
|----------|----------|--------|--------------|
| /livros/{id}/paginas | CN01-CN10 | TC01.01-TC02.05 | POST |
| /livros/{id}/validar-integridade | CN11-CN15 | TC03.01-TC03.05 | GET |
| /livros/{id}/relatorio-integridade | CN14-BE | TC03.04 | GET |
| /livros/{id}/corrigir-paginacao | CN16-CN20 | TC04.01-TC04.05 | POST |
| /livros/{id}/auditoria | CN20-BE | TC04.05 | GET |

**Cobertura Esperada:** 85%+

---

## Matriz de Dependencias

### Dependencias Entre Testes

```
TC01.01 (base simplex)
  |
  +-- TC01.02 (sequencial)
  +-- TC01.04 (posicao especifica)
      |
      +-- TC04.01 (correcao insercao)

TC02.01 (base duplex)
  |
  +-- TC02.02 (verso apos frente)
  +-- TC02.04 (verso branco)
      |
      +-- TC04.02 (correcao verso branco)

TC03.01 (detectar lacunas)
  |
  +-- TC04.01, TC04.02, TC04.03 (correcoes)

TC05.01, TC05.02 (calculos)
  |
  +-- TC01.*, TC02.* (todos insercoes)
```

---

## Dados de Teste

### Fixtures Necessarias

| Fixture | Uso | Cenarios |
|---------|-----|----------|
| livro_simplex | Livro vazio SIMPLEX | CN01-CN05, CN11, CN16, CN18, CN23 |
| livro_duplex | Livro vazio DUPLEX | CN06-CN10, CN12, CN17 |
| livro_simplex_com_paginas | Livro SIMPLEX com lacunas | CN04, CN05, CN11, CN16 |
| livro_duplex_com_folhas | Livro DUPLEX completo | CN10, CN15 |
| admin_user | Usuario admin | CN20 |

---

### Dados de Imagem

```python
# Mock de imagens para testes
IMAGEM_MOCK_BASE64 = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=="

# Factory para gerar imagens
class ImagemFactory:
    @staticmethod
    def gerar_frente(numero):
        return f"FRENTE_{numero}_" + IMAGEM_MOCK_BASE64

    @staticmethod
    def gerar_verso(numero):
        return f"VERSO_{numero}_" + IMAGEM_MOCK_BASE64
```

---

## Casos Extremos (Edge Cases)

### Edge Cases Cobertos

| Edge Case | Cenario | Teste |
|-----------|---------|-------|
| Primeiro pagina do livro | CN01-BE | TC01.01 |
| Livro vazio | CN01-BE, CN06-BE | TC01.01, TC02.01 |
| Tentativa verso antes frente | CN08-BE | TC02.03 |
| Numero duplicado | CN05-BE, CN13-BE | TC01.05, TC03.03 |
| Multiplas lacunas | CN14-BE | TC03.04 |
| Renumeracao em cascata | CN18-BE | TC04.03 |
| Folha 1 sem verso | CN12-BE | TC03.02 |
| Livro 100% integro | CN15-BE | TC03.05 |

---

## Metricas de Qualidade

### Criterios de Aceitacao

| Metrica | Valor Minimo | Valor Alvo |
|---------|--------------|------------|
| Cobertura de Codigo | 80% | 90% |
| Cobertura de Branches | 75% | 85% |
| Testes Passando | 100% | 100% |
| Tempo de Execucao | < 30s | < 20s |
| Complexidade Ciclomatica | < 10 | < 7 |

---

### Distribuicao de Cobertura

```
UC01 (Simplex):         5 testes  (21.7%)
UC02 (Duplex):          5 testes  (21.7%)
UC03 (Detectar):        5 testes  (21.7%)
UC04 (Corrigir):        5 testes  (21.7%)
Calculos:               3 testes  (13.0%)
                       ──────────
Total:                 23 testes (100.0%)
```

---

## Automacao e CI/CD

### Pipeline de Testes

```yaml
# .gitlab-ci.yml (exemplo)

test:backend:rf072:
  stage: test
  script:
    - pytest tests/test_rf072_backend.py -v --cov --cov-report=xml
    - coverage report --fail-under=80
  coverage: '/TOTAL.*\s+(\d+%)$/'
  artifacts:
    reports:
      coverage_report:
        coverage_format: cobertura
        path: coverage.xml
```

---

### Comandos de Execucao

```bash
# Executar todos os testes RF072 Backend
pytest tests/test_rf072_backend.py -v

# Com cobertura
pytest tests/test_rf072_backend.py --cov=services.paginacao --cov=models --cov-report=html

# Apenas UC01 (Simplex)
pytest tests/test_rf072_backend.py::test_tc01 -v

# Apenas UC02 (Duplex)
pytest tests/test_rf072_backend.py::test_tc02 -v

# Apenas Deteccao de Lacunas
pytest tests/test_rf072_backend.py::test_tc03 -v

# Apenas Correcoes
pytest tests/test_rf072_backend.py::test_tc04 -v

# Apenas Calculos
pytest tests/test_rf072_backend.py::test_tc05 -v
```

---

## Rastreabilidade Reversa

### De Teste para Requisito

| Teste | Cenario | Caso de Uso | Regra | Requisito |
|-------|---------|-------------|-------|-----------|
| TC01.01 | CN01-BE | UC01 | RN-072.1 | RF072 |
| TC01.02 | CN02-BE | UC01 | RN-072.1 | RF072 |
| TC01.03 | CN03-BE | UC01 | RN-072.1 | RF072 |
| TC01.04 | CN04-BE | UC01 | RN-072.1 | RF072 |
| TC01.05 | CN05-BE | UC01 | RN-072.1 | RF072 |
| TC02.01 | CN06-BE | UC02 | RN-072.2 | RF072 |
| TC02.02 | CN07-BE | UC02 | RN-072.2 | RF072 |
| TC02.03 | CN08-BE | UC02 | RN-072.2 | RF072 |
| TC02.04 | CN09-BE | UC02 | RN-072.3 | RF072 |
| TC02.05 | CN10-BE | UC02 | RN-072.2 | RF072 |
| TC03.01 | CN11-BE | UC03 | RN-072.4 | RF072 |
| TC03.02 | CN12-BE | UC03 | RN-072.4 | RF072 |
| TC03.03 | CN13-BE | UC03 | RN-072.4 | RF072 |
| TC03.04 | CN14-BE | UC03 | RN-072.4 | RF072 |
| TC03.05 | CN15-BE | UC03 | RN-072.4 | RF072 |
| TC04.01 | CN16-BE | UC04 | RN-072.4 | RF072 |
| TC04.02 | CN17-BE | UC04 | RN-072.4 | RF072 |
| TC04.03 | CN18-BE | UC04 | RN-072.4 | RF072 |
| TC04.04 | CN19-BE | UC04 | RN-072.4 | RF072 |
| TC04.05 | CN20-BE | UC04 | RN-072.4 | RF072 |
| TC05.01 | CN21-BE | Calculos | RN-072.2 | RF072 |
| TC05.02 | CN22-BE | Calculos | RN-072.2, RN-072.3 | RF072 |
| TC05.03 | CN23-BE | Calculos | RN-072.1, RN-072.2 | RF072 |

---

## Status de Implementacao

### Checklist de Progresso

- [ ] Fixtures criadas
- [ ] TC01 (Simplex) implementado
- [ ] TC02 (Duplex) implementado
- [ ] TC03 (Deteccao) implementado
- [ ] TC04 (Correcao) implementado
- [ ] TC05 (Calculos) implementado
- [ ] Cobertura >= 80%
- [ ] Documentacao completa
- [ ] CI/CD configurado

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
