# Cenarios de Teste - RF072 - Backend

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF072 - Validacao de Paginacao
**Camada:** Backend
**Status:** Planejamento

---

## Informacoes Gerais

### Escopo
Validacao da logica de negocio para validacao de paginacao em livros Simplex e Duplex.

### Tecnologias
- Python (FastAPI/Django)
- PostgreSQL
- Pytest

---

## UC01 - Validar Insercao Simplex

### CN01-BE - Insercao Simples em Livro Simplex

**Objetivo:** Validar insercao de pagina em livro Simplex vazio

**Pre-condicoes:**
- Livro configurado como SIMPLEX
- Nenhuma pagina inserida

**Dados de Entrada:**
```json
{
  "livro_id": "LIV-001",
  "imagem": "base64_encoded_image",
  "tipo_pagina": "FRENTE"
}
```

**Passos:**
1. Chamar API POST /api/v1/livros/LIV-001/paginas
2. Sistema identifica modo SIMPLEX
3. Sistema calcula proxima_pagina = 1
4. Sistema insere pagina

**Resultado Esperado:**
```json
{
  "success": true,
  "pagina": {
    "numero": 1,
    "folha": 1,
    "tipo": "FRENTE",
    "status": "ATIVA"
  }
}
```

**Pos-condicoes:**
- Pagina 1 criada
- ultima_pagina = 1

---

### CN02-BE - Insercao Sequencial em Livro Simplex

**Objetivo:** Validar insercao de multiplas paginas sequenciais

**Pre-condicoes:**
- Livro SIMPLEX com pagina 1 existente

**Dados de Entrada:**
```json
{
  "livro_id": "LIV-001",
  "imagem": "base64_encoded_image_2",
  "tipo_pagina": "FRENTE"
}
```

**Passos:**
1. Chamar API POST /api/v1/livros/LIV-001/paginas
2. Sistema calcula proxima_pagina = 2
3. Sistema insere pagina

**Resultado Esperado:**
```json
{
  "success": true,
  "pagina": {
    "numero": 2,
    "folha": 2,
    "tipo": "FRENTE"
  }
}
```

**Pos-condicoes:**
- Paginas 1 e 2 existem
- ultima_pagina = 2

---

### CN03-BE - Rejeitar Verso em Livro Simplex

**Objetivo:** Sistema deve rejeitar tentativa de inserir verso em livro Simplex

**Pre-condicoes:**
- Livro configurado como SIMPLEX

**Dados de Entrada:**
```json
{
  "livro_id": "LIV-001",
  "imagem": "base64_encoded_image",
  "tipo_pagina": "VERSO"
}
```

**Passos:**
1. Chamar API POST /api/v1/livros/LIV-001/paginas
2. Sistema valida tipo_pagina
3. Sistema detecta incompatibilidade

**Resultado Esperado:**
```json
{
  "success": false,
  "error": {
    "code": "INVALID_PAGE_TYPE",
    "message": "Livro simplex nao aceita verso",
    "details": {
      "livro_modo": "SIMPLEX",
      "tipo_recebido": "VERSO"
    }
  }
}
```

**HTTP Status:** 400 Bad Request

**Pos-condicoes:**
- Nenhuma pagina criada

---

### CN04-BE - Insercao em Posicao Especifica Simplex

**Objetivo:** Validar insercao de pagina em numero especifico

**Pre-condicoes:**
- Livro SIMPLEX com paginas 1, 2, 4
- Pagina 3 faltante

**Dados de Entrada:**
```json
{
  "livro_id": "LIV-001",
  "imagem": "base64_encoded_image",
  "numero_pagina": 3,
  "tipo_pagina": "FRENTE"
}
```

**Passos:**
1. Chamar API POST /api/v1/livros/LIV-001/paginas
2. Sistema verifica disponibilidade do numero 3
3. Sistema insere na posicao especificada

**Resultado Esperado:**
```json
{
  "success": true,
  "pagina": {
    "numero": 3,
    "folha": 3,
    "tipo": "FRENTE"
  }
}
```

**Pos-condicoes:**
- Sequencia completa: 1, 2, 3, 4

---

### CN05-BE - Rejeitar Pagina Duplicada Simplex

**Objetivo:** Sistema deve rejeitar numero de pagina ja existente

**Pre-condicoes:**
- Livro SIMPLEX com pagina 5 ja inserida

**Dados de Entrada:**
```json
{
  "livro_id": "LIV-001",
  "imagem": "base64_encoded_image",
  "numero_pagina": 5,
  "tipo_pagina": "FRENTE"
}
```

**Passos:**
1. Chamar API POST /api/v1/livros/LIV-001/paginas
2. Sistema verifica duplicidade
3. Sistema rejeita

**Resultado Esperado:**
```json
{
  "success": false,
  "error": {
    "code": "DUPLICATE_PAGE",
    "message": "Pagina 5 ja existe",
    "details": {
      "numero_existente": 5,
      "opcoes": ["escolher_outro_numero", "sobrescrever"]
    }
  }
}
```

**HTTP Status:** 409 Conflict

---

## UC02 - Validar Insercao Duplex

### CN06-BE - Insercao Frente em Livro Duplex

**Objetivo:** Validar insercao de frente (pagina impar)

**Pre-condicoes:**
- Livro configurado como DUPLEX
- Nenhuma pagina inserida

**Dados de Entrada:**
```json
{
  "livro_id": "LIV-002",
  "imagem": "base64_encoded_image",
  "tipo_pagina": "FRENTE"
}
```

**Passos:**
1. Chamar API POST /api/v1/livros/LIV-002/paginas
2. Sistema calcula: pagina = 1, folha = 1
3. Sistema marca folha como PARCIAL

**Resultado Esperado:**
```json
{
  "success": true,
  "pagina": {
    "numero": 1,
    "folha": 1,
    "tipo": "FRENTE"
  },
  "folha_estado": "PARCIAL",
  "proximo_esperado": "VERSO"
}
```

**Pos-condicoes:**
- Folha 1 no estado PARCIAL (aguardando verso)

---

### CN07-BE - Insercao Verso em Livro Duplex

**Objetivo:** Validar insercao de verso apos frente

**Pre-condicoes:**
- Livro DUPLEX
- Folha 1 com frente (pagina 1) ja inserida

**Dados de Entrada:**
```json
{
  "livro_id": "LIV-002",
  "imagem": "base64_encoded_image",
  "tipo_pagina": "VERSO",
  "folha": 1
}
```

**Passos:**
1. Chamar API POST /api/v1/livros/LIV-002/paginas
2. Sistema calcula: pagina = 2
3. Sistema completa folha 1

**Resultado Esperado:**
```json
{
  "success": true,
  "pagina": {
    "numero": 2,
    "folha": 1,
    "tipo": "VERSO"
  },
  "folha_estado": "COMPLETA",
  "proximo_esperado": "FRENTE"
}
```

**Pos-condicoes:**
- Folha 1 completa (paginas 1 e 2)

---

### CN08-BE - Rejeitar Verso sem Frente

**Objetivo:** Sistema deve bloquear insercao de verso antes da frente

**Pre-condicoes:**
- Livro DUPLEX
- Folha 1 vazia (sem frente)

**Dados de Entrada:**
```json
{
  "livro_id": "LIV-002",
  "imagem": "base64_encoded_image",
  "tipo_pagina": "VERSO",
  "folha": 1
}
```

**Passos:**
1. Chamar API POST /api/v1/livros/LIV-002/paginas
2. Sistema verifica se frente existe
3. Sistema rejeita

**Resultado Esperado:**
```json
{
  "success": false,
  "error": {
    "code": "MISSING_FRONT_PAGE",
    "message": "Insira a frente primeiro",
    "details": {
      "folha": 1,
      "frente_existe": false
    }
  }
}
```

**HTTP Status:** 400 Bad Request

---

### CN09-BE - Marcar Verso em Branco

**Objetivo:** Validar marcacao de verso como em branco

**Pre-condicoes:**
- Livro DUPLEX
- Folha 1 com frente inserida

**Dados de Entrada:**
```json
{
  "livro_id": "LIV-002",
  "tipo_pagina": "VERSO",
  "folha": 1,
  "verso_em_branco": true
}
```

**Passos:**
1. Chamar API POST /api/v1/livros/LIV-002/paginas
2. Sistema cria registro de verso sem imagem
3. Sistema marca como EM_BRANCO

**Resultado Esperado:**
```json
{
  "success": true,
  "pagina": {
    "numero": 2,
    "folha": 1,
    "tipo": "VERSO",
    "status": "EM_BRANCO",
    "imagem": null
  },
  "folha_estado": "COMPLETA"
}
```

**Pos-condicoes:**
- Verso marcado como EM_BRANCO
- Folha 1 completa
- Proxima insercao: frente da folha 2

---

### CN10-BE - Validar Sequencia Frente-Verso Multiplas Folhas

**Objetivo:** Validar calculo correto de paginacao para multiplas folhas

**Pre-condicoes:**
- Livro DUPLEX vazio

**Dados de Entrada:**
Insercao sequencial de 6 paginas (3 folhas completas)

**Passos:**
1. Inserir frente folha 1 -> pagina 1
2. Inserir verso folha 1 -> pagina 2
3. Inserir frente folha 2 -> pagina 3
4. Inserir verso folha 2 -> pagina 4
5. Inserir frente folha 3 -> pagina 5
6. Inserir verso folha 3 -> pagina 6

**Resultado Esperado:**
```json
{
  "livro_id": "LIV-002",
  "total_folhas": 3,
  "total_paginas": 6,
  "folhas": [
    {"folha": 1, "paginas": [1, 2], "estado": "COMPLETA"},
    {"folha": 2, "paginas": [3, 4], "estado": "COMPLETA"},
    {"folha": 3, "paginas": [5, 6], "estado": "COMPLETA"}
  ]
}
```

**Validacoes:**
- pagina_frente = (folha - 1) * 2 + 1
- pagina_verso = folha * 2
- Todas paginas impares = FRENTE
- Todas paginas pares = VERSO

---

## UC03 - Detectar Lacunas de Paginacao

### CN11-BE - Detectar Pagina Faltante Simplex

**Objetivo:** Sistema identifica numero faltante em sequencia

**Pre-condicoes:**
- Livro SIMPLEX com paginas: 1, 2, 4, 5
- Pagina 3 faltante

**Passos:**
1. Chamar API GET /api/v1/livros/LIV-001/validar-integridade
2. Sistema analisa sequencia
3. Sistema identifica lacuna

**Resultado Esperado:**
```json
{
  "livro_id": "LIV-001",
  "status": "INCONSISTENTE",
  "lacunas": [
    {
      "tipo": "PAGINA_FALTANTE",
      "numero": 3,
      "severidade": "ALTA"
    }
  ]
}
```

---

### CN12-BE - Detectar Verso Faltante Duplex

**Objetivo:** Sistema identifica folha sem verso

**Pre-condicoes:**
- Livro DUPLEX
- Folha 1: frente OK, verso faltante
- Folha 2: completa

**Passos:**
1. Chamar API GET /api/v1/livros/LIV-002/validar-integridade
2. Sistema analisa folhas
3. Sistema detecta verso pendente

**Resultado Esperado:**
```json
{
  "livro_id": "LIV-002",
  "status": "INCONSISTENTE",
  "lacunas": [
    {
      "tipo": "VERSO_FALTANTE",
      "folha": 1,
      "pagina_esperada": 2,
      "severidade": "MEDIA"
    }
  ]
}
```

---

### CN13-BE - Detectar Duplicidade

**Objetivo:** Sistema identifica numero de pagina duplicado

**Pre-condicoes:**
- Livro com duas entradas para pagina 10

**Passos:**
1. Chamar API GET /api/v1/livros/LIV-001/validar-integridade
2. Sistema detecta duplicidade

**Resultado Esperado:**
```json
{
  "livro_id": "LIV-001",
  "status": "INCONSISTENTE",
  "lacunas": [
    {
      "tipo": "DUPLICIDADE",
      "numero": 10,
      "severidade": "CRITICA",
      "registros": [
        {"id": "PAG-001", "data_criacao": "2025-11-01"},
        {"id": "PAG-002", "data_criacao": "2025-11-15"}
      ]
    }
  ]
}
```

---

### CN14-BE - Gerar Relatorio de Integridade

**Objetivo:** Sistema gera relatorio completo de inconsistencias

**Pre-condicoes:**
- Livro com multiplas inconsistencias

**Passos:**
1. Chamar API GET /api/v1/livros/LIV-001/relatorio-integridade
2. Sistema analisa todo o livro
3. Sistema gera relatorio detalhado

**Resultado Esperado:**
```json
{
  "livro_id": "LIV-001",
  "data_analise": "2025-12-01T10:00:00Z",
  "status_geral": "INCONSISTENTE",
  "resumo": {
    "total_paginas": 45,
    "paginas_faltantes": 2,
    "duplicidades": 1,
    "ordem_incorreta": 0
  },
  "detalhes": [
    {"tipo": "PAGINA_FALTANTE", "numero": 15},
    {"tipo": "PAGINA_FALTANTE", "numero": 22},
    {"tipo": "DUPLICIDADE", "numero": 30}
  ],
  "recomendacoes": [
    "Digitalizar pagina 15",
    "Digitalizar pagina 22",
    "Resolver duplicidade na pagina 30"
  ]
}
```

---

### CN15-BE - Livro sem Lacunas

**Objetivo:** Validar que livro integro retorna status OK

**Pre-condicoes:**
- Livro DUPLEX com 10 folhas completas (paginas 1-20)

**Passos:**
1. Chamar API GET /api/v1/livros/LIV-002/validar-integridade
2. Sistema analisa sequencia
3. Sistema confirma integridade

**Resultado Esperado:**
```json
{
  "livro_id": "LIV-002",
  "status": "INTEGRO",
  "lacunas": [],
  "total_paginas": 20,
  "total_folhas": 10
}
```

---

## UC04 - Corrigir Sequencia de Paginas

### CN16-BE - Inserir Pagina Faltante

**Objetivo:** Validar insercao de pagina para corrigir lacuna

**Pre-condicoes:**
- Livro com paginas 1, 2, 4, 5
- Pagina 3 faltante

**Dados de Entrada:**
```json
{
  "livro_id": "LIV-001",
  "numero_pagina": 3,
  "imagem": "base64_encoded_image",
  "tipo_correcao": "INSERIR_PAGINA"
}
```

**Passos:**
1. Chamar API POST /api/v1/livros/LIV-001/corrigir-paginacao
2. Sistema insere pagina 3
3. Sistema registra auditoria

**Resultado Esperado:**
```json
{
  "success": true,
  "correcao": {
    "tipo": "INSERIR_PAGINA",
    "numero": 3,
    "status": "CONCLUIDA"
  },
  "auditoria_id": "AUD-001"
}
```

**Pos-condicoes:**
- Sequencia completa: 1, 2, 3, 4, 5
- Log de auditoria criado

---

### CN17-BE - Marcar Pagina como Branco

**Objetivo:** Validar marcacao de pagina faltante como em branco

**Pre-condicoes:**
- Livro DUPLEX
- Folha 5 sem verso

**Dados de Entrada:**
```json
{
  "livro_id": "LIV-002",
  "folha": 5,
  "tipo_pagina": "VERSO",
  "tipo_correcao": "MARCAR_BRANCO",
  "justificativa": "Verso original em branco"
}
```

**Passos:**
1. Chamar API POST /api/v1/livros/LIV-002/corrigir-paginacao
2. Sistema cria registro sem imagem
3. Sistema marca como EM_BRANCO

**Resultado Esperado:**
```json
{
  "success": true,
  "correcao": {
    "tipo": "MARCAR_BRANCO",
    "pagina": 10,
    "folha": 5,
    "justificativa": "Verso original em branco"
  }
}
```

**Pos-condicoes:**
- Pagina 10 marcada como EM_BRANCO
- Folha 5 completa

---

### CN18-BE - Renumerar Paginas

**Objetivo:** Validar renumeracao de paginas subsequentes

**Pre-condicoes:**
- Livro com paginas 1-20
- Decisao de remover pagina 10

**Dados de Entrada:**
```json
{
  "livro_id": "LIV-001",
  "tipo_correcao": "RENUMERAR",
  "a_partir_de": 11,
  "ajuste": -1
}
```

**Passos:**
1. Chamar API POST /api/v1/livros/LIV-001/corrigir-paginacao
2. Sistema atualiza numeros (11->10, 12->11, etc)
3. Sistema registra auditoria

**Resultado Esperado:**
```json
{
  "success": true,
  "correcao": {
    "tipo": "RENUMERAR",
    "paginas_afetadas": 10,
    "range": "11-20 -> 10-19"
  }
}
```

**Pos-condicoes:**
- Paginas renumeradas
- Total de paginas = 19

---

### CN19-BE - Rejeitar Correcao Invalida

**Objetivo:** Sistema bloqueia correcao que criaria nova inconsistencia

**Pre-condicoes:**
- Livro DUPLEX
- Tentativa de renumerar quebrando par frente-verso

**Dados de Entrada:**
```json
{
  "livro_id": "LIV-002",
  "tipo_correcao": "RENUMERAR",
  "pagina": 3,
  "novo_numero": 4
}
```

**Passos:**
1. Chamar API POST /api/v1/livros/LIV-002/corrigir-paginacao
2. Sistema valida impacto
3. Sistema detecta conflito (4 ja existe)

**Resultado Esperado:**
```json
{
  "success": false,
  "error": {
    "code": "INVALID_CORRECTION",
    "message": "Correcao criaria nova inconsistencia",
    "details": {
      "conflito": "Pagina 4 ja existe",
      "sugestao": "Use renumeracao em lote"
    }
  }
}
```

**HTTP Status:** 400 Bad Request

---

### CN20-BE - Auditoria de Correcao

**Objetivo:** Validar registro completo de auditoria

**Pre-condicoes:**
- Qualquer correcao realizada

**Passos:**
1. Realizar correcao
2. Consultar API GET /api/v1/livros/LIV-001/auditoria

**Resultado Esperado:**
```json
{
  "livro_id": "LIV-001",
  "auditorias": [
    {
      "id": "AUD-001",
      "data": "2025-12-01T10:30:00Z",
      "usuario": "admin@cartorio.com",
      "tipo_correcao": "INSERIR_PAGINA",
      "pagina_afetada": 3,
      "justificativa": "Digitalizacao atrasada",
      "estado_anterior": {
        "paginas": [1, 2, 4, 5]
      },
      "estado_posterior": {
        "paginas": [1, 2, 3, 4, 5]
      }
    }
  ]
}
```

---

## Cenarios de Validacao de Calculos

### CN21-BE - Formula Paginacao Duplex

**Objetivo:** Validar formulas matematicas de paginacao

**Teste Unitario:**
```python
def test_calculo_paginacao_duplex():
    # Teste 1: Folha 1
    assert calcular_pagina_frente(folha=1) == 1
    assert calcular_pagina_verso(folha=1) == 2

    # Teste 2: Folha 5
    assert calcular_pagina_frente(folha=5) == 9
    assert calcular_pagina_verso(folha=5) == 10

    # Teste 3: Reverso - descobrir folha da pagina
    assert calcular_folha_da_pagina(pagina=1) == 1
    assert calcular_folha_da_pagina(pagina=2) == 1
    assert calcular_folha_da_pagina(pagina=9) == 5
    assert calcular_folha_da_pagina(pagina=10) == 5
```

**Validacoes:**
- pagina_frente = (folha - 1) * 2 + 1
- pagina_verso = folha * 2
- folha = ceil(pagina / 2)

---

### CN22-BE - Validar Estado de Folha

**Objetivo:** Validar logica de estados de folha

**Teste Unitario:**
```python
def test_estado_folha():
    # Folha vazia
    folha = Folha(numero=1)
    assert folha.estado == 'VAZIA'

    # Adicionar frente
    folha.adicionar_frente(pagina=1)
    assert folha.estado == 'PARCIAL'

    # Adicionar verso
    folha.adicionar_verso(pagina=2)
    assert folha.estado == 'COMPLETA'

    # Verso em branco
    folha2 = Folha(numero=2)
    folha2.adicionar_frente(pagina=3)
    folha2.marcar_verso_branco()
    assert folha2.estado == 'COMPLETA'
    assert folha2.verso_em_branco == True
```

---

### CN23-BE - Validar Proxima Pagina Disponivel

**Objetivo:** Validar calculo de proxima pagina disponivel

**Teste:**
```python
def test_proxima_pagina_disponivel():
    livro = Livro(modo='SIMPLEX')
    livro.adicionar_paginas([1, 2, 3, 5, 6])

    # Deve retornar 4 (primeira lacuna)
    assert livro.proxima_pagina_disponivel() == 4

    # Apos preencher lacuna
    livro.adicionar_pagina(4)
    # Deve retornar 7 (proxima sequencial)
    assert livro.proxima_pagina_disponivel() == 7
```

---

## Matriz de Cobertura

| Caso de Uso | Cenarios Backend | Regras Validadas |
|-------------|------------------|------------------|
| UC01 | CN01-CN05 | RN-072.1 |
| UC02 | CN06-CN10 | RN-072.2, RN-072.3 |
| UC03 | CN11-CN15 | RN-072.4 |
| UC04 | CN16-CN20 | RN-072.4 |
| Calculos | CN21-CN23 | Todas |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
