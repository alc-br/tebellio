# Matriz de Rastreabilidade - RF072 - Frontend

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF072 - Validacao de Paginacao
**Camada:** Frontend
**Status:** Planejamento

---

## Visao Geral

### Objetivo
Garantir cobertura completa de testes de interface para validacao de paginacao.

### Escopo
- Componentes Angular
- Formularios e validacoes
- Feedback visual ao usuario
- Responsividade

---

## Matriz Principal: UC x Cenarios x Testes

| Caso de Uso | Cenario | Caso de Teste | Componente | Status |
|-------------|---------|---------------|------------|--------|
| UC01 - Validar Insercao Simplex | CN01-FE | TC01.01 | UploadPaginaComponent | Pendente |
| UC01 - Validar Insercao Simplex | CN01-FE | TC01.02 | UploadPaginaComponent | Pendente |
| UC01 - Validar Insercao Simplex | CN02-FE | TC01.03 | UploadPaginaComponent | Pendente |
| UC01 - Validar Insercao Simplex | CN03-FE | TC01.04 | UploadPaginaComponent | Pendente |
| UC01 - Validar Insercao Simplex | CN04-FE | TC01.05 | UploadPaginaComponent | Pendente |
| UC02 - Validar Insercao Duplex | CN06-FE | TC02.01 | UploadPaginaComponent | Pendente |
| UC02 - Validar Insercao Duplex | CN06-FE | TC02.02 | UploadPaginaComponent | Pendente |
| UC02 - Validar Insercao Duplex | CN08-FE | TC02.03 | UploadPaginaComponent | Pendente |
| UC02 - Validar Insercao Duplex | CN09-FE | TC02.04 | UploadPaginaComponent | Pendente |
| UC02 - Validar Insercao Duplex | CN07-FE | TC02.05 | FolhaCardComponent | Pendente |
| UC03 - Detectar Lacunas | CN11-FE | TC03.01 | IntegridadeDashboardComponent | Pendente |
| UC03 - Detectar Lacunas | CN12-FE | TC03.02 | IntegridadeDashboardComponent | Pendente |
| UC03 - Detectar Lacunas | CN13-FE | TC03.03 | TimelineComponent | Pendente |
| UC03 - Detectar Lacunas | CN14-FE | TC03.04 | IntegridadeDashboardComponent | Pendente |
| UC03 - Detectar Lacunas | CN15-FE | TC03.05 | LivroMenuComponent | Pendente |
| UC04 - Corrigir Sequencia | CN16-FE | TC04.01 | CorrecaoWizardComponent | Pendente |
| UC04 - Corrigir Sequencia | CN16-FE | TC04.02 | CorrecaoWizardComponent | Pendente |
| UC04 - Corrigir Sequencia | CN17-FE | TC04.03 | CorrecaoWizardComponent | Pendente |
| UC04 - Corrigir Sequencia | CN18-FE | TC04.04 | AuditoriaListComponent | Pendente |
| UC04 - Corrigir Sequencia | CN19-FE | TC04.05 | CorrecaoWizardComponent | Pendente |
| UC04 - Corrigir Sequencia | CN20-FE | TC04.06 | CorrecaoWizardComponent | Pendente |
| Responsividade | CN21-FE | TC05.01 | Todos | Pendente |

**Total:** 22 casos de teste

---

## Cobertura por Componente

### UploadPaginaComponent

| Cenario | Teste | Funcionalidade Testada |
|---------|-------|------------------------|
| CN01-FE | TC01.01 | Campo tipo desabilitado para Simplex |
| CN01-FE | TC01.02 | Tooltip explicativo Simplex |
| CN02-FE | TC01.03 | Mensagem de sucesso |
| CN03-FE | TC01.04 | Mensagem de erro verso rejeitado |
| CN04-FE | TC01.05 | Validacao numero manual |
| CN06-FE | TC02.01 | Radio buttons habilitados Duplex |
| CN06-FE | TC02.02 | Campo folha condicional |
| CN08-FE | TC02.03 | Bloqueio verso sem frente |
| CN09-FE | TC02.04 | Checkbox verso em branco |

**Total:** 9 testes
**Cobertura Esperada:** 85%

---

### FolhaCardComponent

| Cenario | Teste | Funcionalidade Testada |
|---------|-------|------------------------|
| CN07-FE | TC02.05 | Exibicao estado PARCIAL |
| CN10-FE | - | Exibicao estado COMPLETA |
| CN10-FE | - | Verso em branco visual |

**Total:** 3 testes
**Cobertura Esperada:** 80%

---

### IntegridadeDashboardComponent

| Cenario | Teste | Funcionalidade Testada |
|---------|-------|------------------------|
| CN11-FE | TC03.01 | Renderizacao status geral |
| CN11-FE | TC03.01 | Listagem de lacunas |
| CN12-FE | TC03.02 | Filtro por tipo de lacuna |
| CN14-FE | TC03.04 | Exportacao PDF |

**Total:** 4 testes
**Cobertura Esperada:** 85%

---

### TimelineComponent

| Cenario | Teste | Funcionalidade Testada |
|---------|-------|------------------------|
| CN13-FE | TC03.03 | Geracao de timeline |
| CN13-FE | TC03.03 | Destaque de lacunas |
| CN13-FE | TC03.03 | Tooltips informativos |

**Total:** 3 testes
**Cobertura Esperada:** 75%

---

### CorrecaoWizardComponent

| Cenario | Teste | Funcionalidade Testada |
|---------|-------|------------------------|
| CN16-FE | TC04.01 | Navegacao entre passos |
| CN16-FE | TC04.02 | Validacao de campos |
| CN17-FE | TC04.03 | Dialog de confirmacao |
| CN19-FE | TC04.05 | Exibicao de erros |
| CN20-FE | TC04.06 | Progresso em lote |

**Total:** 5 testes
**Cobertura Esperada:** 85%

---

### AuditoriaListComponent

| Cenario | Teste | Funcionalidade Testada |
|---------|-------|------------------------|
| CN18-FE | TC04.04 | Listagem de auditorias |
| CN18-FE | TC04.04 | Formatacao de datas |
| CN18-FE | TC04.04 | Exibicao de justificativas |

**Total:** 3 testes
**Cobertura Esperada:** 75%

---

## Cobertura por Regra de Negocio

### RN-072.1: Simplex nao aceita verso

| Componente | Teste | Validacao UI |
|------------|-------|--------------|
| UploadPaginaComponent | TC01.01 | Campo tipo desabilitado |
| UploadPaginaComponent | TC01.02 | Tooltip explicativo |
| UploadPaginaComponent | TC01.04 | Mensagem de erro |

**Cobertura:** 3 testes

---

### RN-072.2: Duplex exige sequencia frente-verso

| Componente | Teste | Validacao UI |
|------------|-------|--------------|
| UploadPaginaComponent | TC02.01 | Radio buttons habilitados |
| UploadPaginaComponent | TC02.03 | Bloqueio verso sem frente |
| FolhaCardComponent | TC02.05 | Indicador de folha parcial |

**Cobertura:** 3 testes

---

### RN-072.3: Permite verso em branco

| Componente | Teste | Validacao UI |
|------------|-------|--------------|
| UploadPaginaComponent | TC02.04 | Checkbox verso branco |
| FolhaCardComponent | - | Visual verso branco |

**Cobertura:** 2 testes

---

### RN-072.4: Deteccao e correcao de inconsistencias

| Componente | Teste | Validacao UI |
|------------|-------|--------------|
| IntegridadeDashboardComponent | TC03.01 | Dashboard de status |
| IntegridadeDashboardComponent | TC03.02 | Filtro de lacunas |
| TimelineComponent | TC03.03 | Timeline visual |
| CorrecaoWizardComponent | TC04.01 | Wizard de correcao |
| CorrecaoWizardComponent | TC04.06 | Progresso em lote |
| AuditoriaListComponent | TC04.04 | Historico de correcoes |

**Cobertura:** 6 testes

---

## Cobertura por Tipo de Teste

### Testes de Renderizacao

| Teste | Componente | Validacao |
|-------|------------|-----------|
| TC01.01 | UploadPaginaComponent | Formulario Simplex |
| TC02.01 | UploadPaginaComponent | Formulario Duplex |
| TC02.05 | FolhaCardComponent | Card de folha |
| TC03.01 | IntegridadeDashboardComponent | Dashboard |
| TC03.03 | TimelineComponent | Timeline |
| TC04.01 | CorrecaoWizardComponent | Wizard |
| TC04.04 | AuditoriaListComponent | Historico |

**Total:** 7 testes

---

### Testes de Interacao

| Teste | Componente | Interacao |
|-------|------------|-----------|
| TC01.03 | UploadPaginaComponent | Submit formulario |
| TC02.02 | UploadPaginaComponent | Selecao de tipo |
| TC02.04 | UploadPaginaComponent | Toggle checkbox |
| TC03.02 | IntegridadeDashboardComponent | Filtro |
| TC03.04 | IntegridadeDashboardComponent | Exportar PDF |
| TC04.01 | CorrecaoWizardComponent | Navegacao stepper |
| TC04.03 | CorrecaoWizardComponent | Dialog confirmacao |

**Total:** 7 testes

---

### Testes de Validacao

| Teste | Componente | Validacao |
|-------|------------|-----------|
| TC01.05 | UploadPaginaComponent | Numero manual |
| TC02.03 | UploadPaginaComponent | Verso sem frente |
| TC04.02 | CorrecaoWizardComponent | Campos obrigatorios |

**Total:** 3 testes

---

### Testes de Feedback

| Teste | Componente | Feedback |
|-------|------------|----------|
| TC01.03 | UploadPaginaComponent | Mensagem sucesso |
| TC01.04 | UploadPaginaComponent | Mensagem erro |
| TC04.05 | CorrecaoWizardComponent | Erro de correcao |
| TC04.06 | CorrecaoWizardComponent | Progresso |

**Total:** 4 testes

---

### Testes de Responsividade

| Teste | Componentes | Validacao |
|-------|-------------|-----------|
| TC05.01 | Todos | Layout mobile |

**Total:** 1 teste

---

## Matriz de Servicos Mockados

| Servico | Metodos Mockados | Usado em |
|---------|------------------|----------|
| PaginacaoService | uploadPagina | TC01.03, TC01.04 |
| PaginacaoService | listarPaginas | TC01.05, TC02.03 |
| IntegridadeService | validarIntegridade | TC03.01, TC03.02 |
| IntegridadeService | gerarRelatorioPDF | TC03.04 |
| CorrecaoService | corrigirLacuna | TC04.05, TC04.06 |
| CorrecaoService | aplicarCorrecao | TC04.01, TC04.03 |
| AuditoriaService | listarAuditorias | TC04.04 |

---

## Dependencias Entre Testes

### Fluxo de Teste Simplex

```
TC01.01 (Renderizar formulario)
  |
  +-- TC01.02 (Tooltip)
  +-- TC01.03 (Upload sucesso)
      |
      +-- TC01.04 (Erro)
      +-- TC01.05 (Validacao)
```

---

### Fluxo de Teste Duplex

```
TC02.01 (Renderizar formulario)
  |
  +-- TC02.02 (Campo folha)
  +-- TC02.03 (Bloqueio verso)
  +-- TC02.04 (Verso branco)
      |
      +-- TC02.05 (Card folha)
```

---

### Fluxo de Integridade

```
TC03.01 (Dashboard)
  |
  +-- TC03.02 (Filtro)
  +-- TC03.03 (Timeline)
  +-- TC03.04 (Exportar)
      |
      +-- TC04.01 (Wizard correcao)
```

---

## Fixtures e Test Data

### Fixture de Livro Simplex

```typescript
export const mockLivroSimplex = {
  id: 'LIV-001',
  codigo: 'A-001',
  tipo: 'REGISTRO',
  modo_paginacao: 'SIMPLEX',
  total_paginas: 10,
  totalLacunas: 0
};
```

---

### Fixture de Livro Duplex

```typescript
export const mockLivroDuplex = {
  id: 'LIV-002',
  codigo: 'B-001',
  tipo: 'REGISTRO',
  modo_paginacao: 'DUPLEX',
  total_folhas: 5,
  total_paginas: 10,
  totalLacunas: 2
};
```

---

### Fixture de Relatorio

```typescript
export const mockRelatorioIntegridade = {
  livro_id: 'LIV-001',
  status: 'INCONSISTENTE',
  resumo: {
    total_paginas: 45,
    paginas_faltantes: 2,
    duplicidades: 1,
    ordem_incorreta: 0
  },
  lacunas: [
    { tipo: 'PAGINA_FALTANTE', numero: 15, severidade: 'ALTA' },
    { tipo: 'PAGINA_FALTANTE', numero: 22, severidade: 'ALTA' },
    { tipo: 'DUPLICIDADE', numero: 30, severidade: 'CRITICA' }
  ],
  recomendacoes: [
    'Digitalizar pagina 15',
    'Digitalizar pagina 22',
    'Resolver duplicidade na pagina 30'
  ]
};
```

---

### Fixture de Auditorias

```typescript
export const mockAuditorias = [
  {
    id: 'AUD-001',
    tipo_correcao: 'INSERIR_PAGINA',
    pagina_afetada: 15,
    data: new Date('2025-12-01T10:00:00'),
    usuario: 'admin@cartorio.com',
    justificativa: 'Digitalizacao atrasada'
  },
  {
    id: 'AUD-002',
    tipo_correcao: 'MARCAR_BRANCO',
    pagina_afetada: 22,
    data: new Date('2025-12-01T11:00:00'),
    usuario: 'admin@cartorio.com',
    justificativa: 'Verso original em branco'
  }
];
```

---

## Automacao e CI/CD

### Pipeline Angular

```yaml
# .gitlab-ci.yml

test:frontend:rf072:
  stage: test
  script:
    - npm install
    - ng test --include='**/*rf072*.spec.ts' --code-coverage --watch=false --browsers=ChromeHeadless
    - npx nyc report --reporter=text-summary
  coverage: '/Statements\s+:\s+(\d+\.?\d*)%/'
  artifacts:
    reports:
      coverage_report:
        coverage_format: cobertura
        path: coverage/cobertura-coverage.xml
```

---

### Comandos de Execucao

```bash
# Executar todos os testes RF072
npm run test:rf072

# Com cobertura
npm run test:rf072:coverage

# Watch mode
npm run test:rf072:watch

# Headless
ng test --include='**/*rf072*.spec.ts' --browsers=ChromeHeadless

# Gerar relatorio HTML
ng test --include='**/*rf072*.spec.ts' --code-coverage
open coverage/index.html
```

---

## Metricas de Qualidade

### Criterios de Aceitacao

| Metrica | Valor Minimo | Valor Alvo |
|---------|--------------|------------|
| Cobertura de Linhas | 75% | 85% |
| Cobertura de Branches | 70% | 80% |
| Testes Passando | 100% | 100% |
| Tempo de Execucao | < 60s | < 45s |

---

### Distribuicao de Cobertura por Componente

```
UploadPaginaComponent:          9 testes  (40.9%)
FolhaCardComponent:             3 testes  (13.6%)
IntegridadeDashboardComponent:  4 testes  (18.2%)
TimelineComponent:              3 testes  (13.6%)
CorrecaoWizardComponent:        5 testes  (22.7%)
AuditoriaListComponent:         3 testes  (13.6%)
Responsividade:                 1 teste   ( 4.5%)
                               ──────────
Total:                         22 testes (100.0%)
```

---

## Rastreabilidade Reversa

### De Teste para Requisito

| Teste | Cenario | Componente | Caso de Uso | Requisito |
|-------|---------|------------|-------------|-----------|
| TC01.01 | CN01-FE | UploadPaginaComponent | UC01 | RF072 |
| TC01.02 | CN01-FE | UploadPaginaComponent | UC01 | RF072 |
| TC01.03 | CN02-FE | UploadPaginaComponent | UC01 | RF072 |
| TC01.04 | CN03-FE | UploadPaginaComponent | UC01 | RF072 |
| TC01.05 | CN04-FE | UploadPaginaComponent | UC01 | RF072 |
| TC02.01 | CN06-FE | UploadPaginaComponent | UC02 | RF072 |
| TC02.02 | CN06-FE | UploadPaginaComponent | UC02 | RF072 |
| TC02.03 | CN08-FE | UploadPaginaComponent | UC02 | RF072 |
| TC02.04 | CN09-FE | UploadPaginaComponent | UC02 | RF072 |
| TC02.05 | CN07-FE | FolhaCardComponent | UC02 | RF072 |
| TC03.01 | CN11-FE | IntegridadeDashboardComponent | UC03 | RF072 |
| TC03.02 | CN12-FE | IntegridadeDashboardComponent | UC03 | RF072 |
| TC03.03 | CN13-FE | TimelineComponent | UC03 | RF072 |
| TC03.04 | CN14-FE | IntegridadeDashboardComponent | UC03 | RF072 |
| TC03.05 | CN15-FE | LivroMenuComponent | UC03 | RF072 |
| TC04.01 | CN16-FE | CorrecaoWizardComponent | UC04 | RF072 |
| TC04.02 | CN16-FE | CorrecaoWizardComponent | UC04 | RF072 |
| TC04.03 | CN17-FE | CorrecaoWizardComponent | UC04 | RF072 |
| TC04.04 | CN18-FE | AuditoriaListComponent | UC04 | RF072 |
| TC04.05 | CN19-FE | CorrecaoWizardComponent | UC04 | RF072 |
| TC04.06 | CN20-FE | CorrecaoWizardComponent | UC04 | RF072 |
| TC05.01 | CN21-FE | Todos | - | RF072 |

---

## Acessibilidade

### Testes de A11y (Bonus)

| Componente | Validacao WCAG | Nivel |
|------------|----------------|-------|
| UploadPaginaComponent | Labels em formularios | A |
| FolhaCardComponent | Contraste de cores | AA |
| IntegridadeDashboardComponent | Navegacao por teclado | AA |
| CorrecaoWizardComponent | ARIA labels | AA |

---

## Status de Implementacao

### Checklist de Progresso

- [ ] Componentes criados
- [ ] TC01 (Simplex) implementado
- [ ] TC02 (Duplex) implementado
- [ ] TC03 (Integridade) implementado
- [ ] TC04 (Correcao) implementado
- [ ] TC05 (Responsividade) implementado
- [ ] Cobertura >= 75%
- [ ] Mocks criados
- [ ] CI/CD configurado

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
