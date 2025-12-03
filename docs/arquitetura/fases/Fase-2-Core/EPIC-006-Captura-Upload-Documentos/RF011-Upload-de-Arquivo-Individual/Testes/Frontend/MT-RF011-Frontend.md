# Matriz de Rastreabilidade Frontend - RF011

**RF:** RF011 - Upload de Arquivo Individual
**Camada:** Frontend
**Framework:** Angular
**Data:** 2025-12-01
**Versao:** 1.0

---

## Visao Geral

Esta matriz rastreia a cobertura de testes frontend, relacionando casos de uso, cenarios de teste, casos de teste e componentes/servicos implementados.

---

## Legenda

### Prioridade
- **CRITICA:** Funcionalidade essencial, bloqueante
- **ALTA:** Funcionalidade importante, impacta UX
- **MEDIA:** Funcionalidade relevante, melhorias
- **BAIXA:** Funcionalidade complementar, nice-to-have

### Status
- **PASS:** Teste aprovado
- **FAIL:** Teste reprovado
- **SKIP:** Teste ignorado
- **PENDING:** Aguardando implementacao

### Cobertura
- **FULL:** Cobertura completa (100%)
- **PARTIAL:** Cobertura parcial (50-99%)
- **MINIMAL:** Cobertura minima (< 50%)
- **NONE:** Sem cobertura

---

## Matriz Principal

| UC | Cenario | Caso de Teste | Componente/Servico | Prioridade | Status | Cobertura |
|----|---------|---------------|-------------------|------------|--------|-----------|
| UC01 | CN01 | TC-RF011-F01 | UploadComponent | Alta | PENDING | NONE |
| UC01-FA01 | CN02 | TC-RF011-F02 | UploadComponent | Alta | PENDING | NONE |
| UC01-EX01 | CN03 | TC-RF011-F03 | UploadComponent | Alta | PENDING | NONE |
| UC01-EX02 | CN04 | TC-RF011-F04 | UploadComponent | Alta | PENDING | NONE |
| UC01 | CN05 | TC-RF011-F05 | UploadComponent | Alta | PENDING | NONE |
| UC01 | CN06 | TC-RF011-F06 | ProgressBarComponent | Critica | PENDING | NONE |
| UC01-FA03 | CN07 | TC-RF011-F06 | ProgressBarComponent | Media | PENDING | NONE |
| UC01 | CN08 | TC-RF011-F07 | UploadComponent | Alta | PENDING | NONE |
| UC01-EX03 | CN09 | TC-RF011-F08 | UploadComponent | Alta | PENDING | NONE |
| UC01 | CN10 | TC-RF011-F09 | FilePreviewComponent | Media | PENDING | NONE |
| UC01 | CN11 | TC-RF011-F10 | FilePreviewComponent | Media | PENDING | NONE |
| UC01-EX01 | CN12 | TC-RF011-F11 | FileValidatorService | Alta | PENDING | NONE |
| UC01-EX02 | CN13 | TC-RF011-F12 | FileValidatorService | Alta | PENDING | NONE |
| UC01 | CN14 | TC-RF011-F13 | UploadComponent | Media | PENDING | NONE |
| UC01 | CN15 | TC-RF011-F13 | UploadComponent | Media | PENDING | NONE |
| UC05 | CN16 | TC-RF011-F14 | UploadComponent | Alta | PENDING | NONE |
| UC04 | CN17 | TC-RF011-F15 | FileReplaceComponent | Media | PENDING | NONE |
| UC01 | CN18 | TC-RF011-F16 | UploadComponent | Media | PENDING | NONE |
| UC01 | CN19 | TC-RF011-F01 | UploadComponent | Baixa | PENDING | NONE |
| UC01 | CN20 | TC-RF011-F17 | UploadComponent | Media | PENDING | NONE |
| - | - | TC-RF011-F18 | FileUploadService | Alta | PENDING | NONE |
| - | - | TC-RF011-F19 | FileUploadService | Alta | PENDING | NONE |
| - | - | TC-RF011-F20 | FileSizePipe | Baixa | PENDING | NONE |

---

## Cobertura por Caso de Uso

| Caso de Uso | Cenarios | Testes | Prioridade | Cobertura |
|-------------|----------|--------|------------|-----------|
| UC01 - Fazer Upload de Arquivo | 15 | 17 | Critica | NONE |
| UC02 - Validar Arquivo Enviado | 0 | 2 | Alta | NONE |
| UC03 - Processar Arquivo | 0 | 0 | Media | NONE |
| UC04 - Substituir Arquivo | 1 | 1 | Media | NONE |
| UC05 - Cancelar Upload | 1 | 1 | Alta | NONE |

### Observacoes
- UC02 e UC03 sao processos backend, frontend apenas consome API
- Frontend testa validacoes iniciais e feedback visual

---

## Cobertura por Componente/Servico

### Componentes

| Componente | Responsabilidade | Testes | Cobertura | Status |
|------------|------------------|--------|-----------|--------|
| UploadComponent | Gerenciar upload, drag-drop, validacoes | 14 | NONE | PENDING |
| ProgressBarComponent | Exibir progresso de upload | 2 | NONE | PENDING |
| FilePreviewComponent | Gerar e exibir preview de arquivos | 2 | NONE | PENDING |
| FileReplaceComponent | Modal de substituicao de arquivo | 1 | NONE | PENDING |

### Servicos

| Servico | Responsabilidade | Testes | Cobertura | Status |
|---------|------------------|--------|-----------|--------|
| FileUploadService | Comunicacao HTTP para upload | 2 | NONE | PENDING |
| FileValidatorService | Validacao cliente de formato/tamanho | 2 | NONE | PENDING |

### Pipes

| Pipe | Responsabilidade | Testes | Cobertura | Status |
|------|------------------|--------|-----------|--------|
| FileSizePipe | Formatar bytes em unidades legiveis | 1 | NONE | PENDING |

---

## Cobertura por Funcionalidade

| Funcionalidade | Cenarios | Testes | Prioridade | Cobertura |
|----------------|----------|--------|------------|-----------|
| Drag and Drop | 4 | 4 | Alta | NONE |
| Selecao de Arquivo | 2 | 2 | Alta | NONE |
| Validacao de Formato | 2 | 2 | Alta | NONE |
| Validacao de Tamanho | 2 | 2 | Alta | NONE |
| Barra de Progresso | 2 | 2 | Critica | NONE |
| Feedback Visual | 2 | 2 | Alta | NONE |
| Preview de Arquivo | 2 | 2 | Media | NONE |
| Cancelamento | 1 | 1 | Alta | NONE |
| Substituicao | 1 | 1 | Media | NONE |
| Responsividade | 1 | 1 | Media | NONE |
| Loading State | 1 | 1 | Media | NONE |
| Integracao HTTP | 2 | 2 | Alta | NONE |

---

## Cobertura por Regra de Negocio

| Regra | Descricao | Cenarios | Testes | Validacao |
|-------|-----------|----------|--------|-----------|
| RN-011.1 | Formatos aceitos: PDF, TIFF, JPG, PNG | CN03, CN12 | TC-F03, TC-F11 | Frontend |
| RN-011.2 | Tamanho maximo: 50MB | CN04, CN13 | TC-F04, TC-F12 | Frontend |
| RN-011.3 | Validacao de integridade | - | - | Backend |
| RN-011.4 | Armazenamento seguro | - | - | Backend |

### Observacoes
- RN-011.1 e RN-011.2: Validacao inicial no frontend, validacao definitiva no backend
- RN-011.3 e RN-011.4: Exclusivamente backend

---

## Cobertura por Fluxo Alternativo

| UC | Fluxo Alternativo | Cenarios | Testes | Cobertura |
|----|-------------------|----------|--------|-----------|
| UC01 | FA01 - Drag and Drop | CN02 | TC-F02 | NONE |
| UC01 | FA02 - Upload via Camera | - | - | NONE |
| UC01 | FA03 - Upload de Scanner | - | - | NONE |
| UC02 | FA01 - Validacao com Alertas | - | - | NONE |
| UC03 | FA01 - Processamento Assincrono | - | - | NONE |
| UC04 | FA01 - Manter Ambas Versoes | - | - | NONE |
| UC05 | FA01 - Cancelar na Fila | - | - | NONE |

### Observacoes
- FA02 e FA03 requerem hardware especifico (camera, scanner)
- Demais fluxos alternativos sao processos backend

---

## Cobertura por Excecao

| UC | Excecao | Cenarios | Testes | Cobertura |
|----|---------|----------|--------|-----------|
| UC01 | EX01 - Formato Invalido | CN03, CN12 | TC-F03, TC-F11 | NONE |
| UC01 | EX02 - Arquivo Muito Grande | CN04, CN13 | TC-F04, TC-F12 | NONE |
| UC01 | EX03 - Falha na Conexao | CN09 | TC-F08, TC-F19 | NONE |
| UC02 | EX01 - Arquivo Corrompido | - | - | Backend |
| UC02 | EX02 - Virus Detectado | - | - | Backend |
| UC03 | EX01 - Falha no Storage | - | - | Backend |
| UC04 | EX01 - Documento Bloqueado | - | - | Backend |
| UC05 | EX01 - Upload Ja Concluido | - | - | NONE |

### Observacoes
- Frontend testa apenas excecoes de validacao inicial e comunicacao
- Excecoes de processamento sao backend

---

## Cobertura por Tecnologia

### Angular Components

| Tipo | Quantidade | Testes | Cobertura Esperada |
|------|------------|--------|--------------------|
| Smart Components | 2 | 15 | >= 90% |
| Dumb Components | 2 | 4 | >= 85% |
| Total | 4 | 19 | >= 88% |

### Angular Services

| Tipo | Quantidade | Testes | Cobertura Esperada |
|------|------------|--------|--------------------|
| HTTP Services | 1 | 2 | >= 95% |
| Utility Services | 1 | 2 | >= 90% |
| Total | 2 | 4 | >= 92% |

### Angular Pipes

| Tipo | Quantidade | Testes | Cobertura Esperada |
|------|------------|--------|--------------------|
| Transform Pipes | 1 | 1 | >= 100% |
| Total | 1 | 1 | >= 100% |

---

## Distribuicao de Prioridades

| Prioridade | Cenarios | Testes | Percentual |
|------------|----------|--------|------------|
| Critica | 1 | 2 | 10% |
| Alta | 12 | 13 | 65% |
| Media | 6 | 7 | 35% |
| Baixa | 1 | 1 | 5% |

### Analise
- 75% dos testes sao criticos ou alta prioridade
- Cobertura adequada para funcionalidades essenciais
- Testes de baixa prioridade podem ser implementados depois

---

## Dependencias de Testes

### Ordem de Implementacao Sugerida

#### Fase 1 - Fundacao (Critica/Alta)
```
1. TC-RF011-F11 - FileValidatorService (formato)
2. TC-RF011-F12 - FileValidatorService (tamanho)
3. TC-RF011-F01 - UploadComponent (renderizacao)
4. TC-RF011-F18 - FileUploadService (integracao)
```

#### Fase 2 - Core Features (Alta)
```
5. TC-RF011-F02 - Drag and drop valido
6. TC-RF011-F03 - Formato invalido
7. TC-RF011-F04 - Arquivo grande
8. TC-RF011-F05 - Selecao via botao
9. TC-RF011-F06 - Barra de progresso
```

#### Fase 3 - Feedback (Alta/Media)
```
10. TC-RF011-F07 - Feedback sucesso
11. TC-RF011-F08 - Feedback erro
12. TC-RF011-F19 - Tratamento erro HTTP
13. TC-RF011-F14 - Cancelar upload
```

#### Fase 4 - Complementos (Media)
```
14. TC-RF011-F09 - Preview PDF
15. TC-RF011-F10 - Preview imagem
16. TC-RF011-F13 - Estados botao
17. TC-RF011-F17 - Loading state
18. TC-RF011-F15 - Substituir arquivo
19. TC-RF011-F16 - Responsividade
```

#### Fase 5 - Utilidades (Baixa)
```
20. TC-RF011-F20 - Formatacao tamanho
```

---

## Metricas de Qualidade por Componente

### UploadComponent

| Metrica | Alvo | Atual | Status |
|---------|------|-------|--------|
| Cobertura de Linhas | >= 90% | 0% | PENDING |
| Cobertura de Branches | >= 85% | 0% | PENDING |
| Cobertura de Funcoes | >= 90% | 0% | PENDING |
| Complexidade Ciclomatica | <= 10 | - | PENDING |
| Testes Unitarios | 14 | 0 | PENDING |

### ProgressBarComponent

| Metrica | Alvo | Atual | Status |
|---------|------|-------|--------|
| Cobertura de Linhas | >= 95% | 0% | PENDING |
| Cobertura de Branches | >= 90% | 0% | PENDING |
| Cobertura de Funcoes | >= 95% | 0% | PENDING |
| Complexidade Ciclomatica | <= 5 | - | PENDING |
| Testes Unitarios | 2 | 0 | PENDING |

### FilePreviewComponent

| Metrica | Alvo | Atual | Status |
|---------|------|-------|--------|
| Cobertura de Linhas | >= 85% | 0% | PENDING |
| Cobertura de Branches | >= 80% | 0% | PENDING |
| Cobertura de Funcoes | >= 85% | 0% | PENDING |
| Complexidade Ciclomatica | <= 8 | - | PENDING |
| Testes Unitarios | 2 | 0 | PENDING |

### FileReplaceComponent

| Metrica | Alvo | Atual | Status |
|---------|------|-------|--------|
| Cobertura de Linhas | >= 85% | 0% | PENDING |
| Cobertura de Branches | >= 80% | 0% | PENDING |
| Cobertura de Funcoes | >= 85% | 0% | PENDING |
| Complexidade Ciclomatica | <= 6 | - | PENDING |
| Testes Unitarios | 1 | 0 | PENDING |

### FileUploadService

| Metrica | Alvo | Atual | Status |
|---------|------|-------|--------|
| Cobertura de Linhas | >= 95% | 0% | PENDING |
| Cobertura de Branches | >= 90% | 0% | PENDING |
| Cobertura de Funcoes | >= 95% | 0% | PENDING |
| Complexidade Ciclomatica | <= 7 | - | PENDING |
| Testes Unitarios | 2 | 0 | PENDING |

### FileValidatorService

| Metrica | Alvo | Atual | Status |
|---------|------|-------|--------|
| Cobertura de Linhas | >= 95% | 0% | PENDING |
| Cobertura de Branches | >= 95% | 0% | PENDING |
| Cobertura de Funcoes | >= 95% | 0% | PENDING |
| Complexidade Ciclomatica | <= 5 | - | PENDING |
| Testes Unitarios | 2 | 0 | PENDING |

### FileSizePipe

| Metrica | Alvo | Atual | Status |
|---------|------|-------|--------|
| Cobertura de Linhas | >= 100% | 0% | PENDING |
| Cobertura de Branches | >= 100% | 0% | PENDING |
| Cobertura de Funcoes | >= 100% | 0% | PENDING |
| Complexidade Ciclomatica | <= 3 | - | PENDING |
| Testes Unitarios | 1 | 0 | PENDING |

---

## Metricas Globais do Projeto

| Metrica | Alvo | Atual | Status |
|---------|------|-------|--------|
| Total de Testes | 20 | 0 | PENDING |
| Testes Passando | 100% | 0% | PENDING |
| Cobertura Geral | >= 90% | 0% | PENDING |
| Tempo de Execucao | < 30s | - | PENDING |
| Sem Warnings | 0 | - | PENDING |
| Sem Erros Console | 0 | - | PENDING |

---

## Gaps de Cobertura

### Funcionalidades Nao Testadas (Frontend)

| Funcionalidade | Motivo | Acao Recomendada |
|----------------|--------|------------------|
| Upload via Camera | Requer hardware especifico | Teste manual em dispositivo |
| Upload de Scanner | Requer scanner TWAIN | Teste manual com scanner |
| Validacao com Alertas | Backend process | Mockar API response |
| Processamento Assincrono | Backend process | Mockar API response |
| Arquivo Corrompido | Backend validation | Mockar API response |
| Virus Detectado | Backend validation | Mockar API response |

### Cenarios Faltantes

| Cenario | Descricao | Prioridade | Acao |
|---------|-----------|------------|------|
| CN21 | Upload pausado e retomado | Media | Adicionar teste |
| CN22 | Multiplos formatos simultaneos | Baixa | Adicionar teste |
| CN23 | Upload em rede lenta | Media | Adicionar teste |
| CN24 | Timeout de conexao | Media | Adicionar teste |

---

## Integracao com Backend

### Endpoints Utilizados

| Endpoint | Metodo | Mockado | Testado | Status |
|----------|--------|---------|---------|--------|
| /api/files/upload | POST | Sim | TC-F18 | PENDING |
| /api/files/{id}/replace | PUT | Sim | TC-F15 | PENDING |
| /api/files/{id}/cancel | DELETE | Sim | TC-F14 | PENDING |
| /api/files/{id}/validate | POST | Sim | TC-F11, TC-F12 | PENDING |

### Contratos de API

| Contrato | Versao | Documentacao | Mockado |
|----------|--------|--------------|---------|
| Upload File Request | v1 | OpenAPI 3.0 | Sim |
| Upload File Response | v1 | OpenAPI 3.0 | Sim |
| Error Response | v1 | OpenAPI 3.0 | Sim |
| Progress Event | v1 | OpenAPI 3.0 | Sim |

---

## Automacao de Testes

### Ferramentas

| Ferramenta | Versao | Proposito |
|------------|--------|-----------|
| Jasmine | 5.0.0 | Framework de teste |
| Karma | 6.4.0 | Test runner |
| Istanbul | 0.4.5 | Cobertura de codigo |
| Chrome Headless | Latest | Browser para CI/CD |

### Pipeline CI/CD

```yaml
# .github/workflows/frontend-tests.yml
name: Frontend Tests - RF011

on:
  push:
    branches: [main, develop]
    paths:
      - 'frontend/src/app/features/upload/**'
  pull_request:
    branches: [main, develop]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-node@v3
        with:
          node-version: '18'
      - run: npm ci
      - run: npm run test:upload -- --coverage --watch=false
      - uses: codecov/codecov-action@v3
        with:
          files: ./coverage/lcov.info
          flags: frontend-upload
```

---

## Relatorios de Teste

### Formato de Relatorio

```typescript
interface TestReport {
  suite: string;
  totalTests: number;
  passed: number;
  failed: number;
  skipped: number;
  coverage: {
    lines: number;
    branches: number;
    functions: number;
    statements: number;
  };
  duration: number; // ms
  timestamp: string;
}
```

### Exemplo de Relatorio

```json
{
  "suite": "RF011 - Upload Component",
  "totalTests": 20,
  "passed": 20,
  "failed": 0,
  "skipped": 0,
  "coverage": {
    "lines": 92.5,
    "branches": 88.3,
    "functions": 95.0,
    "statements": 91.8
  },
  "duration": 2847,
  "timestamp": "2025-12-01T10:30:00Z"
}
```

---

## Checklist de Implementacao

### Pre-Implementacao
- [ ] Ambiente de desenvolvimento configurado
- [ ] Dependencias instaladas (Angular, Jasmine, Karma)
- [ ] Estrutura de pastas criada
- [ ] Mocks e fixtures preparados
- [ ] Karma configurado

### Durante Implementacao
- [ ] Implementar FileValidatorService
- [ ] Implementar FileUploadService
- [ ] Implementar FileSizePipe
- [ ] Implementar UploadComponent
- [ ] Implementar ProgressBarComponent
- [ ] Implementar FilePreviewComponent
- [ ] Implementar FileReplaceComponent

### Testes
- [ ] Executar todos os testes (20/20)
- [ ] Atingir cobertura >= 90%
- [ ] Corrigir warnings
- [ ] Validar em Chrome
- [ ] Validar em Firefox
- [ ] Validar em Safari

### Pos-Implementacao
- [ ] Code review aprovado
- [ ] Documentacao atualizada
- [ ] Relatorio de testes gerado
- [ ] Metricas registradas
- [ ] Deploy em ambiente de testes

---

## Observacoes Importantes

### Limitacoes do Frontend Testing

1. **Validacoes Definitivas:** Frontend faz validacoes iniciais, backend e a fonte da verdade
2. **Mocks de API:** Todos os endpoints sao mockados nos testes unitarios
3. **Hardware Especifico:** Camera e scanner requerem testes manuais
4. **Processamento:** Upload, validacao e armazenamento completo sao backend

### Boas Praticas

1. **Isolar Testes:** Cada teste deve ser independente
2. **Mockar Dependencias:** Servicos e HTTP devem ser mockados
3. **Testar Comportamento:** Nao implementacao
4. **Usar Fixtures:** Dados de teste consistentes
5. **Limpar Estado:** Sempre limpar apos cada teste

### Performance

1. **Paralelizacao:** Executar testes em paralelo quando possivel
2. **Mocks Leves:** Evitar mocks complexos
3. **Timeout:** Definir timeout adequado (5s padrao)
4. **Cache:** Utilizar cache do Karma

---

## Proximos Passos

### Fase Atual: Planejamento
1. Revisar matriz de rastreabilidade
2. Validar cenarios de teste
3. Aprovar casos de teste

### Proxima Fase: Implementacao
1. Implementar servicos base
2. Implementar componentes
3. Implementar testes unitarios
4. Executar suite de testes
5. Gerar relatorio de cobertura

### Futuro: Melhorias
1. Adicionar testes E2E com Cypress
2. Implementar testes de acessibilidade
3. Adicionar testes de performance visual
4. Integrar com Storybook para testes visuais

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial da matriz de rastreabilidade frontend |
