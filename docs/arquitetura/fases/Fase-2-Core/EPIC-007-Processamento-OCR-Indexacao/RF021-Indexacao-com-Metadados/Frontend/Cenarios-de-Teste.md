# Cenarios de Teste - RF021 - Frontend

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF021 - Indexacao com Metadados
**Camada:** Frontend
**Framework:** React + MSW (Mock Service Worker)

---

## Indice de Cenarios

| ID | Cenario | Prioridade | Complexidade |
|----|---------|------------|--------------|
| CN-FE-001 | Renderizar formulario de indexacao | Alta | Baixa |
| CN-FE-002 | Exibir sugestoes de metadados da IA | Alta | Media |
| CN-FE-003 | Validacao de campos no frontend | Alta | Media |
| CN-FE-004 | Auto-complete de nomes | Media | Media |
| CN-FE-005 | Edicao de metadados extraidos | Alta | Baixa |
| CN-FE-006 | Feedback visual de indexacao | Media | Baixa |
| CN-FE-007 | Busca com filtros de metadados | Alta | Media |
| CN-FE-008 | Exibir resultados de busca destacados | Alta | Media |
| CN-FE-009 | Configurar schema de metadados (Admin) | Media | Alta |
| CN-FE-010 | Preview de documento com metadados | Alta | Media |

---

## CN-FE-001: Renderizar Formulario de Indexacao

### Objetivo
Validar renderizacao do formulario dinamico de indexacao baseado no tipo de documento.

### Pre-condicoes
- Usuario autenticado
- Documento selecionado
- Tipo de documento identificado

### Mock MSW
```typescript
// handlers/indexacao.handlers.ts
rest.get('/api/v1/schemas/:tipo', (req, res, ctx) => {
  return res(
    ctx.json({
      tipo: 'CERTIDAO_NASCIMENTO',
      campos: [
        {
          nome: 'nome_registrado',
          label: 'Nome do Registrado',
          tipo: 'text',
          obrigatorio: true,
          placeholder: 'Nome completo'
        },
        {
          nome: 'data_nascimento',
          label: 'Data de Nascimento',
          tipo: 'date',
          obrigatorio: true
        },
        {
          nome: 'nome_pai',
          label: 'Nome do Pai',
          tipo: 'text',
          obrigatorio: false
        }
      ]
    })
  );
});
```

### Passos
1. Usuario acessa tela de indexacao
2. Sistema carrega schema do tipo documento
3. Sistema renderiza campos dinamicamente
4. Usuario visualiza formulario

### Resultado Esperado
- Formulario renderizado com todos os campos do schema
- Campos obrigatorios marcados com asterisco (*)
- Placeholders exibidos corretamente
- Layout responsivo

### Criterios de Aceitacao
- [ ] Todos os campos do schema renderizados
- [ ] Campos obrigatorios destacados
- [ ] Tipos de input corretos (text, date, select)
- [ ] Responsivo (mobile, tablet, desktop)

### Dados de Teste
- Schema: Certidao Nascimento (5 campos)
- Schema: Escritura (8 campos)
- Schema: Procuracao (6 campos)

---

## CN-FE-002: Exibir Sugestoes de Metadados da IA

### Objetivo
Validar exibicao de valores pre-preenchidos pela IA com indicador de confianca.

### Pre-condicoes
- Documento com OCR concluido
- Metadados extraidos pela IA

### Mock MSW
```typescript
rest.get('/api/v1/documentos/:id/metadados-sugeridos', (req, res, ctx) => {
  return res(
    ctx.json({
      sugestoes: {
        nome_registrado: {
          valor: 'Joao da Silva Santos',
          confianca: 0.95,
          fonte: 'NER'
        },
        data_nascimento: {
          valor: '2025-01-15',
          confianca: 0.98,
          fonte: 'REGEX'
        },
        nome_pai: {
          valor: 'Jose Santos',
          confianca: 0.72,
          fonte: 'NER'
        }
      }
    })
  );
});
```

### Passos
1. Sistema carrega metadados sugeridos
2. Sistema pre-preenche formulario
3. Sistema exibe icone de IA ao lado dos campos
4. Sistema mostra badge de confianca (%, cor)
5. Usuario pode aceitar ou editar sugestoes

### Resultado Esperado
```
Nome: [Joao da Silva Santos] 🤖 95% [✓ Confirmar]
Data: [15/01/2025          ] 🤖 98% [✓ Confirmar]
Pai:  [Jose Santos         ] 🤖 72% [⚠ Revisar]
```

### Criterios de Aceitacao
- [ ] Icone de IA visivel nos campos sugeridos
- [ ] Badge de confianca com cores (verde > 90%, amarelo 70-90%, vermelho < 70%)
- [ ] Botao "Confirmar" para aceitar sugestao
- [ ] Campo editavel mesmo com sugestao

### Dados de Teste
- Sugestoes com confianca alta (> 90%)
- Sugestoes com confianca media (70-90%)
- Sugestoes com confianca baixa (< 70%)

---

## CN-FE-003: Validacao de Campos no Frontend

### Objetivo
Validar que validacoes de formulario funcionam no frontend antes do submit.

### Pre-condicoes
- Formulario renderizado
- Usuario tentando salvar

### Mock MSW
```typescript
// Nao e necessario mock - validacao e client-side
```

### Passos
1. Usuario preenche formulario
2. Usuario deixa campo obrigatorio vazio
3. Usuario clica em "Salvar"
4. Sistema valida campos
5. Sistema exibe mensagens de erro
6. Sistema destaca campos invalidos

### Resultado Esperado
```
⚠ Corrija os erros abaixo:
• Nome do Registrado e obrigatorio
• CPF invalido

Nome: [                    ] ← Campo vazio (borda vermelha)
CPF:  [123.456.789-99      ] ← CPF invalido (borda vermelha)
Data: [15/01/2025          ] ✓
```

### Criterios de Aceitacao
- [ ] Validacao antes do submit
- [ ] Mensagens de erro claras
- [ ] Campos invalidos destacados
- [ ] Focus no primeiro campo com erro
- [ ] Validacao em tempo real (onChange)

### Dados de Teste
- Campos vazios
- CPF invalido
- Data fora do range
- Formato incorreto

---

## CN-FE-004: Auto-Complete de Nomes

### Objetivo
Validar funcionalidade de auto-complete para campos de nome.

### Pre-condicoes
- Campo de nome focado
- Usuario digitando

### Mock MSW
```typescript
rest.get('/api/v1/autocomplete/nomes', (req, res, ctx) => {
  const query = req.url.searchParams.get('q');
  const sugestoes = [
    'Jose Santos Silva',
    'Jose Santos Oliveira',
    'Jose Santos Costa'
  ].filter(nome => nome.toLowerCase().includes(query.toLowerCase()));

  return res(ctx.json({ sugestoes }));
});
```

### Passos
1. Usuario digita em campo de nome
2. Sistema busca sugestoes (debounce 300ms)
3. Sistema exibe dropdown com opcoes
4. Usuario seleciona opcao ou continua digitando

### Resultado Esperado
```
Nome Pai: [Jose San▋        ]
          ┌─────────────────────────┐
          │ Jose Santos Silva       │
          │ Jose Santos Oliveira    │
          │ Jose Santos Costa       │
          └─────────────────────────┘
```

### Criterios de Aceitacao
- [ ] Debounce de 300ms
- [ ] Dropdown exibido apos 3 caracteres
- [ ] Navegacao por teclado (setas, Enter)
- [ ] Fechar dropdown ao clicar fora
- [ ] Destaque do termo buscado

---

## CN-FE-005: Edicao de Metadados Extraidos

### Objetivo
Validar edicao de metadados pre-preenchidos pela IA.

### Pre-condicoes
- Metadados sugeridos exibidos
- Usuario com permissao de edicao

### Mock MSW
```typescript
rest.put('/api/v1/documentos/:id/metadados', async (req, res, ctx) => {
  const body = await req.json();
  return res(
    ctx.json({
      success: true,
      metadados_atualizados: body.metadados,
      reindexacao_agendada: true
    })
  );
});
```

### Passos
1. Usuario edita campo sugerido
2. Sistema marca campo como "editado manualmente"
3. Usuario salva
4. Sistema envia PUT para API
5. Sistema exibe feedback de sucesso
6. Sistema atualiza estado

### Resultado Esperado
- Campo marcado como editado (badge "Editado")
- Salvamento bem-sucedido
- Toast: "Metadados atualizados com sucesso"
- Log de edicao registrado

### Criterios de Aceitacao
- [ ] Indicacao visual de campo editado
- [ ] Salvamento com debounce (auto-save)
- [ ] Feedback de sucesso
- [ ] Estado sincronizado

---

## CN-FE-006: Feedback Visual de Indexacao

### Objetivo
Validar feedback visual durante processo de indexacao.

### Pre-condicoes
- Usuario salvou metadados
- Indexacao em andamento

### Mock MSW
```typescript
rest.post('/api/v1/index', (req, res, ctx) => {
  return res(
    ctx.delay(2000), // Simular latencia
    ctx.json({
      success: true,
      documento_id: 'uuid',
      indexed_at: new Date().toISOString()
    })
  );
});
```

### Passos
1. Usuario clica em "Salvar e Indexar"
2. Sistema exibe loading spinner
3. Sistema desabilita botao
4. Sistema aguarda resposta
5. Sistema exibe feedback de sucesso/erro

### Resultado Esperado
```
Durante:
[⏳ Indexando documento...]  [Salvar] (desabilitado)

Sucesso:
[✓ Documento indexado com sucesso!]

Erro:
[✗ Erro ao indexar. Tente novamente.]
```

### Criterios de Aceitacao
- [ ] Loading spinner visivel
- [ ] Botao desabilitado durante processamento
- [ ] Toast de sucesso/erro
- [ ] Timeout de 30s
- [ ] Retry em caso de erro

---

## CN-FE-007: Busca com Filtros de Metadados

### Objetivo
Validar interface de busca com filtros estruturados.

### Pre-condicoes
- Usuario na tela de busca
- Documentos indexados

### Mock MSW
```typescript
rest.get('/api/v1/search', (req, res, ctx) => {
  const tipo = req.url.searchParams.get('tipo');
  const dataInicio = req.url.searchParams.get('data_inicio');

  return res(
    ctx.json({
      total: 45,
      hits: [
        {
          documento_id: 'uuid-001',
          tipo: 'CERTIDAO_NASCIMENTO',
          metadados: {
            nome_registrado: 'Joao Silva',
            data_nascimento: '2025-01-15'
          }
        }
      ]
    })
  );
});
```

### Passos
1. Usuario acessa busca avancada
2. Usuario seleciona filtros (tipo, data, etc)
3. Usuario clica em "Buscar"
4. Sistema envia query para API
5. Sistema exibe resultados

### Resultado Esperado
```
Filtros:
Tipo: [Certidao Nascimento v]
Data: [01/01/2025] ate [31/12/2025]

[Buscar]

Resultados: 45 documentos encontrados
```

### Criterios de Aceitacao
- [ ] Multiplos filtros combinados (AND)
- [ ] Filtros persistidos na URL
- [ ] Loading durante busca
- [ ] Paginacao de resultados
- [ ] Reset de filtros

---

## CN-FE-008: Exibir Resultados com Highlight

### Objetivo
Validar exibicao de resultados de busca com destaque dos termos buscados.

### Pre-condicoes
- Busca executada
- Resultados retornados

### Mock MSW
```typescript
rest.get('/api/v1/search', (req, res, ctx) => {
  return res(
    ctx.json({
      total: 10,
      hits: [
        {
          documento_id: 'uuid-001',
          score: 8.5,
          highlight: 'nasceu <mark>JOAO DA SILVA</mark> filho de...'
        }
      ]
    })
  );
});
```

### Passos
1. Sistema recebe resultados
2. Sistema renderiza lista
3. Sistema destaca termos buscados (HTML mark)
4. Sistema ordena por relevancia (score)

### Resultado Esperado
```
Resultado 1 (Score: 8.5)
Certidao de Nascimento - 15/01/2025
...nasceu JOAO DA SILVA filho de...
       ^^^^^^^^^^^^^^^^ (destacado)

[Ver Documento]
```

### Criterios de Aceitacao
- [ ] Termos buscados destacados
- [ ] Score de relevancia exibido
- [ ] Ordenacao por relevancia
- [ ] Snippet do contexto
- [ ] Link para documento completo

---

## CN-FE-009: Configurar Schema de Metadados (Admin)

### Objetivo
Validar interface de configuracao de schemas para administradores.

### Pre-condicoes
- Usuario com role ADMIN
- Acesso a configuracoes

### Mock MSW
```typescript
rest.get('/api/v1/schemas', (req, res, ctx) => {
  return res(
    ctx.json({
      schemas: [
        { id: '1', tipo: 'CERTIDAO_NASCIMENTO', campos: [] },
        { id: '2', tipo: 'ESCRITURA', campos: [] }
      ]
    })
  );
});

rest.post('/api/v1/schemas', async (req, res, ctx) => {
  const body = await req.json();
  return res(
    ctx.json({
      success: true,
      schema_id: 'new-uuid',
      tipo: body.tipo
    })
  );
});
```

### Passos
1. Admin acessa "Config > Schemas"
2. Admin seleciona tipo de documento
3. Admin adiciona campo dinamico
4. Admin configura atributos do campo
5. Admin salva schema
6. Sistema valida e persiste

### Resultado Esperado
- Interface drag-and-drop para ordenar campos
- Form builder para adicionar campos
- Preview do formulario gerado
- Validacao de schema

### Criterios de Aceitacao
- [ ] CRUD completo de schemas
- [ ] Drag-and-drop funcional
- [ ] Preview em tempo real
- [ ] Validacao de campos obrigatorios
- [ ] Versionamento de schema

---

## CN-FE-010: Preview de Documento com Metadados

### Objetivo
Validar visualizacao de documento com metadados lado a lado.

### Pre-condicoes
- Documento selecionado
- Metadados disponiveis

### Mock MSW
```typescript
rest.get('/api/v1/documentos/:id', (req, res, ctx) => {
  return res(
    ctx.json({
      documento_id: 'uuid',
      tipo: 'CERTIDAO_NASCIMENTO',
      url_preview: '/docs/preview.pdf',
      metadados: {
        nome_registrado: 'Joao Silva',
        data_nascimento: '2025-01-15'
      }
    })
  );
});
```

### Passos
1. Usuario clica em documento
2. Sistema carrega preview (PDF/Imagem)
3. Sistema exibe metadados ao lado
4. Usuario pode editar metadados inline

### Resultado Esperado
```
┌────────────────────┬────────────────────┐
│ PREVIEW DOCUMENTO  │ METADADOS          │
│                    │                    │
│  [IMAGEM PDF]      │ Tipo: Certidao     │
│                    │ Nome: Joao Silva   │
│                    │ Data: 15/01/2025   │
│                    │                    │
│                    │ [Editar]           │
└────────────────────┴────────────────────┘
```

### Criterios de Aceitacao
- [ ] Layout split-screen
- [ ] Preview renderizado (PDF.js)
- [ ] Metadados em painel lateral
- [ ] Edicao inline
- [ ] Responsivo (mobile: tabs)

---

## Metricas de Qualidade

| Metrica | Meta | Observacao |
|---------|------|------------|
| Cobertura de Componentes | > 80% | React Testing Library |
| Acessibilidade (a11y) | Score A | WCAG 2.1 AA |
| Performance (Lighthouse) | > 90 | Core Web Vitals |
| Testes E2E Passando | 100% | MSW Mockado |

---

## Rastreabilidade

| Cenario | Use Case | Componente | Prioridade |
|---------|----------|------------|------------|
| CN-FE-001 | UC03 | FormularioIndexacao | P0 |
| CN-FE-002 | UC02 | SugestoesIA | P0 |
| CN-FE-003 | UC03 | ValidacaoForm | P0 |
| CN-FE-004 | UC03 | AutoComplete | P1 |
| CN-FE-005 | UC03 | EdicaoMetadados | P0 |
| CN-FE-006 | UC01 | FeedbackIndexacao | P1 |
| CN-FE-007 | UC01 | BuscaAvancada | P0 |
| CN-FE-008 | UC01 | ResultadosBusca | P0 |
| CN-FE-009 | UC04 | ConfigSchema | P1 |
| CN-FE-010 | UC03 | PreviewDocumento | P1 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente QA | Versao inicial dos cenarios frontend |
