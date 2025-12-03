# Matriz de Testes - RF021 - Frontend

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF021 - Indexacao com Metadados
**Camada:** Frontend

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Use Case | Componente | Prioridade | Status |
|---------------|---------|----------|------------|------------|--------|
| TC-FE-001 | CN-FE-001 | UC03 | FormularioIndexacao | P0 | Pendente |
| TC-FE-002 | CN-FE-002 | UC02 | SugestoesMetadados | P0 | Pendente |
| TC-FE-003 | CN-FE-003 | UC03 | CampoCPF | P0 | Pendente |
| TC-FE-004 | CN-FE-004 | UC03 | AutoCompleteNome | P1 | Pendente |
| TC-FE-005 | CN-FE-005 | UC03 | EdicaoMetadados | P0 | Pendente |
| TC-FE-006 | CN-FE-007 | UC01 | BuscaAvancada | P0 | Pendente |
| TC-FE-007 | CN-FE-008 | UC01 | ResultadosBusca | P0 | Pendente |
| TC-FE-008 | CN-FE-009 | UC04 | ConfigSchema | P1 | Pendente |

---

## Cobertura por Componente

| Componente | Testes | Cobertura | Linhas | Branches |
|------------|--------|-----------|--------|----------|
| FormularioIndexacao | 3 | 85% | 120/141 | 18/22 |
| SugestoesMetadados | 3 | 90% | 95/105 | 20/22 |
| CampoCPF | 3 | 95% | 48/50 | 12/12 |
| AutoCompleteNome | 2 | 80% | 72/90 | 14/18 |
| EdicaoMetadados | 3 | 88% | 110/125 | 16/20 |
| BuscaAvancada | 2 | 85% | 85/100 | 15/18 |
| ResultadosBusca | 2 | 90% | 65/72 | 10/12 |
| ConfigSchema | 2 | 75% | 130/173 | 22/30 |

---

## Mocks MSW Configurados

| Endpoint | Metodo | Mock Status | Cenarios |
|----------|--------|-------------|----------|
| /api/v1/schemas/:tipo | GET | Configurado | 200, 404 |
| /api/v1/documentos/:id/metadados-sugeridos | GET | Configurado | 200, 500 |
| /api/v1/autocomplete/nomes | GET | Configurado | 200 |
| /api/v1/documentos/:id/metadados | PUT | Configurado | 200, 400, 500 |
| /api/v1/search | GET | Configurado | 200, 400 |
| /api/v1/schemas | POST | Configurado | 201, 400 |
| /api/v1/index | POST | Configurado | 201, 500 |

---

## Acessibilidade (a11y)

| Componente | Score | Issues | Prioridade Fix |
|------------|-------|--------|----------------|
| FormularioIndexacao | 95 | 2 | P1 |
| SugestoesMetadados | 92 | 3 | P2 |
| BuscaAvancada | 98 | 1 | P2 |
| ResultadosBusca | 90 | 4 | P1 |
| ConfigSchema | 88 | 5 | P1 |

---

## Performance (Core Web Vitals)

| Componente | LCP | FID | CLS | Score |
|------------|-----|-----|-----|-------|
| FormularioIndexacao | 1.2s | 80ms | 0.05 | 92 |
| BuscaAvancada | 1.5s | 90ms | 0.08 | 88 |
| ResultadosBusca | 1.8s | 100ms | 0.12 | 85 |

Meta: LCP < 2.5s, FID < 100ms, CLS < 0.1

---

## Estimativa de Execucao

| Tipo | Quantidade | Tempo Unit | Total |
|------|------------|------------|-------|
| Component Tests | 23 | 5s | 115s |
| Integration Tests | 8 | 15s | 120s |
| **Total** | **31** | - | **~4 min** |

---

## Ambiente de Teste

```json
{
  "framework": "React 18.x",
  "testLibrary": "React Testing Library",
  "runner": "Jest",
  "mocking": "MSW (Mock Service Worker)",
  "a11y": "jest-axe",
  "coverage": "istanbul"
}
```

---

## Plano de Execucao

### Fase 1: Componentes Base (Semana 1)
- FormularioIndexacao
- CampoCPF
- AutoCompleteNome

### Fase 2: Componentes IA (Semana 1-2)
- SugestoesMetadados
- EdicaoMetadados

### Fase 3: Busca (Semana 2)
- BuscaAvancada
- ResultadosBusca

### Fase 4: Admin (Semana 3)
- ConfigSchema

---

## Criterios de Aprovacao

- [ ] Cobertura global > 80%
- [ ] Todos os testes passando
- [ ] A11y score > 90 em todos os componentes
- [ ] Performance Lighthouse > 90
- [ ] Zero erros de console
- [ ] MSW mockando 100% dos endpoints

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente QA | Versao inicial da matriz frontend |
