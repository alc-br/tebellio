# Casos de Teste Frontend - RF062

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF062 - Termo de Abertura
**CN Relacionado:** CN-RF062-Frontend
**MT Relacionado:** MT-RF062-Frontend

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Componentes (Unitarios) | 15 | TC-COMP-01 a TC-COMP-15 |
| E2E (Playwright) | 12 | TC-E2E-01 a TC-E2E-12 |
| Estado (State Management) | 8 | TC-STATE-01 a TC-STATE-08 |
| **TOTAL** | **35** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 35 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de Componentes (Unitarios com MSW)

### TC-COMP-01 - Renderizar visualizador de termo

| Campo | Valor |
|-------|-------|
| **ID** | TC-COMP-01 |
| **Cenario** | CN02 |
| **Massa** | MT01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- MSW configurado
- Mock retorna PDF mockado

#### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Montar componente TermoViewer | Componente renderizado |
| 2 | Mock retorna URL do PDF | Loading exibido |
| 3 | PDF carregado | Visualizador exibido |
| 4 | Verificar controles | Zoom, Download, Imprimir visiveis |

#### Codigo de Teste (Angular + Jest)

```typescript
import { ComponentFixture, TestBed } from '@angular/core/testing';
import { TermoViewerComponent } from './termo-viewer.component';
import { setupMSW } from '@/test/msw/setup';
import { http, HttpResponse } from 'msw';

describe('TermoViewerComponent', () => {
  let component: TermoViewerComponent;
  let fixture: ComponentFixture<TermoViewerComponent>;
  const server = setupMSW();

  beforeEach(async () => {
    // Configurar mock
    server.use(
      http.get('/api/livros/:id/termo', () => {
        return HttpResponse.json({
          id: 'termo-123',
          livroId: 'livro-123',
          pdfUrl: 'https://cdn.test/termo.pdf',
          status: 'PENDENTE',
          geradoEm: '2025-12-01T10:00:00Z'
        });
      })
    );

    await TestBed.configureTestingModule({
      declarations: [TermoViewerComponent]
    }).compileComponents();

    fixture = TestBed.createComponent(TermoViewerComponent);
    component = fixture.componentInstance;
    component.livroId = 'livro-123';
  });

  it('TC-COMP-01 - deve renderizar visualizador', async () => {
    // Arrange & Act
    fixture.detectChanges();
    await fixture.whenStable();

    // Assert
    const viewer = fixture.nativeElement.querySelector('.termo-viewer');
    expect(viewer).toBeTruthy();

    const btnDownload = fixture.nativeElement.querySelector('[data-test="btn-download"]');
    expect(btnDownload).toBeTruthy();

    const btnImprimir = fixture.nativeElement.querySelector('[data-test="btn-imprimir"]');
    expect(btnImprimir).toBeTruthy();

    const badge = fixture.nativeElement.querySelector('.status-badge');
    expect(badge.textContent).toContain('Pendente');
  });
});
```

#### Criterios de Aprovacao
- [ ] Componente renderizado sem erros
- [ ] Controles visiveis
- [ ] Badge de status correto
- [ ] Mock interceptado corretamente

---

### TC-COMP-02 - Estado de loading durante geracao

| Campo | Valor |
|-------|-------|
| **ID** | TC-COMP-02 |
| **Cenario** | CN01 |
| **Massa** | MT01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Mock com delay de 2s | - |
| 2 | Acionar geracao do termo | Loading exibido |
| 3 | Verificar UI | Spinner + "Gerando termo..." |
| 4 | Mock retorna sucesso | Loading removido, PDF exibido |

#### Codigo de Teste

```typescript
it('TC-COMP-02 - deve exibir loading durante geracao', async () => {
  // Arrange
  server.use(
    http.post('/api/livros/:id/termo/gerar', async () => {
      await delay(2000);
      return HttpResponse.json({ id: 'termo-123', status: 'GERADO' });
    })
  );

  fixture.detectChanges();

  // Act
  const btnGerar = fixture.nativeElement.querySelector('[data-test="btn-gerar-termo"]');
  btnGerar.click();
  fixture.detectChanges();

  // Assert - Loading visivel
  let loader = fixture.nativeElement.querySelector('.loading-spinner');
  expect(loader).toBeTruthy();
  expect(loader.textContent).toContain('Gerando termo');

  // Wait for completion
  await fixture.whenStable();
  fixture.detectChanges();

  // Assert - Loading removido
  loader = fixture.nativeElement.querySelector('.loading-spinner');
  expect(loader).toBeFalsy();

  const toast = fixture.nativeElement.querySelector('.toast-success');
  expect(toast.textContent).toContain('Termo gerado com sucesso');
});
```

---

### TC-COMP-03 - Exibir erro quando modelo nao configurado

| Campo | Valor |
|-------|-------|
| **ID** | TC-COMP-03 |
| **Cenario** | CN15 |
| **Massa** | MT15 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-COMP-03 - deve exibir erro de modelo nao configurado', async () => {
  // Arrange
  server.use(
    http.post('/api/livros/:id/termo/gerar', () => {
      return HttpResponse.json(
        { error: 'Modelo nao configurado' },
        { status: 400 }
      );
    })
  );

  fixture.detectChanges();

  // Act
  const btnGerar = fixture.nativeElement.querySelector('[data-test="btn-gerar-termo"]');
  btnGerar.click();
  await fixture.whenStable();
  fixture.detectChanges();

  // Assert
  const alert = fixture.nativeElement.querySelector('.alert-warning');
  expect(alert).toBeTruthy();
  expect(alert.textContent).toContain('Modelo de termo nao configurado');

  const btnConfigurar = fixture.nativeElement.querySelector('[data-test="btn-configurar-modelo"]');
  expect(btnConfigurar).toBeTruthy();
});
```

---

### TC-COMP-04 - Editor de template com variaveis

| Campo | Valor |
|-------|-------|
| **ID** | TC-COMP-04 |
| **Cenario** | CN05 |
| **Massa** | MT05 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('TemplateEditorComponent', () => {
  it('TC-COMP-04 - deve destacar variaveis no editor', async () => {
    // Arrange
    const template = 'Livro {{NUMERO_LIVRO}} aberto em {{DATA_ABERTURA}}';
    component.template = template;
    fixture.detectChanges();

    // Act
    const editor = fixture.nativeElement.querySelector('.template-editor');
    const variaveis = editor.querySelectorAll('.variavel-highlight');

    // Assert
    expect(variaveis.length).toBe(2);
    expect(variaveis[0].textContent).toContain('NUMERO_LIVRO');
    expect(variaveis[1].textContent).toContain('DATA_ABERTURA');
  });
});
```

---

### TC-COMP-05 - Validar variavel invalida no template

| Campo | Valor |
|-------|-------|
| **ID** | TC-COMP-05 |
| **Cenario** | CN13 |
| **Massa** | MT13 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-COMP-05 - deve destacar variavel invalida', () => {
  // Arrange
  const template = 'Livro {{VARIAVEL_INEXISTENTE}}';
  component.template = template;

  // Act
  fixture.detectChanges();

  // Assert
  const variavelInvalida = fixture.nativeElement.querySelector('.variavel-error');
  expect(variavelInvalida).toBeTruthy();
  expect(variavelInvalida.textContent).toContain('VARIAVEL_INEXISTENTE');

  const errorMsg = fixture.nativeElement.querySelector('.error-message');
  expect(errorMsg.textContent).toContain('Variavel invalida');
});
```

---

### TC-COMP-06 - Preview do template

| Campo | Valor |
|-------|-------|
| **ID** | TC-COMP-06 |
| **Cenario** | CN06 |
| **Massa** | MT06 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-COMP-06 - deve gerar preview com dados de exemplo', async () => {
  // Arrange
  server.use(
    http.post('/api/termos/template/preview', () => {
      return HttpResponse.json({
        html: '<p>Livro 025 aberto em 01/12/2025</p>',
        pdfUrl: 'data:application/pdf;base64,...'
      });
    })
  );

  fixture.detectChanges();

  // Act
  const btnPreview = fixture.nativeElement.querySelector('[data-test="btn-preview"]');
  btnPreview.click();
  await fixture.whenStable();
  fixture.detectChanges();

  // Assert
  const modal = fixture.nativeElement.querySelector('.preview-modal');
  expect(modal).toBeTruthy();

  const previewContent = modal.querySelector('.preview-content');
  expect(previewContent.textContent).toContain('Livro 025');
  expect(previewContent.textContent).toContain('01/12/2025');
});
```

---

### TC-COMP-07 - Modal de assinatura digital

| Campo | Valor |
|-------|-------|
| **ID** | TC-COMP-07 |
| **Cenario** | CN09 |
| **Massa** | MT09 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('AssinaturaModalComponent', () => {
  it('TC-COMP-07 - deve abrir modal de assinatura', () => {
    // Arrange & Act
    component.abrirModalAssinatura();
    fixture.detectChanges();

    // Assert
    const modal = fixture.nativeElement.querySelector('.assinatura-modal');
    expect(modal).toBeTruthy();

    const titulo = modal.querySelector('.modal-title');
    expect(titulo.textContent).toContain('Assinar Termo Digitalmente');

    const selectCertificado = modal.querySelector('select[name="certificado"]');
    expect(selectCertificado).toBeTruthy();

    const inputPin = modal.querySelector('input[name="pin"]');
    expect(inputPin).toBeTruthy();
    expect(inputPin.type).toBe('password');
  });
});
```

---

### TC-COMP-08 - Assinar com PIN correto

| Campo | Valor |
|-------|-------|
| **ID** | TC-COMP-08 |
| **Cenario** | CN10 |
| **Massa** | MT10 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-COMP-08 - deve assinar com PIN correto', async () => {
  // Arrange
  server.use(
    http.post('/api/termos/:id/assinar', async ({ request }) => {
      const body = await request.json();
      if (body.pin === '123456') {
        return HttpResponse.json({
          status: 'ASSINADO',
          assinadoPor: 'Joao da Silva',
          assinadoEm: '2025-12-01T14:30:00Z'
        });
      }
      return HttpResponse.json({ error: 'PIN incorreto' }, { status: 400 });
    })
  );

  component.abrirModalAssinatura();
  fixture.detectChanges();

  // Act
  const inputPin = fixture.nativeElement.querySelector('input[name="pin"]');
  inputPin.value = '123456';
  inputPin.dispatchEvent(new Event('input'));

  const btnAssinar = fixture.nativeElement.querySelector('[data-test="btn-assinar"]');
  btnAssinar.click();
  await fixture.whenStable();
  fixture.detectChanges();

  // Assert
  const toast = fixture.nativeElement.querySelector('.toast-success');
  expect(toast.textContent).toContain('Termo assinado com sucesso');

  const badge = fixture.nativeElement.querySelector('.status-badge');
  expect(badge.textContent).toContain('Assinado');
});
```

---

### TC-COMP-09 - Erro com PIN incorreto

| Campo | Valor |
|-------|-------|
| **ID** | TC-COMP-09 |
| **Cenario** | CN19 |
| **Massa** | MT19 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-COMP-09 - deve exibir erro com PIN incorreto', async () => {
  // Arrange
  server.use(
    http.post('/api/termos/:id/assinar', () => {
      return HttpResponse.json(
        { error: 'PIN incorreto', tentativasRestantes: 2 },
        { status: 400 }
      );
    })
  );

  component.abrirModalAssinatura();
  fixture.detectChanges();

  // Act
  const inputPin = fixture.nativeElement.querySelector('input[name="pin"]');
  inputPin.value = '000000';
  inputPin.dispatchEvent(new Event('input'));

  const btnAssinar = fixture.nativeElement.querySelector('[data-test="btn-assinar"]');
  btnAssinar.click();
  await fixture.whenStable();
  fixture.detectChanges();

  // Assert
  const errorMsg = fixture.nativeElement.querySelector('.error-message');
  expect(errorMsg.textContent).toContain('PIN incorreto');
  expect(errorMsg.textContent).toContain('Tentativas restantes: 2');

  // PIN field deve ser limpo
  expect(inputPin.value).toBe('');
});
```

---

### TC-COMP-10 - Download de termo

| Campo | Valor |
|-------|-------|
| **ID** | TC-COMP-10 |
| **Cenario** | CN03 |
| **Massa** | MT03 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-COMP-10 - deve fazer download do termo', async () => {
  // Arrange
  const mockBlob = new Blob(['PDF content'], { type: 'application/pdf' });
  server.use(
    http.get('/api/termos/:id/download', () => {
      return HttpResponse.arrayBuffer(await mockBlob.arrayBuffer(), {
        headers: {
          'Content-Type': 'application/pdf',
          'Content-Disposition': 'attachment; filename="Termo_Abertura_Livro_025.pdf"'
        }
      });
    })
  );

  fixture.detectChanges();

  // Spy no download
  const downloadSpy = jest.spyOn(component, 'downloadFile');

  // Act
  const btnDownload = fixture.nativeElement.querySelector('[data-test="btn-download"]');
  btnDownload.click();
  await fixture.whenStable();

  // Assert
  expect(downloadSpy).toHaveBeenCalled();
  expect(downloadSpy).toHaveBeenCalledWith('Termo_Abertura_Livro_025.pdf');
});
```

---

### TC-COMP-11 - Importar modelo padrao CNJ

| Campo | Valor |
|-------|-------|
| **ID** | TC-COMP-11 |
| **Cenario** | CN07 |
| **Massa** | MT07 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-COMP-11 - deve importar modelo CNJ', async () => {
  // Arrange
  server.use(
    http.get('/api/termos/templates/cnj', () => {
      return HttpResponse.json({
        template: 'TERMO DE ABERTURA\n\nAos {{DATA_ABERTURA}}...',
        variaveis: ['DATA_ABERTURA', 'NUMERO_LIVRO']
      });
    })
  );

  fixture.detectChanges();

  // Act
  const btnCNJ = fixture.nativeElement.querySelector('[data-test="btn-usar-cnj"]');
  btnCNJ.click();
  await fixture.whenStable();
  fixture.detectChanges();

  // Assert - Confirmacao
  const confirmModal = fixture.nativeElement.querySelector('.confirm-modal');
  expect(confirmModal.textContent).toContain('Deseja substituir modelo atual?');

  // Confirmar
  const btnConfirmar = confirmModal.querySelector('[data-test="btn-confirmar"]');
  btnConfirmar.click();
  await fixture.whenStable();
  fixture.detectChanges();

  // Assert - Template carregado
  const editor = fixture.nativeElement.querySelector('.template-editor');
  expect(editor.textContent).toContain('TERMO DE ABERTURA');
});
```

---

### TC-COMP-12 - Validar certificado expirado

| Campo | Valor |
|-------|-------|
| **ID** | TC-COMP-12 |
| **Cenario** | CN18 |
| **Massa** | MT18 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-COMP-12 - deve bloquear certificado expirado', async () => {
  // Arrange
  server.use(
    http.post('/api/termos/:id/assinar', () => {
      return HttpResponse.json(
        {
          error: 'Certificado expirado',
          dataExpiracao: '2025-11-01'
        },
        { status: 400 }
      );
    })
  );

  component.abrirModalAssinatura();
  fixture.detectChanges();

  // Act
  const btnAssinar = fixture.nativeElement.querySelector('[data-test="btn-assinar"]');
  btnAssinar.click();
  await fixture.whenStable();
  fixture.detectChanges();

  // Assert
  const errorAlert = fixture.nativeElement.querySelector('.alert-danger');
  expect(errorAlert).toBeTruthy();
  expect(errorAlert.textContent).toContain('Certificado expirado em 01/11/2025');
  expect(errorAlert.textContent).toContain('Renove seu certificado digital');
});
```

---

### TC-COMP-13 - Contador de caracteres no template

| Campo | Valor |
|-------|-------|
| **ID** | TC-COMP-13 |
| **Cenario** | CN23, CN24 |
| **Massa** | MT23, MT24 |
| **Prioridade** | Baixa |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-COMP-13 - deve exibir contador de caracteres', () => {
  // Arrange
  const template = 'A'.repeat(9500);
  component.template = template;

  // Act
  fixture.detectChanges();

  // Assert
  const contador = fixture.nativeElement.querySelector('.char-counter');
  expect(contador.textContent).toContain('9500/10000');
  expect(contador.classList.contains('warning')).toBe(false);

  // Teste com limite excedido
  component.template = 'A'.repeat(10001);
  fixture.detectChanges();

  expect(contador.textContent).toContain('10001/10000');
  expect(contador.classList.contains('error')).toBe(true);
});
```

---

### TC-COMP-14 - Lista de variaveis disponiveis

| Campo | Valor |
|-------|-------|
| **ID** | TC-COMP-14 |
| **Cenario** | CN05 |
| **Massa** | MT05 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-COMP-14 - deve exibir lista de variaveis', () => {
  // Arrange & Act
  fixture.detectChanges();

  // Assert
  const listaVariaveis = fixture.nativeElement.querySelector('.variaveis-list');
  expect(listaVariaveis).toBeTruthy();

  const categorias = listaVariaveis.querySelectorAll('.categoria');
  expect(categorias.length).toBeGreaterThan(0);

  const variaveisLivro = fixture.nativeElement.querySelectorAll('[data-categoria="livro"]');
  expect(variaveisLivro.length).toBeGreaterThan(0);

  const varNumeroLivro = Array.from(variaveisLivro).find(
    v => v.textContent.includes('NUMERO_LIVRO')
  );
  expect(varNumeroLivro).toBeTruthy();
});
```

---

### TC-COMP-15 - Protecao contra XSS no template

| Campo | Valor |
|-------|-------|
| **ID** | TC-COMP-15 |
| **Cenario** | CN31 |
| **Massa** | MT31 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-COMP-15 - deve sanitizar script injection', () => {
  // Arrange
  const template = 'Livro <script>alert("XSS")</script> {{NUMERO_LIVRO}}';
  component.template = template;

  // Act
  fixture.detectChanges();

  // Assert
  const preview = fixture.nativeElement.querySelector('.template-preview');
  expect(preview.innerHTML).not.toContain('<script>');
  expect(preview.textContent).toContain('&lt;script&gt;');

  // Verificar que nao ha scripts no DOM
  const scripts = fixture.nativeElement.querySelectorAll('script');
  expect(scripts.length).toBe(0);
});
```

---

## Testes E2E (Playwright)

### TC-E2E-01 - Fluxo completo: gerar e visualizar termo

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-01 |
| **Cenario** | CN01, CN02 |
| **Massa** | MT01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim (Playwright) |
| **Status** | Pendente |

#### Script Playwright

```typescript
import { test, expect } from '@playwright/test';
import { setupMockServer } from './mocks/msw-server';

test.describe('RF062 - Termo de Abertura E2E', () => {
  test.beforeEach(async ({ page }) => {
    // Setup MSW no navegador
    await setupMockServer(page);
  });

  test('TC-E2E-01 - gerar e visualizar termo', async ({ page }) => {
    // Login
    await page.goto('/login');
    await page.fill('[name="email"]', 'admin@teste.com');
    await page.fill('[name="password"]', 'Admin@123');
    await page.click('button[type="submit"]');

    // Aguardar dashboard
    await page.waitForURL('/dashboard');

    // Navegar para livros
    await page.click('text=Livros');
    await page.waitForURL('/livros');

    // Criar novo livro
    await page.click('[data-test="btn-novo-livro"]');
    await page.fill('[name="numero"]', '025');
    await page.selectOption('[name="tipo"]', 'LIVRO_A');
    await page.click('[data-test="btn-salvar"]');

    // Aguardar geracao do termo
    await expect(page.locator('.loading-spinner')).toBeVisible();
    await expect(page.locator('text=Gerando termo')).toBeVisible();

    // Aguardar conclusao
    await expect(page.locator('.toast-success')).toBeVisible();
    await expect(page.locator('text=Termo gerado com sucesso')).toBeVisible();

    // Clicar em "Termo de Abertura"
    await page.click('[data-test="link-termo"]');

    // Verificar visualizador
    await expect(page.locator('.termo-viewer')).toBeVisible();
    await expect(page.locator('[data-test="btn-download"]')).toBeVisible();
    await expect(page.locator('[data-test="btn-imprimir"]')).toBeVisible();
    await expect(page.locator('.status-badge')).toContainText('Pendente');
  });
});
```

---

### TC-E2E-02 - Configurar modelo de termo

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-02 |
| **Cenario** | CN04, CN05, CN06 |
| **Massa** | MT04 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Script Playwright

```typescript
test('TC-E2E-02 - configurar modelo de termo', async ({ page }) => {
  // Login como Admin
  await page.goto('/login');
  await page.fill('[name="email"]', 'admin@teste.com');
  await page.fill('[name="password"]', 'Admin@123');
  await page.click('button[type="submit"]');

  // Navegar para configuracoes
  await page.click('text=Configuracoes');
  await page.click('text=Modelos');
  await page.click('text=Termo de Abertura');

  // Aguardar editor
  await expect(page.locator('.template-editor')).toBeVisible();

  // Editar template
  const editor = page.locator('.template-editor');
  await editor.click();
  await editor.fill('TERMO DE ABERTURA\n\nLivro {{NUMERO_LIVRO}}');

  // Verificar highlight de variavel
  await expect(page.locator('.variavel-highlight')).toContainText('NUMERO_LIVRO');

  // Preview
  await page.click('[data-test="btn-preview"]');
  await expect(page.locator('.preview-modal')).toBeVisible();
  await expect(page.locator('.preview-content')).toContainText('Livro 025');

  // Fechar preview
  await page.click('[data-test="btn-fechar-preview"]');

  // Salvar
  await page.click('[data-test="btn-salvar"]');
  await expect(page.locator('.toast-success')).toContainText('Modelo salvo');
});
```

---

### TC-E2E-03 - Assinar termo digitalmente

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-03 |
| **Cenario** | CN09, CN10 |
| **Massa** | MT09 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Script Playwright

```typescript
test('TC-E2E-03 - assinar termo digitalmente', async ({ page }) => {
  // Login
  await page.goto('/login');
  await page.fill('[name="email"]', 'responsavel@teste.com');
  await page.fill('[name="password"]', 'Resp@123');
  await page.click('button[type="submit"]');

  // Navegar para termo pendente
  await page.click('text=Termos Pendentes');
  await page.click('[data-test="termo-pendente-123"]');

  // Abrir modal de assinatura
  await page.click('[data-test="btn-assinar-termo"]');
  await expect(page.locator('.assinatura-modal')).toBeVisible();

  // Selecionar certificado
  await page.selectOption('[name="certificado"]', 'A1');

  // Informar PIN
  await page.fill('[name="pin"]', '123456');

  // Assinar
  await page.click('[data-test="btn-confirmar-assinatura"]');

  // Aguardar loading
  await expect(page.locator('.loading-spinner')).toBeVisible();
  await expect(page.locator('text=Assinando termo')).toBeVisible();

  // Aguardar sucesso
  await expect(page.locator('.toast-success')).toBeVisible();
  await expect(page.locator('text=Termo assinado com sucesso')).toBeVisible();

  // Verificar badge atualizado
  await expect(page.locator('.status-badge')).toContainText('Assinado');

  // Verificar dados da assinatura
  await page.click('[data-test="btn-validar-assinatura"]');
  await expect(page.locator('.assinatura-detalhes')).toBeVisible();
  await expect(page.locator('.assinante-nome')).toContainText('Joao da Silva');
});
```

---

### TC-E2E-04 - Download do termo

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-04 |
| **Cenario** | CN03 |
| **Massa** | MT03 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Script Playwright

```typescript
test('TC-E2E-04 - fazer download do termo', async ({ page }) => {
  // Setup download
  const downloadPromise = page.waitForEvent('download');

  // Navegar para termo
  await page.goto('/livros/livro-123/termo');

  // Clicar em download
  await page.click('[data-test="btn-download"]');

  // Aguardar download
  const download = await downloadPromise;
  expect(download.suggestedFilename()).toBe('Termo_Abertura_Livro_025.pdf');

  // Verificar que arquivo foi baixado
  const path = await download.path();
  expect(path).toBeTruthy();
});
```

---

### TC-E2E-05 - Erro de PIN incorreto

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-05 |
| **Cenario** | CN19 |
| **Massa** | MT19 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Script Playwright

```typescript
test('TC-E2E-05 - erro com PIN incorreto', async ({ page }) => {
  // Login e navegar para assinatura
  await page.goto('/termos/termo-123');
  await page.click('[data-test="btn-assinar-termo"]');

  // Informar PIN incorreto
  await page.fill('[name="pin"]', '000000');
  await page.click('[data-test="btn-confirmar-assinatura"]');

  // Verificar erro
  await expect(page.locator('.error-message')).toBeVisible();
  await expect(page.locator('.error-message')).toContainText('PIN incorreto');
  await expect(page.locator('.error-message')).toContainText('Tentativas restantes: 2');

  // Verificar que campo foi limpo
  const pinInput = page.locator('[name="pin"]');
  await expect(pinInput).toHaveValue('');
});
```

---

### TC-E2E-06 - Importar modelo CNJ

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-06 |
| **Cenario** | CN07 |
| **Massa** | MT07 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Script Playwright

```typescript
test('TC-E2E-06 - importar modelo CNJ', async ({ page }) => {
  // Navegar para editor
  await page.goto('/configuracoes/modelos/termo-abertura');

  // Clicar em "Usar Padrao CNJ"
  await page.click('[data-test="btn-usar-cnj"]');

  // Confirmar substituicao
  await expect(page.locator('.confirm-modal')).toBeVisible();
  await expect(page.locator('.confirm-modal')).toContainText('Deseja substituir');
  await page.click('[data-test="btn-confirmar"]');

  // Aguardar carregamento
  await expect(page.locator('.loading-spinner')).toBeVisible();
  await expect(page.locator('.loading-spinner')).toBeHidden();

  // Verificar template carregado
  await expect(page.locator('.template-editor')).toContainText('TERMO DE ABERTURA');
  await expect(page.locator('.toast-success')).toContainText('Modelo CNJ carregado');
});
```

---

### TC-E2E-07 - Validacao de variavel invalida

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-07 |
| **Cenario** | CN13 |
| **Massa** | MT13 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Script Playwright

```typescript
test('TC-E2E-07 - validar variavel invalida', async ({ page }) => {
  // Navegar para editor
  await page.goto('/configuracoes/modelos/termo-abertura');

  // Inserir variavel invalida
  const editor = page.locator('.template-editor');
  await editor.fill('Livro {{VARIAVEL_INEXISTENTE}}');

  // Verificar highlight de erro
  await expect(page.locator('.variavel-error')).toBeVisible();
  await expect(page.locator('.variavel-error')).toContainText('VARIAVEL_INEXISTENTE');

  // Tentar salvar
  await page.click('[data-test="btn-salvar"]');

  // Verificar erro
  await expect(page.locator('.error-message')).toBeVisible();
  await expect(page.locator('.error-message')).toContainText('Variavel invalida');

  // Verificar que nao salvou
  await expect(page.locator('.toast-success')).not.toBeVisible();
});
```

---

### TC-E2E-08 - Reimprimir termo

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-08 |
| **Cenario** | CN12 |
| **Massa** | MT12 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Script Playwright

```typescript
test('TC-E2E-08 - reimprimir termo', async ({ page }) => {
  // Navegar para termo
  await page.goto('/livros/livro-123/termo');

  // Clicar em imprimir
  await page.click('[data-test="btn-imprimir"]');

  // Verificar dialogo de impressao
  await expect(page.locator('.print-options')).toBeVisible();

  // Opcoes visiveis
  await expect(page.locator('[name="incluirQRCode"]')).toBeVisible();
  await expect(page.locator('[name="segundaVia"]')).toBeVisible();

  // Marcar segunda via
  await page.check('[name="segundaVia"]');

  // Preview de impressao
  await page.click('[data-test="btn-preview-impressao"]');
  await expect(page.locator('.print-preview')).toBeVisible();
  await expect(page.locator('.print-preview')).toContainText('Segunda Via');
});
```

---

### TC-E2E-09 - Acesso sem autenticacao

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-09 |
| **Cenario** | CN29 |
| **Massa** | N/A |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Script Playwright

```typescript
test('TC-E2E-09 - bloquear acesso sem autenticacao', async ({ page }) => {
  // Tentar acessar diretamente
  await page.goto('/livros/livro-123/termo');

  // Verificar redirecionamento
  await page.waitForURL('/login');
  await expect(page.locator('.login-form')).toBeVisible();
  await expect(page.locator('.alert-info')).toContainText('Faca login para continuar');
});
```

---

### TC-E2E-10 - Acesso sem permissao de configuracao

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-10 |
| **Cenario** | CN21 |
| **Massa** | MT-USER02 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Script Playwright

```typescript
test('TC-E2E-10 - bloquear usuario sem permissao', async ({ page }) => {
  // Login como usuario sem permissao
  await page.goto('/login');
  await page.fill('[name="email"]', 'leitor@teste.com');
  await page.fill('[name="password"]', 'Leitor@123');
  await page.click('button[type="submit"]');

  // Verificar que menu nao aparece
  await expect(page.locator('text=Configuracoes')).not.toBeVisible();

  // Tentar acessar URL diretamente
  await page.goto('/configuracoes/modelos/termo-abertura');

  // Verificar bloqueio
  await expect(page.locator('.alert-danger')).toBeVisible();
  await expect(page.locator('.alert-danger')).toContainText('Acesso negado');
});
```

---

### TC-E2E-11 - Sincronizacao entre abas

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-11 |
| **Cenario** | CN43 |
| **Massa** | MT09 |
| **Prioridade** | Baixa |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Script Playwright

```typescript
test('TC-E2E-11 - sincronizar entre abas', async ({ browser }) => {
  // Criar 2 contextos (abas)
  const context1 = await browser.newContext();
  const context2 = await browser.newContext();

  const page1 = await context1.newPage();
  const page2 = await context2.newPage();

  // Login em ambas
  for (const page of [page1, page2]) {
    await page.goto('/login');
    await page.fill('[name="email"]', 'admin@teste.com');
    await page.fill('[name="password"]', 'Admin@123');
    await page.click('button[type="submit"]');
  }

  // Navegar ambas para termo
  await page1.goto('/livros/livro-123/termo');
  await page2.goto('/livros/livro-123/termo');

  // Assinar na page1
  await page1.click('[data-test="btn-assinar-termo"]');
  await page1.fill('[name="pin"]', '123456');
  await page1.click('[data-test="btn-confirmar-assinatura"]');
  await expect(page1.locator('.toast-success')).toBeVisible();

  // Verificar atualizacao na page2
  await page2.waitForTimeout(1000); // BroadcastChannel delay
  await expect(page2.locator('.status-badge')).toContainText('Assinado');
});
```

---

### TC-E2E-12 - Fluxo completo com erro e retry

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-12 |
| **Cenario** | CN16 |
| **Massa** | MT16 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Script Playwright

```typescript
test('TC-E2E-12 - erro na geracao e retry', async ({ page }) => {
  // Navegar para criar livro
  await page.goto('/livros/novo');
  await page.fill('[name="numero"]', '025');
  await page.selectOption('[name="tipo"]', 'LIVRO_A');

  // Mock configurado para falhar primeiro
  await page.click('[data-test="btn-salvar"]');

  // Verificar erro
  await expect(page.locator('.alert-danger')).toBeVisible();
  await expect(page.locator('.alert-danger')).toContainText('Erro ao gerar termo');

  // Verificar botao retry
  await expect(page.locator('[data-test="btn-tentar-novamente"]')).toBeVisible();

  // Mock agora retorna sucesso
  await page.click('[data-test="btn-tentar-novamente"]');

  // Verificar sucesso
  await expect(page.locator('.toast-success')).toBeVisible();
  await expect(page.locator('.toast-success')).toContainText('Termo gerado com sucesso');
});
```

---

## Testes de Estado (State Management)

### TC-STATE-01 - Atualizar estado apos geracao

| Campo | Valor |
|-------|-------|
| **ID** | TC-STATE-01 |
| **Cenario** | CN01 |
| **Massa** | MT01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste (NgRx/Signal Store)

```typescript
import { TestBed } from '@angular/core/testing';
import { TermoStore } from './termo.store';
import { setupMSW } from '@/test/msw/setup';

describe('TermoStore State Management', () => {
  let store: TermoStore;
  const server = setupMSW();

  beforeEach(() => {
    TestBed.configureTestingModule({
      providers: [TermoStore]
    });
    store = TestBed.inject(TermoStore);
  });

  it('TC-STATE-01 - deve atualizar estado apos geracao', async () => {
    // Arrange
    server.use(
      http.post('/api/livros/:id/termo/gerar', () => {
        return HttpResponse.json({
          id: 'termo-123',
          status: 'GERADO'
        });
      })
    );

    // Act
    await store.gerarTermo('livro-123');

    // Assert
    expect(store.isLoading()).toBe(false);
    expect(store.termo()).toBeTruthy();
    expect(store.termo().id).toBe('termo-123');
    expect(store.termo().status).toBe('GERADO');
    expect(store.error()).toBeNull();
  });
});
```

---

### TC-STATE-02 - Estado de loading durante assinatura

| Campo | Valor |
|-------|-------|
| **ID** | TC-STATE-02 |
| **Cenario** | CN10 |
| **Massa** | MT10 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-STATE-02 - deve gerenciar loading durante assinatura', async () => {
  // Arrange
  server.use(
    http.post('/api/termos/:id/assinar', async () => {
      await delay(1000);
      return HttpResponse.json({ status: 'ASSINADO' });
    })
  );

  // Act - Iniciar assinatura
  const promise = store.assinarTermo('termo-123', { pin: '123456' });

  // Assert - Loading ativo
  expect(store.isLoading()).toBe(true);

  // Aguardar conclusao
  await promise;

  // Assert - Loading desativado
  expect(store.isLoading()).toBe(false);
  expect(store.termo().status).toBe('ASSINADO');
});
```

---

### TC-STATE-03 - Gerenciar erro no estado

| Campo | Valor |
|-------|-------|
| **ID** | TC-STATE-03 |
| **Cenario** | CN16 |
| **Massa** | MT16 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-STATE-03 - deve armazenar erro no estado', async () => {
  // Arrange
  server.use(
    http.post('/api/livros/:id/termo/gerar', () => {
      return HttpResponse.json(
        { error: 'Modelo nao configurado' },
        { status: 400 }
      );
    })
  );

  // Act
  await store.gerarTermo('livro-123');

  // Assert
  expect(store.isLoading()).toBe(false);
  expect(store.error()).toBeTruthy();
  expect(store.error().message).toContain('Modelo nao configurado');
  expect(store.termo()).toBeNull();
});
```

---

### TC-STATE-04 - Limpar erro apos retry bem-sucedido

| Campo | Valor |
|-------|-------|
| **ID** | TC-STATE-04 |
| **Cenario** | CN16 |
| **Massa** | MT16 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-STATE-04 - deve limpar erro apos retry', async () => {
  // Arrange - Primeiro erro
  server.use(
    http.post('/api/livros/:id/termo/gerar', () => {
      return HttpResponse.json({ error: 'Erro' }, { status: 500 });
    })
  );

  await store.gerarTermo('livro-123');
  expect(store.error()).toBeTruthy();

  // Arrange - Agora sucesso
  server.use(
    http.post('/api/livros/:id/termo/gerar', () => {
      return HttpResponse.json({ id: 'termo-123', status: 'GERADO' });
    })
  );

  // Act - Retry
  await store.gerarTermo('livro-123');

  // Assert
  expect(store.error()).toBeNull();
  expect(store.termo()).toBeTruthy();
});
```

---

### TC-STATE-05 - Lista de termos pendentes

| Campo | Valor |
|-------|-------|
| **ID** | TC-STATE-05 |
| **Cenario** | CN42 |
| **Massa** | MT42 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-STATE-05 - deve atualizar lista de pendentes', async () => {
  // Arrange
  server.use(
    http.get('/api/termos/pendentes', () => {
      return HttpResponse.json({
        items: [
          { id: 'termo-1', status: 'PENDENTE' },
          { id: 'termo-2', status: 'PENDENTE' }
        ]
      });
    })
  );

  // Act - Carregar lista
  await store.carregarTermosPendentes();

  // Assert
  expect(store.termosPendentes().length).toBe(2);

  // Arrange - Assinar um termo
  server.use(
    http.post('/api/termos/termo-1/assinar', () => {
      return HttpResponse.json({ status: 'ASSINADO' });
    })
  );

  // Act - Assinar
  await store.assinarTermo('termo-1', { pin: '123456' });

  // Assert - Lista atualizada
  expect(store.termosPendentes().length).toBe(1);
  expect(store.termosPendentes()[0].id).toBe('termo-2');
});
```

---

### TC-STATE-06 - Cache de templates

| Campo | Valor |
|-------|-------|
| **ID** | TC-STATE-06 |
| **Cenario** | CN05 |
| **Massa** | MT05 |
| **Prioridade** | Baixa |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-STATE-06 - deve cachear templates', async () => {
  // Arrange
  let requestCount = 0;
  server.use(
    http.get('/api/termos/templates/:competenciaId', () => {
      requestCount++;
      return HttpResponse.json({ template: 'Template...' });
    })
  );

  // Act - Primeira carga
  await store.carregarTemplate('comp-123');
  expect(requestCount).toBe(1);

  // Act - Segunda carga (deve usar cache)
  await store.carregarTemplate('comp-123');
  expect(requestCount).toBe(1); // Nao incrementou

  // Act - Competencia diferente
  await store.carregarTemplate('comp-456');
  expect(requestCount).toBe(2); // Incrementou
});
```

---

### TC-STATE-07 - Sincronizar com BroadcastChannel

| Campo | Valor |
|-------|-------|
| **ID** | TC-STATE-07 |
| **Cenario** | CN43 |
| **Massa** | MT09 |
| **Prioridade** | Baixa |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-STATE-07 - deve sincronizar via BroadcastChannel', async () => {
  // Arrange
  const bc = new BroadcastChannel('termo-updates');

  // Spy no listener
  const updateSpy = jest.fn();
  store.termo$.subscribe(updateSpy);

  // Act - Simular mensagem de outra aba
  bc.postMessage({
    type: 'TERMO_ASSINADO',
    payload: { id: 'termo-123', status: 'ASSINADO' }
  });

  // Wait for async update
  await new Promise(resolve => setTimeout(resolve, 100));

  // Assert
  expect(updateSpy).toHaveBeenCalled();
  expect(store.termo().status).toBe('ASSINADO');
});
```

---

### TC-STATE-08 - Rollback em caso de erro

| Campo | Valor |
|-------|-------|
| **ID** | TC-STATE-08 |
| **Cenario** | CN19 |
| **Massa** | MT19 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-STATE-08 - deve fazer rollback em erro', async () => {
  // Arrange
  const estadoInicial = { ...store.termo() };

  server.use(
    http.post('/api/termos/:id/assinar', () => {
      return HttpResponse.json({ error: 'PIN incorreto' }, { status: 400 });
    })
  );

  // Act - Tentar assinar
  await store.assinarTermo('termo-123', { pin: '000000' });

  // Assert - Estado nao mudou
  expect(store.termo()).toEqual(estadoInicial);
  expect(store.termo().status).not.toBe('ASSINADO');
  expect(store.error()).toBeTruthy();
});
```

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC | Tipo |
|---------------|---------|-------|-----|------|
| TC-COMP-01 | CN02 | MT01 | UC03 | Componente |
| TC-COMP-02 | CN01 | MT01 | UC01 | Componente |
| TC-COMP-03 | CN15 | MT15 | UC01 | Componente |
| TC-COMP-04 | CN05 | MT05 | UC02 | Componente |
| TC-COMP-05 | CN13 | MT13 | UC02 | Componente |
| TC-COMP-08 | CN10 | MT10 | UC04 | Componente |
| TC-COMP-09 | CN19 | MT19 | UC04 | Componente |
| TC-E2E-01 | CN01,CN02 | MT01 | UC01,UC03 | E2E |
| TC-E2E-02 | CN04-CN06 | MT04 | UC02 | E2E |
| TC-E2E-03 | CN09,CN10 | MT09 | UC04 | E2E |
| TC-E2E-05 | CN19 | MT19 | UC04 | E2E |
| TC-E2E-07 | CN13 | MT13 | UC02 | E2E |
| TC-STATE-01 | CN01 | MT01 | UC01 | State |
| TC-STATE-02 | CN10 | MT10 | UC04 | State |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
