# Casos de Teste E2E - RF016

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF016 - Controle de Paginacao (Frente/Verso)
**CN Relacionado:** CN-RF016-E2E
**MT Relacionado:** MT-RF016-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Happy Path | 6 | TC-E2E-01 a TC-E2E-06 |
| Fluxos Criticos | 4 | TC-E2E-07 a TC-E2E-10 |
| Integracao | 3 | TC-E2E-11 a TC-E2E-13 |
| Seguranca | 2 | TC-E2E-14 a TC-E2E-15 |
| **TOTAL** | **15** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 15 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Principio E2E

> **Ambiente REAL (ou staging). Sem mocks.**
> Frontend + Backend + Banco integrados.

---

## Testes Happy Path

### TC-E2E-01 - Criar livro DUPLEX e adicionar primeira pagina FRENTE

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-01 |
| **Cenario** | CN-E2E-01 |
| **Massa** | MT-E2E-USER-01, MT-E2E-IMG-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Framework** | Playwright |
| **Status** | Pendente |

#### Pre-condicoes
- Ambiente de teste configurado
- Usuario MT-E2E-USER-01 cadastrado
- Banco de dados limpo

#### Passos de Execucao (Playwright)

```typescript
import { test, expect } from '@playwright/test';

test('Criar livro DUPLEX e adicionar FRENTE', async ({ page }) => {
  // 1. Login
  await page.goto('/login');
  await page.fill('[name="email"]', 'admin@cartorio-teste.com.br');
  await page.fill('[name="password"]', 'Admin@123');
  await page.click('button[type="submit"]');

  // 2. Criar livro
  await page.click('text=Livros');
  await page.click('text=Novo Livro');
  await page.fill('[name="numero"]', '1');
  await page.selectOption('[name="tipo"]', 'NOTAS');
  await page.click('[value="DUPLEX"]');
  await page.click('button:has-text("Salvar")');

  // 3. Adicionar pagina FRENTE
  await expect(page.locator('text=Livro 1')).toBeVisible();
  await page.click('text=Adicionar Pagina');

  await page.fill('[name="folha"]', '1');
  await page.click('[value="FRENTE"]');
  await page.setInputFiles('[name="arquivo"]', 'tests/fixtures/pagina-frente.jpg');

  // Verificar calculo
  await expect(page.locator('text=Sera a pagina 1')).toBeVisible();

  await page.click('button:has-text("Enviar")');

  // Verificacao
  await expect(page.locator('text=Pagina adicionada')).toBeVisible();
  await expect(page.locator('text=Folha 1')).toBeVisible();
  await expect(page.locator('text=FRENTE - Pag 1')).toBeVisible();
});
```

#### Criterios de Aprovacao
- [ ] Livro criado com modo DUPLEX
- [ ] Pagina FRENTE adicionada
- [ ] Calculo de numero correto (1)
- [ ] Grid exibe corretamente

---

### TC-E2E-02 - Adicionar VERSO na mesma folha

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-02 |
| **Cenario** | CN-E2E-02 |
| **Massa** | MT-E2E-LIVRO-01 (com frente), MT-E2E-IMG-02 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos (Playwright)

```typescript
test('Adicionar VERSO na folha 1', async ({ page }) => {
  // Pre-condicao: livro com folha 1 FRENTE cadastrada
  await page.goto('/livros/livro-1/paginas');

  await page.click('text=Adicionar Pagina');
  await page.fill('[name="folha"]', '1');
  await page.click('[value="VERSO"]');
  await page.setInputFiles('[name="arquivo"]', 'tests/fixtures/pagina-verso.jpg');

  await expect(page.locator('text=Sera a pagina 2')).toBeVisible();

  await page.click('button:has-text("Enviar")');

  // Verificacao: folha completa
  await expect(page.locator('text=Folha 1 - Completa')).toBeVisible();
  await expect(page.locator('text=FRENTE - Pag 1')).toBeVisible();
  await expect(page.locator('text=VERSO - Pag 2')).toBeVisible();
});
```

---

### TC-E2E-03 - Criar livro SIMPLEX e adicionar 3 paginas

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-03 |
| **Cenario** | CN-E2E-03 |
| **Massa** | MT-E2E-USER-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

---

### TC-E2E-04 - Marcar verso em branco

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-04 |
| **Cenario** | CN-E2E-04 |
| **Massa** | MT-E2E-LIVRO-PARCIAL |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos (Playwright)

```typescript
test('Marcar verso em branco', async ({ page }) => {
  await page.goto('/livros/livro-duplex-parcial/paginas');

  // Folha 1 tem apenas FRENTE
  await page.click('[data-folha="1"] button:has-text("Verso em Branco")');

  // Modal de confirmacao
  await expect(page.locator('role=dialog')).toBeVisible();
  await expect(page.locator('text=Confirmar verso em branco')).toBeVisible();
  await page.click('button:has-text("Confirmar")');

  // Verificacao
  await expect(page.locator('text=Verso marcado como em branco')).toBeVisible();
  await expect(page.locator('[data-folha="1"] .verso-em-branco')).toBeVisible();
  await expect(page.locator('text=Folha 1 - Completa')).toBeVisible();
});
```

---

### TC-E2E-05 - Visualizar livro DUPLEX agrupado por folha

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-05 |
| **Cenario** | CN-E2E-05 |
| **Massa** | MT-E2E-LIVRO-COMPLETO (5 folhas) |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

---

### TC-E2E-06 - Reordenar paginas via drag and drop

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-06 |
| **Cenario** | CN-E2E-06 |
| **Massa** | MT-E2E-LIVRO-SIMPLEX (5 paginas) |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

---

## Testes Criticos

### TC-E2E-07 - Rejeitar VERSO sem FRENTE

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-07 |
| **Cenario** | CN-E2E-07 |
| **Massa** | MT-E2E-LIVRO-VAZIO |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos (Playwright)

```typescript
test('Rejeitar VERSO sem FRENTE', async ({ page }) => {
  await page.goto('/livros/livro-vazio/paginas');

  await page.click('text=Adicionar Pagina');
  await page.fill('[name="folha"]', '1');
  await page.click('[value="VERSO"]'); // Tenta inserir VERSO sem FRENTE
  await page.setInputFiles('[name="arquivo"]', 'tests/fixtures/verso.jpg');
  await page.click('button:has-text("Enviar")');

  // Verificacao: erro exibido
  await expect(page.locator('role=alert')).toContainText('Insira a frente primeiro');

  // Pagina nao foi criada
  const paginasCount = await page.locator('[data-testid="pagina-card"]').count();
  expect(paginasCount).toBe(0);
});
```

---

### TC-E2E-08 - Rejeitar FRENTE duplicada

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-08 |
| **Cenario** | CN-E2E-08 |
| **Massa** | MT-E2E-LIVRO-01 (com frente) |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

---

### TC-E2E-09 - Bloquear upload de arquivo muito grande

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-09 |
| **Cenario** | CN-E2E-09 |
| **Massa** | MT-E2E-FILE-LARGE |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

---

### TC-E2E-10 - Bloquear alteracao de modo apos primeira pagina

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-10 |
| **Cenario** | CN-E2E-11 |
| **Massa** | MT-E2E-LIVRO-COM-PAGINA |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

---

## Testes de Integracao

### TC-E2E-11 - Fluxo completo: criar → upload → visualizar

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-11 |
| **Cenario** | CN-E2E-12 |
| **Massa** | MT-E2E-USER-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

---

### TC-E2E-12 - Verificar calculos em tempo real

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-12 |
| **Cenario** | CN-E2E-13 |
| **Massa** | MT-E2E-LIVRO-DUPLEX |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

---

### TC-E2E-13 - Persistencia apos refresh

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-13 |
| **Cenario** | CN-E2E-15 |
| **Massa** | MT-E2E-LIVRO-COMPLETO |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

---

## Testes de Seguranca

### TC-E2E-14 - Isolamento multi-tenant: listagem

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-14 |
| **Cenario** | CN-E2E-16 |
| **Massa** | MT-E2E-USER-TENANT-A, MT-E2E-LIVROS-TENANTS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos (Playwright)

```typescript
test('Isolamento: usuario Tenant A nao ve dados Tenant B', async ({ page }) => {
  // Login como usuario Tenant A
  await page.goto('/login');
  await page.fill('[name="email"]', 'admin@tenant-a.com');
  await page.fill('[name="password"]', 'Admin@123');
  await page.click('button[type="submit"]');

  // Navegar para livros
  await page.goto('/livros');

  // Contar livros visiveis
  const livrosCount = await page.locator('[data-testid="livro-card"]').count();

  // Verificar que apenas livros do Tenant A estao visiveis
  const livrosTenantA = await page.locator('[data-tenant="tenant-a"]').count();
  const livrosTenantB = await page.locator('[data-tenant="tenant-b"]').count();

  expect(livrosTenantA).toBeGreaterThan(0);
  expect(livrosTenantB).toBe(0);
});
```

---

### TC-E2E-15 - Bloquear acesso direto via URL

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-15 |
| **Cenario** | CN-E2E-17 |
| **Massa** | MT-E2E-USER-TENANT-A, MT-E2E-LIVRO-TENANT-B |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos (Playwright)

```typescript
test('Bloquear acesso via URL a livro de outro tenant', async ({ page }) => {
  // Login como Tenant A
  await page.goto('/login');
  await page.fill('[name="email"]', 'admin@tenant-a.com');
  await page.fill('[name="password"]', 'Admin@123');
  await page.click('button[type="submit"]');

  // Tentar acessar livro do Tenant B via URL direta
  const response = await page.goto('/livros/livro-id-tenant-b/paginas');

  // Verificacao
  expect(response?.status()).toBe(404);
  await expect(page.locator('text=Recurso nao encontrado')).toBeVisible();

  // Verificar que nenhum dado do Tenant B foi exposto
  const hasDataTenantB = await page.locator('[data-tenant="tenant-b"]').count();
  expect(hasDataTenantB).toBe(0);
});
```

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC |
|---------------|---------|-------|-----|
| TC-E2E-01 | CN-E2E-01 | MT-E2E-USER-01 | UC01, UC02 |
| TC-E2E-02 | CN-E2E-02 | MT-E2E-LIVRO-01 | UC02, UC03 |
| TC-E2E-04 | CN-E2E-04 | MT-E2E-LIVRO-PARCIAL | UC04 |
| TC-E2E-07 | CN-E2E-07 | MT-E2E-LIVRO-VAZIO | UC03 |
| TC-E2E-14 | CN-E2E-16 | MT-E2E-TENANTS | UC05 |
| TC-E2E-15 | CN-E2E-17 | MT-E2E-TENANTS | UC05 |

---

## Configuracao de Ambiente

### Setup Playwright

```typescript
// playwright.config.ts
import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: './tests/e2e',
  timeout: 60000,
  use: {
    baseURL: 'http://localhost:3000',
    screenshot: 'only-on-failure',
    video: 'retain-on-failure'
  },
  projects: [
    {
      name: 'chromium',
      use: { browserName: 'chromium' }
    }
  ]
});
```

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
