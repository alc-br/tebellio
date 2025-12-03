# Cenarios de Teste - RF021 - Backend

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF021 - Indexacao com Metadados
**Camada:** Backend
**Responsavel:** Equipe Backend/QA

---

## Indice de Cenarios

| ID | Cenario | Prioridade | Complexidade |
|----|---------|------------|--------------|
| CN-BE-001 | Indexacao automatica apos OCR | Alta | Media |
| CN-BE-002 | Indexacao full-text no Elasticsearch | Alta | Media |
| CN-BE-003 | Extracao automatica de metadados | Alta | Alta |
| CN-BE-004 | Validacao de metadados extraidos | Alta | Media |
| CN-BE-005 | Reindexacao apos edicao de metadados | Alta | Media |
| CN-BE-006 | Configuracao de schema por tipo | Media | Alta |
| CN-BE-007 | Busca por metadados especificos | Alta | Media |
| CN-BE-008 | Busca full-text com relevancia | Alta | Media |
| CN-BE-009 | Indexacao parcial (sem OCR) | Media | Baixa |
| CN-BE-010 | Retry de indexacao em falha | Media | Media |
| CN-BE-011 | Indexacao com multiplos metadados | Alta | Media |
| CN-BE-012 | Performance de indexacao em lote | Media | Alta |

---

## CN-BE-001: Indexacao Automatica apos OCR

### Objetivo
Validar que o sistema indexa automaticamente o documento no Elasticsearch apos conclusao do OCR.

### Pre-condicoes
- Documento enviado para processamento
- OCR concluido com sucesso
- Elasticsearch disponivel

### Entrada
```json
{
  "documento_id": "uuid-doc-001",
  "ocr_status": "COMPLETED",
  "texto_extraido": "Aos quinze dias do mes de janeiro...",
  "metadados": {
    "tipo": "CERTIDAO_NASCIMENTO",
    "confianca": 0.92
  }
}
```

### Passos
1. Sistema recebe evento de OCR concluido
2. Sistema extrai texto do resultado OCR
3. Sistema extrai metadados automaticamente
4. Sistema normaliza conteudo (lowercase, stemming)
5. Sistema tokeniza texto
6. Sistema insere no indice Elasticsearch
7. Sistema atualiza status do documento

### Resultado Esperado
- Documento indexado com sucesso
- Status = "INDEXED"
- Documento disponivel para busca em < 5 segundos
- Log de indexacao registrado

### Criterios de Aceitacao
- [ ] Indexacao automatica sem intervencao manual
- [ ] Latencia < 5s entre OCR e indexacao
- [ ] Documento buscavel imediatamente
- [ ] Metadados extraidos corretamente

### Dados de Teste
- Documento: Certidao de Nascimento (3 paginas)
- Texto OCR: 2.500 palavras
- Metadados: nome, data, filiacao

---

## CN-BE-002: Indexacao Full-Text no Elasticsearch

### Objetivo
Validar que o conteudo completo do documento e indexado com analisador brasileiro.

### Pre-condicoes
- Elasticsearch configurado
- Analyzer "brazilian" instalado
- Documento com texto OCR

### Entrada
```json
{
  "documento_id": "uuid-doc-002",
  "content": "Joao da Silva nasceu em Sao Paulo no dia 15 de janeiro de 2025",
  "tipo": "CERTIDAO_NASCIMENTO"
}
```

### Passos
1. Sistema normaliza texto (remover acentos opcoes)
2. Sistema aplica analyzer brasileiro
3. Sistema tokeniza com stemming
4. Sistema indexa no campo "content"
5. Sistema testa busca full-text

### Resultado Esperado
```json
{
  "index": "documentos",
  "document_id": "uuid-doc-002",
  "content": "Joao da Silva nasceu em Sao Paulo...",
  "_analyzed": {
    "tokens": ["joao", "silva", "nasc", "paulo", "dia", "janeiro", "2025"]
  }
}
```

### Criterios de Aceitacao
- [ ] Stemming aplicado (nasceu -> nasc)
- [ ] Stop words removidas (de, da, em)
- [ ] Busca funciona com variações (nascer, nascido)
- [ ] Acentuacao normalizada

### Dados de Teste
- Textos com acentuacao
- Verbos conjugados
- Plural e singular

---

## CN-BE-003: Extracao Automatica de Metadados

### Objetivo
Validar extracao automatica de entidades nomeadas (NER) do texto OCR.

### Pre-condicoes
- Modelo NER treinado
- Texto OCR disponivel
- Tipo de documento identificado

### Entrada
```json
{
  "documento_id": "uuid-doc-003",
  "tipo": "CERTIDAO_NASCIMENTO",
  "texto": "Aos quinze dias do mes de janeiro de dois mil e vinte e cinco, nasceu JOAO DA SILVA SANTOS, filho de JOSE SANTOS e MARIA OLIVEIRA, em Sao Paulo - SP"
}
```

### Passos
1. Sistema identifica tipo de documento
2. Sistema aplica extrator especifico (Certidao Nascimento)
3. Sistema executa NER para pessoas
4. Sistema extrai datas com regex
5. Sistema extrai locais
6. Sistema calcula confianca de cada extracao

### Resultado Esperado
```json
{
  "metadados_extraidos": {
    "nome_registrado": {
      "valor": "Joao da Silva Santos",
      "confianca": 0.95,
      "fonte": "NER"
    },
    "data_nascimento": {
      "valor": "2025-01-15",
      "confianca": 0.98,
      "fonte": "REGEX"
    },
    "nome_pai": {
      "valor": "Jose Santos",
      "confianca": 0.88,
      "fonte": "NER"
    },
    "nome_mae": {
      "valor": "Maria Oliveira",
      "confianca": 0.92,
      "fonte": "NER"
    },
    "local_nascimento": {
      "valor": "Sao Paulo - SP",
      "confianca": 0.85,
      "fonte": "NER"
    }
  }
}
```

### Criterios de Aceitacao
- [ ] Todos os campos obrigatorios extraidos
- [ ] Confianca > 0.8 para campos principais
- [ ] Normalizacao de nomes (Title Case)
- [ ] Datas convertidas para ISO format

### Dados de Teste
- 10 certidoes de nascimento variadas
- Diferentes formatos de data
- Nomes compostos

---

## CN-BE-004: Validacao de Metadados Extraidos

### Objetivo
Validar que metadados extraidos passam por validacao de integridade.

### Pre-condicoes
- Metadados extraidos
- Schema de validacao configurado

### Entrada
```json
{
  "metadados": {
    "cpf": "123.456.789-00",
    "data_nascimento": "2025-01-15",
    "nome": "Joao da Silva"
  }
}
```

### Passos
1. Sistema valida formato do CPF
2. Sistema verifica digito verificador do CPF
3. Sistema valida formato de data
4. Sistema verifica data nao e futura
5. Sistema valida campos obrigatorios
6. Sistema retorna resultado da validacao

### Resultado Esperado
```json
{
  "valido": true,
  "erros": [],
  "avisos": []
}
```

### Criterios de Aceitacao
- [ ] CPF invalido rejeitado
- [ ] Data futura rejeitada
- [ ] Campos obrigatorios validados
- [ ] Mensagens de erro claras

### Dados de Teste
- CPF valido e invalido
- Datas validas e invalidas
- Campos vazios

---

## CN-BE-005: Reindexacao apos Edicao

### Objetivo
Validar que documento e reindexado automaticamente apos edicao de metadados.

### Pre-condicoes
- Documento ja indexado
- Usuario edita metadados

### Entrada
```json
{
  "documento_id": "uuid-doc-005",
  "metadados_atualizados": {
    "nome_pai": "Jose Santos Silva"
  }
}
```

### Passos
1. Sistema recebe evento de edicao
2. Sistema busca documento no Elasticsearch
3. Sistema atualiza campos modificados
4. Sistema recalcula relevancia
5. Sistema persiste alteracao
6. Sistema atualiza timestamp "indexed_at"

### Resultado Esperado
- Documento atualizado no indice
- Busca reflete nova informacao
- Timestamp atualizado
- Log de reindexacao registrado

### Criterios de Aceitacao
- [ ] Atualizacao < 2s
- [ ] Apenas campos alterados sao atualizados
- [ ] Historico de alteracao mantido
- [ ] Busca funciona com novo valor

---

## CN-BE-006: Configuracao de Schema por Tipo

### Objetivo
Validar configuracao e aplicacao de schemas dinamicos por tipo de documento.

### Pre-condicoes
- Sistema de schemas ativo
- Admin com permissao

### Entrada
```json
{
  "tipo": "CERTIDAO_NASCIMENTO",
  "campos": [
    {
      "nome": "nome_registrado",
      "tipo": "text",
      "obrigatorio": true,
      "extrator": "NER"
    },
    {
      "nome": "data_nascimento",
      "tipo": "date",
      "obrigatorio": true,
      "extrator": "REGEX"
    }
  ]
}
```

### Passos
1. Admin cria schema para tipo
2. Sistema valida schema
3. Sistema persiste configuracao
4. Sistema aplica schema em novo documento
5. Sistema valida campos conforme schema

### Resultado Esperado
- Schema salvo com sucesso
- Documentos do tipo usam schema
- Validacao aplicada conforme config
- Campos dinamicos renderizados

### Criterios de Aceitacao
- [ ] Schema validado antes de salvar
- [ ] Campos obrigatorios respeitados
- [ ] Extratores corretos aplicados
- [ ] Schema versionado

---

## CN-BE-007: Busca por Metadados Especificos

### Objetivo
Validar busca filtrada por campos de metadados.

### Pre-condicoes
- Documentos indexados
- Metadados estruturados

### Entrada
```json
{
  "query": {
    "tipo": "CERTIDAO_NASCIMENTO",
    "data_nascimento": {
      "gte": "2025-01-01",
      "lte": "2025-12-31"
    }
  }
}
```

### Passos
1. Sistema recebe query estruturada
2. Sistema monta query Elasticsearch
3. Sistema executa busca por filtros
4. Sistema retorna resultados ordenados
5. Sistema aplica paginacao

### Resultado Esperado
```json
{
  "total": 45,
  "hits": [
    {
      "documento_id": "uuid-001",
      "tipo": "CERTIDAO_NASCIMENTO",
      "data_nascimento": "2025-01-15"
    }
  ]
}
```

### Criterios de Aceitacao
- [ ] Busca por range de data funciona
- [ ] Filtro por tipo preciso
- [ ] Performance < 500ms para 10k docs
- [ ] Resultados corretos

---

## CN-BE-008: Busca Full-Text com Relevancia

### Objetivo
Validar busca full-text com ranking de relevancia.

### Pre-condicoes
- Documentos indexados
- Analyzer configurado

### Entrada
```json
{
  "query": "Joao Silva nascimento",
  "limit": 10
}
```

### Passos
1. Sistema recebe termo de busca
2. Sistema aplica fuzzy matching
3. Sistema calcula score de relevancia (TF-IDF)
4. Sistema ordena por relevancia
5. Sistema retorna top resultados

### Resultado Esperado
```json
{
  "total": 150,
  "hits": [
    {
      "documento_id": "uuid-001",
      "score": 8.5,
      "highlight": "...nasceu <em>JOAO DA SILVA</em> filho de..."
    }
  ]
}
```

### Criterios de Aceitacao
- [ ] Relevancia correta
- [ ] Fuzzy matching (Joao = João)
- [ ] Highlight dos termos
- [ ] Performance < 200ms

---

## CN-BE-009: Indexacao Parcial (sem OCR)

### Objetivo
Validar indexacao de documentos apenas com metadados, sem texto OCR.

### Pre-condicoes
- Documento sem OCR
- Metadados manuais disponiveis

### Entrada
```json
{
  "documento_id": "uuid-doc-009",
  "metadados": {
    "tipo": "ESCRITURA",
    "numero": "12345",
    "livro": "N-001"
  },
  "ocr_status": "NOT_AVAILABLE"
}
```

### Passos
1. Sistema detecta ausencia de OCR
2. Sistema indexa apenas metadados
3. Sistema marca campo "content" como vazio
4. Sistema registra status parcial

### Resultado Esperado
- Documento indexado sem full-text
- Busca por metadados funciona
- Busca por texto nao retorna resultado
- Flag "partial_index": true

### Criterios de Aceitacao
- [ ] Indexacao sem erro
- [ ] Metadados buscaveis
- [ ] Status correto
- [ ] Log de indexacao parcial

---

## CN-BE-010: Retry de Indexacao em Falha

### Objetivo
Validar retry automatico quando Elasticsearch esta indisponivel.

### Pre-condicoes
- Documento pronto para indexar
- Elasticsearch temporariamente offline

### Entrada
```json
{
  "documento_id": "uuid-doc-010",
  "tentativa": 1
}
```

### Passos
1. Sistema tenta indexar
2. Elasticsearch retorna erro 503
3. Sistema enfileira para retry
4. Sistema aguarda backoff exponencial (30s, 1min, 2min)
5. Sistema tenta novamente
6. Sistema registra sucesso/falha

### Resultado Esperado
- Documento enfileirado para retry
- Retry com backoff exponencial
- Maximo 5 tentativas
- Alerta apos 5 falhas

### Criterios de Aceitacao
- [ ] Retry automatico
- [ ] Backoff configuravel
- [ ] Maximo tentativas respeitado
- [ ] Alerta em falha final

---

## CN-BE-011: Indexacao com Multiplos Metadados

### Objetivo
Validar indexacao de documento com schema complexo e muitos campos.

### Pre-condicoes
- Schema com 20+ campos
- Documento com dados completos

### Entrada
```json
{
  "documento_id": "uuid-doc-011",
  "metadados": {
    "campo_01": "valor1",
    "campo_02": "valor2",
    // ... 20 campos
    "campo_20": "valor20"
  }
}
```

### Passos
1. Sistema valida todos os campos
2. Sistema indexa cada campo no tipo correto
3. Sistema verifica integridade
4. Sistema persiste no Elasticsearch

### Resultado Esperado
- Todos os campos indexados
- Tipos corretos (text, keyword, date, number)
- Busca funciona para cada campo
- Performance aceitavel

### Criterios de Aceitacao
- [ ] Todos os campos indexados
- [ ] Tipos corretos
- [ ] Performance < 10s
- [ ] Sem perda de dados

---

## CN-BE-012: Performance de Indexacao em Lote

### Objetivo
Validar performance de indexacao de multiplos documentos simultaneamente.

### Pre-condicoes
- 1.000 documentos prontos para indexar
- Elasticsearch com recursos adequados

### Entrada
```json
{
  "lote_id": "lote-001",
  "documentos": [
    {"documento_id": "uuid-001", "content": "..."},
    {"documento_id": "uuid-002", "content": "..."}
    // ... 1000 documentos
  ]
}
```

### Passos
1. Sistema recebe lote de documentos
2. Sistema processa em paralelo (10 workers)
3. Sistema usa bulk API do Elasticsearch
4. Sistema monitora progresso
5. Sistema registra metricas

### Resultado Esperado
- 1.000 documentos indexados em < 5 minutos
- Taxa: > 200 docs/minuto
- Taxa de erro < 1%
- Uso de CPU < 80%

### Criterios de Aceitacao
- [ ] Throughput > 200 docs/min
- [ ] Erro < 1%
- [ ] Bulk API otimizado
- [ ] Metricas registradas

---

## Metricas de Qualidade

| Metrica | Meta | Observacao |
|---------|------|------------|
| Cobertura de Codigo | > 80% | Backend indexacao |
| Tempo Medio Indexacao | < 3s | Por documento |
| Taxa de Sucesso | > 99% | Indexacao automatica |
| Latencia de Busca | < 200ms | Full-text search |
| Precisao Extracao | > 85% | Metadados NER |

---

## Rastreabilidade

| Cenario | Use Case | Regra Negocio | Prioridade |
|---------|----------|---------------|------------|
| CN-BE-001 | UC01 | RN-021.1 | P0 |
| CN-BE-002 | UC01 | RN-021.1 | P0 |
| CN-BE-003 | UC02 | RN-021.2 | P0 |
| CN-BE-004 | UC02 | RN-021.2 | P1 |
| CN-BE-005 | UC05 | RN-021.5 | P1 |
| CN-BE-006 | UC04 | RN-021.4 | P1 |
| CN-BE-007 | UC01 | RN-021.1 | P0 |
| CN-BE-008 | UC01 | RN-021.1 | P0 |
| CN-BE-009 | UC01 | RN-021.1 | P2 |
| CN-BE-010 | UC01 | RN-021.1 | P1 |
| CN-BE-011 | UC01 | RN-021.1 | P1 |
| CN-BE-012 | UC01 | RN-021.1 | P2 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente QA | Versao inicial dos cenarios |
