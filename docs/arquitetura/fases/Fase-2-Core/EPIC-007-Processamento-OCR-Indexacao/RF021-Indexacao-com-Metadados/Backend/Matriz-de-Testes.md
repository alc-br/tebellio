# Matriz de Testes - RF021 - Backend

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF021 - Indexacao com Metadados
**Camada:** Backend

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Use Case | Regra Negocio | Prioridade | Status |
|---------------|---------|----------|---------------|------------|--------|
| TC-BE-001 | CN-BE-001 | UC01 | RN-021.1 | P0 | Pendente |
| TC-BE-002 | CN-BE-003 | UC02 | RN-021.2 | P0 | Pendente |
| TC-BE-003 | CN-BE-004 | UC02 | RN-021.2 | P0 | Pendente |
| TC-BE-004 | CN-BE-002 | UC01 | RN-021.1 | P0 | Pendente |
| TC-BE-005 | CN-BE-005 | UC05 | RN-021.5 | P1 | Pendente |
| TC-BE-006 | CN-BE-008 | UC01 | RN-021.1 | P0 | Pendente |
| TC-BE-007 | CN-BE-007 | UC01 | RN-021.1 | P0 | Pendente |
| TC-BE-008 | CN-BE-010 | UC01 | RN-021.1 | P1 | Pendente |
| TC-BE-009 | CN-BE-006 | UC04 | RN-021.4 | P1 | Pendente |
| TC-BE-010 | CN-BE-006 | UC04 | RN-021.4 | P1 | Pendente |
| TC-BE-011 | CN-BE-012 | UC01 | RN-021.1 | P2 | Pendente |
| TC-BE-012 | CN-BE-002 | UC01 | RN-021.1 | P0 | Pendente |

---

## Cobertura por Funcionalidade

| Funcionalidade | Casos | Cobertura | Status |
|----------------|-------|-----------|--------|
| Indexacao Automatica | 4 | 85% | Em Desenvolvimento |
| Extracao de Metadados | 3 | 90% | Em Desenvolvimento |
| Validacao de Dados | 2 | 80% | Em Desenvolvimento |
| Busca Full-Text | 2 | 85% | Em Desenvolvimento |
| Configuracao Schema | 2 | 75% | Em Desenvolvimento |
| Performance | 1 | 70% | Planejado |

---

## Cobertura por Prioridade

| Prioridade | Casos | % Total |
|------------|-------|---------|
| P0 (Critica) | 7 | 58% |
| P1 (Alta) | 4 | 33% |
| P2 (Media) | 1 | 9% |

---

## Estimativa de Execucao

| Tipo | Quantidade | Tempo Unitario | Tempo Total |
|------|------------|----------------|-------------|
| Unitario | 7 | 30s | 3.5 min |
| Integracao | 4 | 2min | 8 min |
| Performance | 1 | 5min | 5 min |
| **Total** | **12** | - | **16.5 min** |

---

## Dependencias de Ambiente

| Dependencia | Versao | Proposito |
|-------------|--------|-----------|
| Elasticsearch | 8.x | Indexacao e busca |
| PostgreSQL | 15.x | Armazenamento metadados |
| Redis | 7.x | Cache e fila retry |
| Modelo NER | v2.0 | Extracao entidades |

---

## Criterios de Qualidade

| Metrica | Meta | Atual | Status |
|---------|------|-------|--------|
| Cobertura de Codigo | ≥ 80% | - | Pendente |
| Testes Passando | 100% | - | Pendente |
| Tempo Execucao | < 20min | 16.5min | OK |
| Flakiness | < 1% | - | Pendente |

---

## Plano de Execucao

### Fase 1: Testes Unitarios (Semana 1)
- TC-BE-002: Extracao NER
- TC-BE-003: Validacao CPF
- TC-BE-008: Retry logic
- TC-BE-009: Schema config
- TC-BE-010: Schema validation
- TC-BE-012: Normalizacao texto

### Fase 2: Testes de Integracao (Semana 2)
- TC-BE-001: Endpoint indexacao
- TC-BE-004: Elasticsearch indexacao
- TC-BE-005: Reindexacao
- TC-BE-006: Busca full-text
- TC-BE-007: Busca metadados

### Fase 3: Testes de Performance (Semana 3)
- TC-BE-011: Bulk indexing

---

## Riscos e Mitigacoes

| Risco | Impacto | Probabilidade | Mitigacao |
|-------|---------|---------------|-----------|
| Elasticsearch instavel em CI | Alto | Media | Usar Testcontainers |
| Modelo NER grande | Medio | Alta | Mock em testes unitarios |
| Testes lentos | Medio | Media | Paralelizar execucao |
| Dados de teste inadequados | Alto | Baixa | Gerar massa de teste realista |

---

## Historico de Execucao

| Data | Executados | Passou | Falhou | Taxa Sucesso |
|------|------------|--------|--------|--------------|
| - | - | - | - | - |

---

## Notas

- Todos os testes devem ser executados em ambiente isolado
- Usar Testcontainers para Elasticsearch e PostgreSQL
- Mock de servicos externos (NER, OCR)
- Dados de teste devem ser anonimizados

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente QA | Versao inicial da matriz |
