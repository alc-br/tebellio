# Matriz de Rastreabilidade - RF072 - E2E

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF072 - Validacao de Paginacao
**Camada:** E2E (End-to-End)
**Status:** Planejamento

---

## Visao Geral

### Objetivo
Garantir cobertura completa de testes end-to-end para validacao de paginacao, validando integracao completa frontend-backend.

### Escopo
- Fluxos completos de usuario
- Integracao UI + API + Banco de Dados
- Cenarios de erro e recuperacao
- Performance e responsividade

---

## Matriz Principal: UC x Cenarios x Testes

| Caso de Uso | Cenario E2E | Caso de Teste | Tipo de Teste | Status |
|-------------|-------------|---------------|---------------|--------|
| UC01 - Validar Insercao Simplex | CN01-E2E | TC01.01 | Fluxo Completo | Pendente |
| UC01 - Validar Insercao Simplex | CN02-E2E | TC01.02 | Stress | Pendente |
| UC01 - Validar Insercao Simplex | CN03-E2E | TC01.03 | Validacao Negativa | Pendente |
| UC01 - Validar Insercao Simplex | CN04-E2E | TC01.04 | Fluxo Alternativo | Pendente |
| UC01 - Validar Insercao Simplex | CN05-E2E | TC01.05 | Validacao Negativa | Pendente |
| UC02 - Validar Insercao Duplex | CN06-E2E | TC02.01 | Fluxo Completo | Pendente |
| UC02 - Validar Insercao Duplex | CN07-E2E | TC02.02 | Validacao Negativa | Pendente |
| UC02 - Validar Insercao Duplex | CN08-E2E | TC02.03 | Fluxo Alternativo | Pendente |
| UC02 - Validar Insercao Duplex | CN09-E2E | TC02.04 | Fluxo Completo | Pendente |
| UC03 - Detectar Lacunas | CN11-E2E | TC03.01 | Fluxo Completo | Pendente |
| UC03 - Detectar Lacunas | CN12-E2E | TC03.02 | Interacao UI | Pendente |
| UC03 - Detectar Lacunas | CN13-E2E | TC03.03 | Visualizacao | Pendente |
| UC03 - Detectar Lacunas | CN14-E2E | TC03.04 | Exportacao | Pendente |
| UC04 - Corrigir Sequencia | CN16-E2E | TC04.01 | Fluxo Completo | Pendente |
| UC04 - Corrigir Sequencia | CN19-E2E | TC04.02 | Auditoria | Pendente |
| Performance | CN21-E2E | TC05.01 | Stress Test | Pendente |

**Total:** 16 casos de teste E2E

---

## Cobertura por Caso de Uso

### UC01 - Validar Insercao Simplex

| Cenario | Teste | Cobertura |
|---------|-------|-----------|
| CN01-E2E | TC01.01 | Fluxo basico de upload |
| CN02-E2E | TC01.02 | Upload em volume (10 paginas) |
| CN03-E2E | TC01.03 | Rejeicao de verso |
| CN04-E2E | TC01.04 | Insercao em posicao especifica |
| CN05-E2E | TC01.05 | Bloqueio de duplicidade |

**Total:** 5 testes
**Cobertura:** 100% dos fluxos criticos

---

### UC02 - Validar Insercao Duplex

| Cenario | Teste | Cobertura |
|---------|-------|-----------|
| CN06-E2E | TC02.01 | Fluxo frente + verso |
| CN07-E2E | TC02.02 | Bloqueio verso sem frente |
| CN08-E2E | TC02.03 | Verso em branco |
| CN09-E2E | TC02.04 | Multiplas folhas (5) |

**Total:** 4 testes
**Cobertura:** 100% dos fluxos criticos

---

### UC03 - Detectar Lacunas

| Cenario | Teste | Cobertura |
|---------|-------|-----------|
| CN11-E2E | TC03.01 | Gerar relatorio |
| CN12-E2E | TC03.02 | Filtros de lacunas |
| CN13-E2E | TC03.03 | Timeline visual |
| CN14-E2E | TC03.04 | Exportacao PDF |

**Total:** 4 testes
**Cobertura:** 100% dos fluxos criticos

---

### UC04 - Corrigir Sequencia

| Cenario | Teste | Cobertura |
|---------|-------|-----------|
| CN16-E2E | TC04.01 | Wizard de correcao |
| CN19-E2E | TC04.02 | Historico de auditoria |

**Total:** 2 testes
**Cobertura:** 80% dos fluxos criticos

---

### Performance

| Cenario | Teste | Cobertura |
|---------|-------|-----------|
| CN21-E2E | TC05.01 | Upload de 50 paginas |

**Total:** 1 teste

---

## Cobertura por Regra de Negocio

### RN-072.1: Simplex nao aceita verso

| Teste | Validacao E2E |
|-------|---------------|
| TC01.01 | Campo tipo desabilitado na UI |
| TC01.03 | API rejeita verso com erro 400 |

**Validacao Completa:** UI + Backend

---

### RN-072.2: Duplex exige sequencia frente-verso

| Teste | Validacao E2E |
|-------|---------------|
| TC02.01 | Fluxo correto frente-verso |
| TC02.02 | Bloqueio de verso sem frente |
| TC02.04 | Numeracao automatica correta |

**Validacao Completa:** UI + Backend + Calculo

---

### RN-072.3: Permite verso em branco

| Teste | Validacao E2E |
|-------|---------------|
| TC02.03 | Checkbox funcional + API aceita |

**Validacao Completa:** UI + Backend

---

### RN-072.4: Deteccao e correcao de inconsistencias

| Teste | Validacao E2E |
|-------|---------------|
| TC03.01 | Deteccao de lacunas |
| TC03.02 | Filtros funcionais |
| TC03.03 | Visualizacao timeline |
| TC04.01 | Wizard de correcao |
| TC04.02 | Auditoria registrada |

**Validacao Completa:** UI + Backend + Persistencia

---

## Cobertura por Componente

### Frontend (UI)

| Componente | Testes E2E | Validacao |
|------------|------------|-----------|
| UploadPaginaComponent | TC01.01, TC01.04, TC02.01 | Formularios, validacoes |
| FolhaCardComponent | TC02.01, TC02.03 | Visualizacao estado folha |
| IntegridadeDashboardComponent | TC03.01, TC03.02 | Dashboard, filtros |
| TimelineComponent | TC03.03 | Timeline visual |
| CorrecaoWizardComponent | TC04.01 | Navegacao wizard |
| AuditoriaListComponent | TC04.02 | Listagem auditoria |

**Total Componentes Testados:** 6

---

### Backend (API)

| Endpoint | Testes E2E | Validacao |
|----------|------------|-----------|
| POST /livros/{id}/paginas | TC01.01-TC02.04 | Insercao, validacoes |
| GET /livros/{id}/validar-integridade | TC03.01 | Deteccao lacunas |
| POST /livros/{id}/corrigir-paginacao | TC04.01 | Correcoes |
| GET /livros/{id}/auditoria | TC04.02 | Historico |

**Total Endpoints Testados:** 4

---

### Banco de Dados

| Operacao | Testes E2E | Validacao |
|----------|------------|-----------|
| INSERT paginas | TC01.01, TC02.01 | Dados persistidos |
| UPDATE paginas | TC04.01 | Correcoes aplicadas |
| SELECT com lacunas | TC03.01 | Consultas complexas |
| INSERT auditoria | TC04.02 | Log de mudancas |

**Validacao:** Persistencia e integridade referencial

---

## Cobertura por Tipo de Teste

### Testes de Fluxo Completo (Happy Path)

| Teste | Fluxo |
|-------|-------|
| TC01.01 | Upload Simplex completo |
| TC02.01 | Upload Duplex (folha completa) |
| TC03.01 | Gerar relatorio integridade |
| TC04.01 | Corrigir lacuna via wizard |

**Total:** 4 testes

---

### Testes de Validacao Negativa

| Teste | Validacao |
|-------|-----------|
| TC01.03 | Rejeitar verso em Simplex |
| TC01.05 | Rejeitar duplicidade |
| TC02.02 | Rejeitar verso sem frente |

**Total:** 3 testes

---

### Testes de Fluxos Alternativos

| Teste | Fluxo Alternativo |
|-------|-------------------|
| TC01.04 | Insercao em posicao especifica |
| TC02.03 | Verso em branco |

**Total:** 2 testes

---

### Testes de Stress/Performance

| Teste | Carga |
|-------|-------|
| TC01.02 | 10 paginas sequenciais |
| TC02.04 | 5 folhas duplex (10 paginas) |
| TC05.01 | 50 paginas |

**Total:** 3 testes

---

### Testes de Interacao UI

| Teste | Interacao |
|-------|-----------|
| TC03.02 | Filtros de lacunas |
| TC03.03 | Timeline (click, hover) |
| TC04.01 | Navegacao wizard |

**Total:** 3 testes

---

### Testes de Exportacao/Relatorio

| Teste | Tipo |
|-------|------|
| TC03.04 | Exportar PDF |
| TC04.02 | Historico auditoria |

**Total:** 2 testes

---

## Integracao Frontend-Backend

### Matriz de Integracao

| Funcionalidade | Frontend | Backend | Banco | Teste E2E |
|----------------|----------|---------|-------|-----------|
| Upload Simplex | UploadPaginaComponent | POST /paginas | INSERT Pagina | TC01.01 |
| Upload Duplex | UploadPaginaComponent | POST /paginas | INSERT Pagina | TC02.01 |
| Verso Branco | Checkbox UI | POST /paginas | INSERT Pagina (sem img) | TC02.03 |
| Validar Integridade | IntegridadeDashboard | GET /validar-integridade | SELECT + analise | TC03.01 |
| Corrigir Lacuna | CorrecaoWizard | POST /corrigir-paginacao | INSERT + UPDATE | TC04.01 |
| Auditoria | AuditoriaList | GET /auditoria | SELECT auditoria | TC04.02 |

**Validacao:** Integracao completa em 6 fluxos

---

## Dados de Teste

### Fixtures de Imagens

```javascript
// cypress/fixtures/test-images/
pagina-001.jpg (JPEG, 2MB, 300 DPI)
pagina-002.jpg (JPEG, 2MB, 300 DPI)
...
pagina-050.jpg (JPEG, 2MB, 300 DPI)

folha-01-frente.jpg
folha-01-verso.jpg
...
folha-05-verso.jpg
```

---

### Fixtures de Livros

```javascript
// cypress/fixtures/livros.json
{
  "simplex": {
    "codigo": "A-001-TEST",
    "tipo": "REGISTRO",
    "modo_paginacao": "SIMPLEX"
  },
  "duplex": {
    "codigo": "B-001-TEST",
    "tipo": "REGISTRO",
    "modo_paginacao": "DUPLEX"
  }
}
```

---

### Usuarios de Teste

```javascript
// cypress/fixtures/usuarios.json
{
  "operador": {
    "email": "operador@cartorio.com",
    "senha": "senha123",
    "permissoes": ["VISUALIZAR", "EDITAR"]
  },
  "admin": {
    "email": "admin@cartorio.com",
    "senha": "admin123",
    "permissoes": ["VISUALIZAR", "EDITAR", "CORRIGIR", "AUDITAR"]
  },
  "visualizador": {
    "email": "viewer@cartorio.com",
    "senha": "view123",
    "permissoes": ["VISUALIZAR"]
  }
}
```

---

## Dependencias e Ordem de Execucao

### Dependencias Entre Testes

```
Setup (Before All)
  |
  +-- TC01.01 (Upload basico Simplex)
      |
      +-- TC01.02 (Upload multiplo)
      +-- TC01.04 (Posicao especifica)
          |
          +-- TC03.01 (Deteccao lacunas)
              |
              +-- TC04.01 (Correcao)

  +-- TC02.01 (Upload basico Duplex)
      |
      +-- TC02.04 (Multiplas folhas)
```

---

### Ordem Recomendada

1. **Grupo 1: Uploads Basicos**
   - TC01.01 (Simplex)
   - TC02.01 (Duplex)

2. **Grupo 2: Validacoes Negativas**
   - TC01.03 (Rejeitar verso)
   - TC01.05 (Duplicidade)
   - TC02.02 (Verso sem frente)

3. **Grupo 3: Fluxos Alternativos**
   - TC01.04 (Posicao especifica)
   - TC02.03 (Verso branco)

4. **Grupo 4: Volume**
   - TC01.02 (10 paginas)
   - TC02.04 (5 folhas)

5. **Grupo 5: Integridade**
   - TC03.01 (Relatorio)
   - TC03.02 (Filtros)
   - TC03.03 (Timeline)
   - TC03.04 (PDF)

6. **Grupo 6: Correcoes**
   - TC04.01 (Wizard)
   - TC04.02 (Auditoria)

7. **Grupo 7: Performance**
   - TC05.01 (50 paginas)

---

## Metricas de Qualidade

### Criterios de Aceitacao

| Metrica | Valor Minimo | Valor Alvo |
|---------|--------------|------------|
| Testes Passando | 100% | 100% |
| Tempo Medio por Teste | < 30s | < 20s |
| Tempo Total (suite) | < 10min | < 7min |
| Flakiness Rate | < 5% | < 2% |
| Cobertura de Fluxos Criticos | 100% | 100% |

---

### Tempo de Execucao Estimado

| Teste | Tempo Estimado |
|-------|----------------|
| TC01.01 | 15s |
| TC01.02 | 60s |
| TC01.03 | 10s |
| TC01.04 | 20s |
| TC01.05 | 15s |
| TC02.01 | 25s |
| TC02.02 | 10s |
| TC02.03 | 20s |
| TC02.04 | 90s |
| TC03.01 | 20s |
| TC03.02 | 15s |
| TC03.03 | 15s |
| TC03.04 | 30s |
| TC04.01 | 30s |
| TC04.02 | 15s |
| TC05.01 | 240s |
| **TOTAL** | **~630s (10.5min)** |

---

## Automacao e CI/CD

### Pipeline GitLab CI

```yaml
# .gitlab-ci.yml

e2e:rf072:
  stage: e2e
  image: cypress/browsers:node18.12.0-chrome106-ff106
  services:
    - postgres:14
    - name: backend-app:latest
      alias: api
  variables:
    DATABASE_URL: "postgresql://test:test@postgres:5432/ged_test"
  before_script:
    - npm ci
    - npm run db:migrate
    - npm run db:seed:test
    - npm run start:backend &
    - npm run start:frontend &
    - npx wait-on http://localhost:4200 http://localhost:8000
  script:
    - npx cypress run --spec "cypress/e2e/rf072/**/*.cy.js" --browser chrome
  artifacts:
    when: always
    paths:
      - cypress/videos/
      - cypress/screenshots/
    expire_in: 1 week
  retry: 1
```

---

### Comandos de Execucao

```bash
# Executar todos os testes E2E RF072
npm run test:e2e:rf072

# Equivalente a:
npx cypress run --spec "cypress/e2e/rf072/**/*.cy.js"

# Com interface grafica
npm run test:e2e:open
npx cypress open

# Apenas upload Simplex
npx cypress run --spec "cypress/e2e/rf072/upload-simplex.cy.js"

# Apenas upload Duplex
npx cypress run --spec "cypress/e2e/rf072/upload-duplex.cy.js"

# Apenas integridade
npx cypress run --spec "cypress/e2e/rf072/integridade.cy.js"

# Com video
npx cypress run --spec "cypress/e2e/rf072/**/*.cy.js" --config video=true

# Browser especifico
npx cypress run --browser chrome --spec "cypress/e2e/rf072/**/*.cy.js"
```

---

## Rastreabilidade Reversa

### De Teste E2E para Requisito

| Teste E2E | Cenario | Caso de Uso | Regra | Requisito |
|-----------|---------|-------------|-------|-----------|
| TC01.01 | CN01-E2E | UC01 | RN-072.1 | RF072 |
| TC01.02 | CN02-E2E | UC01 | RN-072.1 | RF072 |
| TC01.03 | CN03-E2E | UC01 | RN-072.1 | RF072 |
| TC01.04 | CN04-E2E | UC01 | RN-072.1 | RF072 |
| TC01.05 | CN05-E2E | UC01 | RN-072.1 | RF072 |
| TC02.01 | CN06-E2E | UC02 | RN-072.2 | RF072 |
| TC02.02 | CN07-E2E | UC02 | RN-072.2 | RF072 |
| TC02.03 | CN08-E2E | UC02 | RN-072.3 | RF072 |
| TC02.04 | CN09-E2E | UC02 | RN-072.2 | RF072 |
| TC03.01 | CN11-E2E | UC03 | RN-072.4 | RF072 |
| TC03.02 | CN12-E2E | UC03 | RN-072.4 | RF072 |
| TC03.03 | CN13-E2E | UC03 | RN-072.4 | RF072 |
| TC03.04 | CN14-E2E | UC03 | RN-072.4 | RF072 |
| TC04.01 | CN16-E2E | UC04 | RN-072.4 | RF072 |
| TC04.02 | CN19-E2E | UC04 | RN-072.4 | RF072 |
| TC05.01 | CN21-E2E | Performance | Todas | RF072 |

---

## Cobertura de Camadas

### Distribuicao de Testes por Camada

```
Frontend (UI):          100% (todos os testes validam UI)
Backend (API):          100% (todos os testes chamam API)
Banco de Dados:         100% (todos os testes persistem dados)
Integracao Completa:    100%
```

---

### Matriz de Validacao por Camada

| Teste | UI | API | DB | Integracao |
|-------|----|-----|----|-----------:|
| TC01.01 | X | X | X | X |
| TC01.02 | X | X | X | X |
| TC01.03 | X | X | - | X |
| TC01.04 | X | X | X | X |
| TC01.05 | X | X | - | X |
| TC02.01 | X | X | X | X |
| TC02.02 | X | X | - | X |
| TC02.03 | X | X | X | X |
| TC02.04 | X | X | X | X |
| TC03.01 | X | X | X | X |
| TC03.02 | X | X | X | X |
| TC03.03 | X | X | X | X |
| TC03.04 | X | X | X | X |
| TC04.01 | X | X | X | X |
| TC04.02 | X | X | X | X |
| TC05.01 | X | X | X | X |

---

## Status de Implementacao

### Checklist de Progresso

- [ ] Ambiente Cypress configurado
- [ ] Fixtures criadas
- [ ] Commands customizados implementados
- [ ] TC01 (Simplex) implementado
- [ ] TC02 (Duplex) implementado
- [ ] TC03 (Integridade) implementado
- [ ] TC04 (Correcao) implementado
- [ ] TC05 (Performance) implementado
- [ ] CI/CD configurado
- [ ] Testes passando 100%

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
