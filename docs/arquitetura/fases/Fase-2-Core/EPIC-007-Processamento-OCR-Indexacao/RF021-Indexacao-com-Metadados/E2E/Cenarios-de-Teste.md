# Cenarios de Teste E2E - RF021

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF021 - Indexacao com Metadados
**Camada:** End-to-End
**Framework:** Playwright

---

## Indice de Cenarios

| ID | Cenario | Prioridade | Tempo Estimado |
|----|---------|------------|----------------|
| CN-E2E-001 | Fluxo completo: Upload → OCR → Indexacao → Busca | Critica | 5 min |
| CN-E2E-002 | Edicao de metadados → Reindexacao → Verificacao | Alta | 3 min |
| CN-E2E-003 | Configurar schema → Indexar doc → Validar campos | Alta | 4 min |
| CN-E2E-004 | Busca full-text com filtros → Visualizar resultado | Alta | 2 min |
| CN-E2E-005 | Aceitar sugestoes IA → Salvar → Buscar | Alta | 3 min |

---

## CN-E2E-001: Fluxo Completo de Indexacao

### Objetivo
Validar o fluxo end-to-end desde upload ate busca do documento.

### Pre-condicoes
- Sistema rodando (Backend + Frontend + Elasticsearch)
- Usuario autenticado
- Documento de teste disponivel

### Fluxo
```
Upload → Processamento OCR → Extracao Metadados → Indexacao → Busca
```

### Passos
1. Usuario faz login
2. Usuario acessa "Upload de Documentos"
3. Usuario seleciona arquivo (certidao-nascimento.pdf)
4. Sistema inicia processamento OCR
5. Usuario aguarda conclusao (30s-60s)
6. Sistema extrai metadados automaticamente
7. Usuario visualiza metadados sugeridos
8. Usuario confirma metadados
9. Sistema indexa documento
10. Usuario vai para busca
11. Usuario busca por "Joao Silva"
12. Sistema retorna documento indexado
13. Usuario visualiza documento nos resultados

### Resultado Esperado
- Upload bem-sucedido
- OCR concluido (status: COMPLETED)
- Metadados extraidos com confianca > 80%
- Documento indexado no Elasticsearch
- Documento aparece nos resultados de busca
- Tempo total < 2 minutos

### Criterios de Aceitacao
- [ ] Documento indexado corretamente
- [ ] Busca retorna o documento
- [ ] Metadados visiveis nos resultados
- [ ] Tempo de processamento aceitavel
- [ ] Sem erros de console
- [ ] UI responsiva durante processamento

### Dados de Teste
```
Arquivo: certidao-nascimento-teste.pdf
Conteudo esperado:
- Nome: Joao da Silva Santos
- Data: 15/01/2025
- Local: Sao Paulo
```

---

## CN-E2E-002: Edicao e Reindexacao

### Objetivo
Validar edicao de metadados e reindexacao automatica.

### Fluxo
```
Selecionar Doc → Editar Metadados → Salvar → Reindexacao → Buscar Nova Info
```

### Passos
1. Usuario busca documento existente
2. Usuario clica em "Editar Metadados"
3. Usuario altera campo "nome_pai" para "Jose Santos Silva"
4. Usuario clica em "Salvar"
5. Sistema reindexar automaticamente (< 5s)
6. Usuario busca por "Jose Santos Silva"
7. Documento aparece nos resultados

### Resultado Esperado
- Metadados atualizados
- Reindexacao automatica
- Busca funciona com novo valor
- Toast de sucesso exibido

### Criterios de Aceitacao
- [ ] Edicao salva corretamente
- [ ] Reindexacao em < 5s
- [ ] Busca retorna documento atualizado
- [ ] Log de alteracao registrado

---

## CN-E2E-003: Configuracao de Schema Customizado

### Objetivo
Validar criacao de schema e uso em indexacao.

### Fluxo
```
Admin: Config Schema → Usuario: Indexar Doc → Validar Campos Customizados
```

### Passos
1. Admin acessa "Config > Schemas"
2. Admin seleciona tipo "CERTIDAO_NASCIMENTO"
3. Admin adiciona campo customizado "numero_dnv"
4. Admin marca como obrigatorio
5. Admin salva schema
6. Usuario comum acessa indexacao
7. Formulario exibe novo campo "numero_dnv"
8. Usuario tenta salvar sem preencher
9. Sistema exibe erro "Campo obrigatorio"
10. Usuario preenche campo
11. Sistema salva com sucesso

### Resultado Esperado
- Schema customizado criado
- Campo obrigatorio validado
- Documento salvo com campo customizado
- Busca por campo customizado funciona

### Criterios de Aceitacao
- [ ] Schema salvo corretamente
- [ ] Campo renderizado no formulario
- [ ] Validacao de obrigatoriedade funciona
- [ ] Campo buscavel

---

## CN-E2E-004: Busca Avancada com Filtros

### Objetivo
Validar busca com multiplos filtros combinados.

### Fluxo
```
Busca Avancada → Aplicar Filtros → Ver Resultados → Refinar
```

### Passos
1. Usuario acessa "Busca Avancada"
2. Usuario seleciona filtro "Tipo: Certidao Nascimento"
3. Usuario define "Data: 01/01/2025 ate 31/12/2025"
4. Usuario adiciona filtro "Local: Sao Paulo"
5. Usuario clica em "Buscar"
6. Sistema retorna resultados filtrados
7. Usuario refina adicionando termo "Joao"
8. Sistema atualiza resultados

### Resultado Esperado
- Filtros aplicados corretamente
- Resultados correspondentes
- Paginacao funcional
- Performance < 1s

### Criterios de Aceitacao
- [ ] Multiplos filtros combinados (AND)
- [ ] Range de data funciona
- [ ] Resultados corretos
- [ ] URL reflete filtros

---

## CN-E2E-005: Aceitar Sugestoes da IA

### Objetivo
Validar aceitacao de sugestoes de metadados da IA.

### Fluxo
```
Ver Sugestoes → Aceitar/Rejeitar → Salvar → Verificar
```

### Passos
1. Usuario acessa documento com OCR concluido
2. Sistema exibe sugestoes da IA
3. Usuario visualiza badge de confianca (95%, 88%, 72%)
4. Usuario clica em "Confirmar" nas sugestoes com alta confianca
5. Usuario edita sugestao com baixa confianca
6. Usuario clica em "Salvar Todos"
7. Sistema salva e indexa
8. Usuario busca pelo documento
9. Documento aparece com metadados corretos

### Resultado Esperado
- Sugestoes exibidas com badges
- Confirmacao individual funciona
- Edicao de sugestoes possivel
- Salvamento bem-sucedido

### Criterios de Aceitacao
- [ ] Badges de confianca corretos
- [ ] Botoes de confirmar/editar funcionam
- [ ] Feedback visual adequado
- [ ] Dados salvos corretamente

---

## Configuracao de Ambiente E2E

```typescript
// playwright.config.ts
export default defineConfig({
  testDir: './tests/e2e',
  timeout: 120000, // 2 minutos por teste
  retries: 2,
  workers: 1, // Serial para E2E
  use: {
    baseURL: 'http://localhost:3000',
    trace: 'on-first-retry',
    video: 'retain-on-failure',
    screenshot: 'only-on-failure'
  },
  projects: [
    { name: 'chromium', use: { ...devices['Desktop Chrome'] } },
    { name: 'firefox', use: { ...devices['Desktop Firefox'] } },
    { name: 'mobile', use: { ...devices['iPhone 13'] } }
  ]
});
```

---

## Metricas de Qualidade

| Metrica | Meta | Observacao |
|---------|------|------------|
| Taxa de Sucesso | 100% | Testes estaveis |
| Tempo Execucao | < 20min | Suite completa |
| Flakiness | < 2% | Retries configurados |
| Cobertura Fluxos | 100% | Happy + Error paths |

---

## Dados de Teste

### Massa de Dados
- 50 documentos pre-indexados
- 10 schemas configurados
- 5 usuarios com roles diferentes
- Documentos de teste em `tests/fixtures/`

### Fixtures
```
tests/fixtures/
├── certidao-nascimento-001.pdf
├── certidao-casamento-001.pdf
├── escritura-001.pdf
├── schemas/
│   ├── certidao-nascimento.json
│   └── escritura.json
└── usuarios/
    ├── admin.json
    ├── operador.json
    └── consulta.json
```

---

## Rastreabilidade

| Cenario E2E | Use Cases | Backend | Frontend | Prioridade |
|-------------|-----------|---------|----------|------------|
| CN-E2E-001 | UC01, UC02 | CN-BE-001, CN-BE-002 | CN-FE-001, CN-FE-002 | P0 |
| CN-E2E-002 | UC03, UC05 | CN-BE-005 | CN-FE-005 | P0 |
| CN-E2E-003 | UC04 | CN-BE-006 | CN-FE-009 | P1 |
| CN-E2E-004 | UC01 | CN-BE-007, CN-BE-008 | CN-FE-007, CN-FE-008 | P0 |
| CN-E2E-005 | UC02, UC03 | CN-BE-003 | CN-FE-002, CN-FE-005 | P0 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente QA | Versao inicial dos cenarios E2E |
