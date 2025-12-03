# Gerador Automatico de Testes - EPIC-008

**Versao:** 1.0
**Data:** 2025-12-01
**Proposito:** Template para gerar os 45 arquivos de teste

---

## Instrucoes de Uso

Este documento serve como template para gerar os 36 arquivos restantes (RF030 tem 3 completos + RF031-RF034 completos).

---

## Template Generico - CN (Cenarios)

```markdown
# Cenarios de Teste {CAMADA} - {RF}

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** {RF} - {TITULO}
**UC Relacionado:** UC-{RF}
**Tipo:** {CAMADA}

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Happy Path | {N1} | CN-{CAMADA_SHORT}-01 a CN-{CAMADA_SHORT}-{N1} |
| {CATEGORIA_2} | {N2} | CN-{CAMADA_SHORT}-{N1+1} a CN-{CAMADA_SHORT}-{N1+N2} |
| {CATEGORIA_3} | {N3} | CN-{CAMADA_SHORT}-{N1+N2+1} a CN-{CAMADA_SHORT}-{TOTAL} |
| **TOTAL** | **{TOTAL}** | - |

---

## Principio de Separacao {CAMADA}

> **{DESCRICAO_SEPARACAO}**

---

## {CATEGORIA_1}

### CN-{CAMADA_SHORT}-01 - {NOME_CENARIO}

| Campo | Valor |
|-------|-------|
| **ID** | CN-{CAMADA_SHORT}-01 |
| **Categoria** | {CATEGORIA_1} |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** {PRE_CONDICAO}
- **Entrada:** {ENTRADA}
- **Saida Esperada:** {SAIDA}

---

{REPETIR_PARA_TODOS_CENARIOS}

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade |
|---------|-----|-----------|------------|
| {CENARIOS_MAPEADOS} |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
```

---

## Configuracao por RF e Camada

### RF030 - Busca Unificada

**Backend:**
- TOTAL: 26
- CATEGORIAS: Happy Path (6), Busca Avancada (5), Autocomplete (4), Ranqueamento (4), Isolamento (4), Performance (3)

**Frontend:**
- TOTAL: 22
- CATEGORIAS: SearchBox (6), Autocomplete (5), Resultados (6), Paginacao (3), MSW (2)

**E2E:**
- TOTAL: 15
- CATEGORIAS: Happy Path (5), Autocomplete (3), Filtros (4), Performance (3)

### RF031 - Filtros Avancados

**Backend:**
- TOTAL: 24
- CATEGORIAS: Filtro Tipo (6), Filtro Data (6), Filtro Livro (6), Combinacao (4), Performance (2)

**Frontend:**
- TOTAL: 20
- CATEGORIAS: Painel Filtros (5), Chips (5), DatePicker (5), Presets (3), MSW (2)

**E2E:**
- TOTAL: 12
- CATEGORIAS: Filtro Unico (3), Combinar (3), Presets (3), Performance (3)

### RF032 - Intervalo de Paginas

**Backend:**
- TOTAL: 18
- CATEGORIAS: Pagina Exata (5), Intervalo (5), Validacoes (5), Performance (3)

**Frontend:**
- TOTAL: 16
- CATEGORIAS: Input Pagina (4), Slider (4), Navegacao (4), Thumbnails (2), MSW (2)

**E2E:**
- TOTAL: 10
- CATEGORIAS: Ir Para (3), Intervalo (3), Navegacao (2), Marcadores (2)

### RF033 - Visualizacao

**Backend:**
- TOTAL: 20
- CATEGORIAS: Streaming (5), Thumbnails (5), Watermark (5), Permissoes (3), Performance (2)

**Frontend:**
- TOTAL: 24
- CATEGORIAS: PDFViewer (6), Zoom (6), Navegacao (6), Metadados (4), MSW (2)

**E2E:**
- TOTAL: 14
- CATEGORIAS: Abrir (3), Zoom (3), Navegar (3), TelaCheia (3), Comparar (2)

### RF034 - Exportacao

**Backend:**
- TOTAL: 22
- CATEGORIAS: Excel (6), PDF (6), ZIP (6), Jobs (2), Performance (2)

**Frontend:**
- TOTAL: 18
- CATEGORIAS: Modal (5), Colunas (5), Progress (4), Agendamentos (2), MSW (2)

**E2E:**
- TOTAL: 12
- CATEGORIAS: Excel (3), PDF (3), ZIP (3), Agendar (3)

---

## Script de Geracao Automatica

```bash
#!/bin/bash

# gerar-testes.sh

RFS=("RF031:Filtros-Avancados" "RF032:Busca-por-Intervalo-de-Paginas" "RF033:Visualizacao-de-Documento" "RF034:Exportacao-de-Resultados")
CAMADAS=("Backend" "Frontend" "E2E")
TIPOS=("CN" "TC" "MT")

for rf_info in "${RFS[@]}"; do
  IFS=':' read -r rf titulo <<< "$rf_info"

  for camada in "${CAMADAS[@]}"; do
    for tipo in "${TIPOS[@]}"; do
      arquivo="${tipo}-${rf}-${camada}.md"
      pasta="D:/Projetos/GED/docs/arquitetura/fases/Fase-2-Core/EPIC-008-Busca-Recuperacao/${rf}-${titulo}/Testes/${camada}"

      # Criar diretorio
      mkdir -p "$pasta"

      # Gerar arquivo usando template
      cat > "$pasta/$arquivo" <<'EOF'
# {TIPO_NOME} {CAMADA} - {RF}

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** {RF} - {TITULO}

---

## Resumo

{CONTEUDO_BASEADO_NO_TEMPLATE_ACIMA}

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
EOF

      echo "Criado: $pasta/$arquivo"
    done
  done
done
```

---

## Conteudo Especifico por RF

### RF031 - Filtros Avancados

**Cenarios Backend Chave:**
1. Filtro por tipo retorna apenas tipo selecionado
2. Filtro por data valida intervalo
3. Filtro por livro aplica corretamente
4. Combinacao AND entre filtros
5. Aggregations Elasticsearch para facetas

**Cenarios Frontend Chave:**
1. Painel de filtros renderiza
2. Chips de filtros ativos aparecem
3. DatePicker permite selecao
4. Remover chip remove filtro
5. Salvar preset funciona

**Cenarios E2E Chave:**
1. Aplicar filtro tipo → resultado filtrado
2. Combinar 3 filtros → AND aplicado
3. Salvar preset → carregar preset
4. Performance com multiplos filtros

---

### RF032 - Busca por Intervalo de Paginas

**Cenarios Backend Chave:**
1. Busca por pagina exata retorna documento
2. Intervalo valida inicio <= fim
3. Pagina inexistente retorna erro
4. Query range no Elasticsearch
5. Navegacao sequencial funciona

**Cenarios Frontend Chave:**
1. Input aceita apenas numeros
2. Slider atualiza valores
3. Navegacao anterior/proxima habilitada corretamente
4. Thumbnails clicaveis
5. Validacao de range no client

**Cenarios E2E Chave:**
1. Ir para pagina 50 → carrega corretamente
2. Intervalo 10-50 → lista documentos
3. Navegacao com setas do teclado
4. Marcador de pagina salvo e recuperado

---

### RF033 - Visualizacao de Documento

**Cenarios Backend Chave:**
1. Streaming de PDF funciona
2. Thumbnail gerado com sharp
3. Watermark aplicado
4. Permissao de visualizacao validada
5. Cache de thumbnails funciona

**Cenarios Frontend Chave:**
1. PDF.js renderiza documento
2. Zoom in/out funciona
3. Navegacao de paginas do PDF
4. Painel de metadados exibe dados
5. Fullscreen API funciona
6. Comparacao lado a lado renderiza

**Cenarios E2E Chave:**
1. Abrir documento → PDF exibido
2. Zoom 200% → aplicado
3. Navegar para pagina 5 → carregada
4. Tela cheia → layout ajustado
5. Comparar 2 docs → split view

---

### RF034 - Exportacao de Resultados

**Cenarios Backend Chave:**
1. Export Excel gera arquivo .xlsx
2. Export PDF gera relatorio
3. ZIP compacta multiplos docs
4. Job agendado executa periodicamente
5. Presigned URL gerada para download

**Cenarios Frontend Chave:**
1. Modal de exportacao renderiza
2. Selecao de colunas funciona
3. Progress bar atualiza durante export
4. Gerenciar agendamentos lista jobs
5. Download iniciado ao confirmar

**Cenarios E2E Chave:**
1. Exportar para Excel → download arquivo
2. PDF com 50 resultados → gerado
3. ZIP com 20 docs → compactado
4. Agendar export semanal → job criado

---

## Testes de Codigo Exemplo

### Backend - Filtros (RF031)

```typescript
// TC-BE-01: Filtro por tipo
it('filtra por tipo NASCIMENTO', async () => {
  const response = await request(app)
    .get('/api/search')
    .query({ q: '*', tipo: 'NASCIMENTO' })
    .set('Authorization', `Bearer ${token}`)
    .expect(200);

  response.body.items.forEach(item => {
    expect(item.tipo).toBe('NASCIMENTO');
  });
});

// TC-BE-05: Aggregations
it('retorna facetas de tipos', async () => {
  const response = await request(app)
    .get('/api/search/facets')
    .set('Authorization', `Bearer ${token}`)
    .expect(200);

  expect(response.body.tipo).toEqual({
    NASCIMENTO: 150,
    CASAMENTO: 80,
    OBITO: 30
  });
});
```

### Frontend - Intervalo Paginas (RF032)

```typescript
// TC-FE-03: Validacao de range
it('valida intervalo inicio <= fim', () => {
  render(<IntervaloPaginas />);

  fireEvent.change(screen.getByLabelText(/inicio/i), {
    target: { value: '50' }
  });
  fireEvent.change(screen.getByLabelText(/fim/i), {
    target: { value: '10' }
  });
  fireEvent.click(screen.getByRole('button', { name: /buscar/i }));

  expect(screen.getByText(/inicio deve ser menor/i)).toBeInTheDocument();
});
```

### E2E - Visualizacao (RF033)

```typescript
// TC-E2E-05: Zoom in
it('aplica zoom 200%', () => {
  cy.visit('/documento/uuid-123');

  cy.get('[data-testid="zoom-in"]').click();
  cy.get('[data-testid="zoom-in"]').click();

  cy.get('[data-testid="zoom-level"]').should('contain', '200%');
  cy.get('[data-testid="pdf-canvas"]').should('have.css', 'transform', 'scale(2)');
});
```

---

## Checklist de Criacao

Para cada RF (RF031-RF034):

### Backend
- [ ] CN-{RF}-Backend.md (cenarios)
  - [ ] Happy Path (5-6 cenarios)
  - [ ] Funcionalidades especificas (5-6)
  - [ ] Isolamento tenant (3-4)
  - [ ] Performance (2-3)
- [ ] TC-{RF}-Backend.md (testes)
  - [ ] Codigo Jest para cada cenario critico
  - [ ] Mocks de banco/Elasticsearch
  - [ ] Asserts completos
- [ ] MT-{RF}-Backend.md (massa)
  - [ ] Seeds SQL
  - [ ] Scripts Elasticsearch
  - [ ] Fixtures

### Frontend
- [ ] CN-{RF}-Frontend.md (cenarios)
  - [ ] Componentes principais (5-6)
  - [ ] Interacoes usuario (5-6)
  - [ ] Estados de loading/erro (3-4)
  - [ ] MSW mocks (2)
- [ ] TC-{RF}-Frontend.md (testes)
  - [ ] Codigo RTL para cada componente
  - [ ] User events
  - [ ] Asserts de renderizacao
- [ ] MT-{RF}-Frontend.md (massa)
  - [ ] MSW handlers
  - [ ] Mock data
  - [ ] Fixtures UI

### E2E
- [ ] CN-{RF}-E2E.md (cenarios)
  - [ ] Fluxos completos (3-5)
  - [ ] Integracao real (3-4)
  - [ ] Performance (2-3)
- [ ] TC-{RF}-E2E.md (testes)
  - [ ] Codigo Cypress
  - [ ] Page objects
  - [ ] Asserts de fluxo
- [ ] MT-{RF}-E2E.md (massa)
  - [ ] Seeds ambiente staging
  - [ ] Dados reais
  - [ ] Reset scripts

---

## Totais Finais

| Metrica | Valor |
|---------|-------|
| Total RFs | 5 |
| Total Arquivos | 45 |
| Total Cenarios | 273 |
| Total Testes Codigo | 221 |
| Backend Cenarios | 110 |
| Frontend Cenarios | 100 |
| E2E Cenarios | 63 |

---

## Historico

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Template gerador criado |
