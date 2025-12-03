# Casos de Teste E2E - RF021

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF021 - Indexacao com Metadados
**Framework:** Playwright

---

## TC-E2E-001: Fluxo Completo de Indexacao

```typescript
test('deve completar fluxo: upload → ocr → indexacao → busca', async ({ page }) => {
  // Login
  await page.goto('/login');
  await page.fill('[name="email"]', 'operador@cartorio.com');
  await page.fill('[name="password"]', 'senha123');
  await page.click('button[type="submit"]');
  await expect(page).toHaveURL('/dashboard');

  // Upload
  await page.click('text=Upload de Documentos');
  const fileInput = await page.locator('input[type="file"]');
  await fileInput.setInputFiles('tests/fixtures/certidao-nascimento-001.pdf');
  await page.click('button:has-text("Processar")');

  // Aguardar OCR
  await expect(page.locator('text=OCR concluído')).toBeVisible({ timeout: 60000 });

  // Visualizar metadados sugeridos
  await expect(page.locator('[data-testid="nome_registrado"]')).toHaveValue('Joao da Silva Santos');
  await expect(page.locator('[data-testid="badge-confianca"]')).toHaveText(/9[0-9]%/);

  // Confirmar e salvar
  await page.click('button:has-text("Confirmar Todos")');
  await page.click('button:has-text("Salvar e Indexar")');
  await expect(page.locator('text=Documento indexado com sucesso')).toBeVisible();

  // Buscar
  await page.click('text=Busca');
  await page.fill('[name="query"]', 'Joao Silva');
  await page.click('button:has-text("Buscar")');

  // Verificar resultado
  await expect(page.locator('[data-testid="resultado-busca"]').first()).toContainText('Joao da Silva Santos');
  await expect(page.locator('mark')).toContainText('Joao');
});
```

---

## TC-E2E-002: Edicao e Reindexacao

```typescript
test('deve editar metadados e reindexar automaticamente', async ({ page }) => {
  await page.goto('/documentos/uuid-test-001');

  // Editar
  await page.click('button:has-text("Editar Metadados")');
  await page.fill('[name="nome_pai"]', 'Jose Santos Silva Completo');
  await page.click('button:has-text("Salvar")');

  // Aguardar reindexacao
  await expect(page.locator('text=Metadados atualizados')).toBeVisible();
  await page.waitForTimeout(3000); // Aguardar reindexacao

  // Buscar novo valor
  await page.goto('/busca');
  await page.fill('[name="query"]', 'Jose Santos Silva Completo');
  await page.click('button:has-text("Buscar")');

  await expect(page.locator('[data-testid="resultado-busca"]')).toContainText('Jose Santos Silva Completo');
});
```

---

## TC-E2E-003: Schema Customizado

```typescript
test('admin deve configurar schema e usuario usar', async ({ page, context }) => {
  // Admin: Configurar schema
  await page.goto('/login');
  await page.fill('[name="email"]', 'admin@cartorio.com');
  await page.fill('[name="password"]', 'admin123');
  await page.click('button[type="submit"]');

  await page.goto('/config/schemas');
  await page.selectOption('[name="tipo"]', 'CERTIDAO_NASCIMENTO');
  await page.click('button:has-text("Adicionar Campo")');
  await page.fill('[name="campo_nome"]', 'numero_dnv');
  await page.fill('[name="campo_label"]', 'Número DNV');
  await page.check('[name="obrigatorio"]');
  await page.click('button:has-text("Salvar")');
  await expect(page.locator('text=Schema atualizado')).toBeVisible();

  // Usuario: Usar schema
  const userPage = await context.newPage();
  await userPage.goto('/login');
  await userPage.fill('[name="email"]', 'operador@cartorio.com');
  await userPage.fill('[name="password"]', 'senha123');
  await userPage.click('button[type="submit"]');

  await userPage.goto('/indexacao/novo');
  await userPage.selectOption('[name="tipo"]', 'CERTIDAO_NASCIMENTO');

  // Verificar campo customizado
  await expect(userPage.locator('label:has-text("Número DNV *")')).toBeVisible();

  // Tentar salvar sem preencher
  await userPage.click('button:has-text("Salvar")');
  await expect(userPage.locator('text=Campo obrigatório')).toBeVisible();

  // Preencher e salvar
  await userPage.fill('[name="numero_dnv"]', '123456789');
  await userPage.click('button:has-text("Salvar")');
  await expect(userPage.locator('text=Salvo com sucesso')).toBeVisible();
});
```

---

## TC-E2E-004: Busca com Filtros Multiplos

```typescript
test('deve buscar com filtros combinados', async ({ page }) => {
  await page.goto('/busca-avancada');

  // Aplicar filtros
  await page.selectOption('[name="tipo"]', 'CERTIDAO_NASCIMENTO');
  await page.fill('[name="data_inicio"]', '2025-01-01');
  await page.fill('[name="data_fim"]', '2025-12-31');
  await page.fill('[name="local"]', 'Sao Paulo');
  await page.fill('[name="query"]', 'Silva');

  await page.click('button:has-text("Buscar")');

  // Verificar URL com parametros
  expect(page.url()).toContain('tipo=CERTIDAO_NASCIMENTO');
  expect(page.url()).toContain('data_inicio=2025-01-01');

  // Verificar resultados
  const resultados = page.locator('[data-testid="resultado-busca"]');
  await expect(resultados).toHaveCount(expect.any(Number));

  // Verificar filtros aplicados
  const primeiroResultado = resultados.first();
  await expect(primeiroResultado).toContainText('Certidao');
  await expect(primeiroResultado).toContainText('Sao Paulo');
});
```

---

## TC-E2E-005: Sugestoes IA

```typescript
test('deve aceitar/rejeitar sugestoes da IA', async ({ page }) => {
  await page.goto('/indexacao/uuid-test-ocr-completed');

  // Verificar sugestoes
  const nomeField = page.locator('[data-testid="nome_registrado"]');
  await expect(nomeField).toHaveAttribute('data-ia-suggested', 'true');
  await expect(page.locator('[data-testid="badge-ia"]')).toBeVisible();

  // Confianca alta: aceitar
  const badgeAlta = page.locator('[data-testid="confianca-95"]');
  await expect(badgeAlta).toHaveClass(/badge-success/);
  await page.click('[data-testid="btn-confirmar-nome"]');
  await expect(page.locator('[data-testid="nome-confirmado"]')).toBeVisible();

  // Confianca baixa: editar
  const nomePaiField = page.locator('[data-testid="nome_pai"]');
  await expect(page.locator('[data-testid="confianca-72"]')).toHaveClass(/badge-warning/);
  await nomePaiField.fill('Jose Santos Silva Completo');
  await expect(page.locator('[data-testid="editado-manual"]')).toBeVisible();

  // Salvar
  await page.click('button:has-text("Salvar")');
  await expect(page.locator('text=Metadados salvos')).toBeVisible();

  // Verificar log de feedback IA
  const response = await page.waitForResponse(req =>
    req.url().includes('/api/v1/ia/feedback') && req.method() === 'POST'
  );
  expect(response.status()).toBe(201);
});
```

---

## Helpers de Teste

```typescript
// tests/helpers/auth.ts
export async function loginAs(page: Page, role: 'admin' | 'operador' | 'consulta') {
  const credentials = {
    admin: { email: 'admin@cartorio.com', password: 'admin123' },
    operador: { email: 'operador@cartorio.com', password: 'senha123' },
    consulta: { email: 'consulta@cartorio.com', password: 'senha123' }
  };

  await page.goto('/login');
  await page.fill('[name="email"]', credentials[role].email);
  await page.fill('[name="password"]', credentials[role].password);
  await page.click('button[type="submit"]');
  await page.waitForURL('/dashboard');
}

// tests/helpers/documents.ts
export async function uploadDocument(page: Page, filename: string) {
  await page.goto('/upload');
  const fileInput = page.locator('input[type="file"]');
  await fileInput.setInputFiles(`tests/fixtures/${filename}`);
  await page.click('button:has-text("Processar")');
  await page.waitForSelector('text=OCR concluído', { timeout: 60000 });
}

// tests/helpers/search.ts
export async function searchDocuments(page: Page, query: string) {
  await page.goto('/busca');
  await page.fill('[name="query"]', query);
  await page.click('button:has-text("Buscar")');
  await page.waitForSelector('[data-testid="resultado-busca"]');
}
```

---

## Setup e Teardown

```typescript
// tests/setup/global-setup.ts
export default async function globalSetup() {
  // Seed database
  await seedDatabase();

  // Start services
  await startElasticsearch();
  await startBackend();
  await startFrontend();
}

// tests/setup/global-teardown.ts
export default async function globalTeardown() {
  // Cleanup
  await cleanupDatabase();
  await stopServices();
}
```

---

## Matriz de Rastreabilidade E2E

| Caso E2E | Cenario E2E | Backend | Frontend | Tempo |
|----------|-------------|---------|----------|-------|
| TC-E2E-001 | CN-E2E-001 | TC-BE-001, TC-BE-002 | TC-FE-001, TC-FE-002 | 5min |
| TC-E2E-002 | CN-E2E-002 | TC-BE-005 | TC-FE-005 | 3min |
| TC-E2E-003 | CN-E2E-003 | TC-BE-009 | TC-FE-008 | 4min |
| TC-E2E-004 | CN-E2E-004 | TC-BE-006, TC-BE-007 | TC-FE-006, TC-FE-007 | 2min |
| TC-E2E-005 | CN-E2E-005 | TC-BE-002, TC-BE-003 | TC-FE-002, TC-FE-005 | 3min |

**Total:** 17 minutos

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente QA | Versao inicial dos casos E2E |
