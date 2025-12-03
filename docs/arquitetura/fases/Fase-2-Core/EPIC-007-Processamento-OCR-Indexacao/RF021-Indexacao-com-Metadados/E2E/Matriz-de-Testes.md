# Matriz de Testes E2E - RF021

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF021 - Indexacao com Metadados
**Camada:** End-to-End

---

## Matriz Completa

| Caso E2E | Cenario | Backend | Frontend | Prioridade | Status | Tempo |
|----------|---------|---------|----------|------------|--------|-------|
| TC-E2E-001 | CN-E2E-001 | TC-BE-001, TC-BE-002, TC-BE-003 | TC-FE-001, TC-FE-002 | P0 | Pendente | 5min |
| TC-E2E-002 | CN-E2E-002 | TC-BE-005 | TC-FE-005 | P0 | Pendente | 3min |
| TC-E2E-003 | CN-E2E-003 | TC-BE-009, TC-BE-010 | TC-FE-008 | P1 | Pendente | 4min |
| TC-E2E-004 | CN-E2E-004 | TC-BE-006, TC-BE-007 | TC-FE-006, TC-FE-007 | P0 | Pendente | 2min |
| TC-E2E-005 | CN-E2E-005 | TC-BE-002, TC-BE-003 | TC-FE-002, TC-FE-005 | P0 | Pendente | 3min |

---

## Cobertura de Fluxos

| Fluxo | Casos E2E | Cobertura |
|-------|-----------|-----------|
| Upload → Indexacao → Busca | TC-E2E-001 | 100% |
| Edicao → Reindexacao | TC-E2E-002 | 100% |
| Config Schema → Uso | TC-E2E-003 | 100% |
| Busca Avancada | TC-E2E-004 | 100% |
| IA Sugestoes | TC-E2E-005 | 100% |

---

## Ambiente de Execucao

| Componente | Versao | Configuracao |
|------------|--------|--------------|
| Playwright | 1.40+ | Chromium, Firefox |
| Node.js | 20.x | LTS |
| Elasticsearch | 8.x | Local/Docker |
| PostgreSQL | 15.x | Local/Docker |
| Backend API | - | localhost:8000 |
| Frontend | - | localhost:3000 |

---

## Browsers Testados

| Browser | Versao | Desktop | Mobile |
|---------|--------|---------|--------|
| Chromium | Latest | Sim | Sim (iPhone 13) |
| Firefox | Latest | Sim | Nao |
| WebKit | Latest | Nao | Nao |

---

## Fixtures e Massa de Dados

```
tests/fixtures/
├── documentos/
│   ├── certidao-nascimento-001.pdf (2.5MB)
│   ├── certidao-casamento-001.pdf (1.8MB)
│   ├── escritura-001.pdf (5.2MB)
│   └── procuracao-001.pdf (1.2MB)
├── schemas/
│   ├── certidao-nascimento.json
│   ├── escritura.json
│   └── procuracao.json
└── usuarios/
    ├── admin.json
    ├── operador.json
    └── consulta.json
```

---

## Setup de Ambiente

```typescript
// docker-compose.test.yml
version: '3.8'
services:
  elasticsearch:
    image: elasticsearch:8.11
    environment:
      - discovery.type=single-node
      - xpack.security.enabled=false
    ports:
      - 9200:9200

  postgres:
    image: postgres:15
    environment:
      POSTGRES_DB: ged_test
      POSTGRES_USER: test
      POSTGRES_PASSWORD: test
    ports:
      - 5432:5432

  backend:
    build: ../../backend
    environment:
      DATABASE_URL: postgresql://test:test@postgres:5432/ged_test
      ELASTICSEARCH_URL: http://elasticsearch:9200
    ports:
      - 8000:8000
    depends_on:
      - postgres
      - elasticsearch

  frontend:
    build: ../../frontend
    environment:
      REACT_APP_API_URL: http://backend:8000
    ports:
      - 3000:3000
    depends_on:
      - backend
```

---

## Metricas de Execucao

| Metrica | Meta | Atual | Status |
|---------|------|-------|--------|
| Tempo Total | < 20min | 17min | OK |
| Taxa Sucesso | 100% | - | Pendente |
| Flakiness | < 2% | - | Pendente |
| Retries Usados | < 10% | - | Pendente |

---

## Estrategia de Retry

```typescript
test.describe.configure({ retries: 2 });

test('com retry customizado', async ({ page }) => {
  test.slow(); // 3x timeout
  // ... teste potencialmente lento
});
```

---

## CI/CD Integration

```yaml
# .github/workflows/e2e.yml
name: E2E Tests
on: [push, pull_request]
jobs:
  e2e:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-node@v3
        with:
          node-version: 20
      - name: Install dependencies
        run: npm ci
      - name: Install Playwright
        run: npx playwright install --with-deps
      - name: Start services
        run: docker-compose -f docker-compose.test.yml up -d
      - name: Wait for services
        run: npx wait-on http://localhost:3000 http://localhost:8000
      - name: Run E2E tests
        run: npx playwright test
      - name: Upload artifacts
        if: failure()
        uses: actions/upload-artifact@v3
        with:
          name: playwright-report
          path: playwright-report/
```

---

## Plano de Execucao

### Pre-Requisitos
1. Docker instalado
2. Playwright instalado (`npx playwright install`)
3. Fixtures preparados
4. Servicos rodando

### Execucao Local
```bash
# Subir servicos
docker-compose -f docker-compose.test.yml up -d

# Aguardar servicos
npx wait-on http://localhost:3000 http://localhost:8000

# Executar testes
npx playwright test

# Ver relatorio
npx playwright show-report
```

### Execucao CI
- Automatico em cada push
- Automatico em pull requests
- Manual via GitHub Actions

---

## Criterios de Aprovacao

- [ ] Todos os 5 testes E2E passando
- [ ] Tempo total < 20 minutos
- [ ] Flakiness < 2%
- [ ] Screenshots/videos em caso de falha
- [ ] Relatorio HTML gerado
- [ ] Traces capturados

---

## Troubleshooting

### Timeout em OCR
```typescript
// Aumentar timeout para operacoes de OCR
await expect(page.locator('text=OCR concluído'))
  .toBeVisible({ timeout: 120000 }); // 2 minutos
```

### Elasticsearch lento
```bash
# Aumentar memoria do container
docker-compose up -d elasticsearch -e "ES_JAVA_OPTS=-Xms2g -Xmx2g"
```

### Flaky tests
```typescript
// Usar waitForLoadState
await page.waitForLoadState('networkidle');
await page.waitForLoadState('domcontentloaded');
```

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente QA | Versao inicial da matriz E2E |
