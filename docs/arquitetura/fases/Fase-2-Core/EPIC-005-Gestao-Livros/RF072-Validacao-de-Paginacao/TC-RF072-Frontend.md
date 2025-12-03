# Casos de Teste - RF072 - Frontend

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF072 - Validacao de Paginacao
**Camada:** Frontend
**Status:** Planejamento

---

## Informacoes Gerais

### Objetivo
Casos de teste executaveis para componentes Angular de validacao de paginacao.

### Ferramenta
- Jasmine/Karma
- Angular Testing Library
- Spectator (opcional)

### Cobertura Esperada
- Minima: 75%
- Alvo: 85%

---

## Configuracao de Testes

### Test Bed Comum

```typescript
// upload-pagina.component.spec.ts

import { ComponentFixture, TestBed } from '@angular/core/testing';
import { ReactiveFormsModule } from '@angular/forms';
import { MatSnackBarModule } from '@angular/material/snack-bar';
import { HttpClientTestingModule } from '@angular/common/http/testing';
import { of, throwError } from 'rxjs';

import { UploadPaginaComponent } from './upload-pagina.component';
import { PaginacaoService } from 'src/app/services/paginacao.service';

describe('UploadPaginaComponent', () => {
  let component: UploadPaginaComponent;
  let fixture: ComponentFixture<UploadPaginaComponent>;
  let paginacaoService: jasmine.SpyObj<PaginacaoService>;

  beforeEach(async () => {
    const spy = jasmine.createSpyObj('PaginacaoService', [
      'uploadPagina',
      'listarPaginas'
    ]);

    await TestBed.configureTestingModule({
      declarations: [UploadPaginaComponent],
      imports: [
        ReactiveFormsModule,
        MatSnackBarModule,
        HttpClientTestingModule
      ],
      providers: [
        { provide: PaginacaoService, useValue: spy }
      ]
    }).compileComponents();

    fixture = TestBed.createComponent(UploadPaginaComponent);
    component = fixture.componentInstance;
    paginacaoService = TestBed.inject(PaginacaoService) as jasmine.SpyObj<PaginacaoService>;
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
```

---

## TC01 - Upload Simplex

### TC01.01 - Renderizar Formulario Simplex

```typescript
it('CN01-FE: deve desabilitar campo tipo pagina para livro Simplex', () => {
  // Arrange
  component.livro = { id: 'LIV-001', modo: 'SIMPLEX' };

  // Act
  fixture.detectChanges();

  // Assert
  const tipoPaginaField = component.uploadForm.get('tipoPagina');
  expect(tipoPaginaField.value).toBe('FRENTE');
  expect(tipoPaginaField.disabled).toBe(true);

  // Verificar DOM
  const select = fixture.nativeElement.querySelector('select[formControlName="tipoPagina"]');
  expect(select.disabled).toBe(true);
  expect(select.options.length).toBe(1); // Apenas FRENTE
});
```

---

### TC01.02 - Exibir Tooltip Explicativo Simplex

```typescript
it('CN01-FE: deve exibir tooltip explicativo para livro Simplex', () => {
  // Arrange
  component.livro = { id: 'LIV-001', modo: 'SIMPLEX' };
  fixture.detectChanges();

  // Act
  const tooltip = fixture.nativeElement.querySelector('[matTooltip]');

  // Assert
  expect(tooltip.getAttribute('matTooltip')).toContain('Livro simples: apenas frente');
});
```

---

### TC01.03 - Upload Bem-Sucedido Simplex

```typescript
it('CN02-FE: deve exibir mensagem de sucesso apos upload', fakeAsync(() => {
  // Arrange
  component.livro = { id: 'LIV-001', modo: 'SIMPLEX' };
  const mockResponse = {
    success: true,
    pagina: { numero: 5, folha: 5, tipo: 'FRENTE' }
  };
  paginacaoService.uploadPagina.and.returnValue(of(mockResponse));

  const file = new File([''], 'test.jpg', { type: 'image/jpeg' });
  component.uploadForm.patchValue({ imagem: file });

  spyOn(component.snackBar, 'open');

  // Act
  component.onSubmit();
  tick();

  // Assert
  expect(paginacaoService.uploadPagina).toHaveBeenCalled();
  expect(component.snackBar.open).toHaveBeenCalledWith(
    'Pagina 5 inserida com sucesso',
    'OK',
    jasmine.objectContaining({ duration: 3000 })
  );
}));
```

---

### TC01.04 - Erro Verso Rejeitado

```typescript
it('CN03-FE: deve exibir erro quando verso e rejeitado', fakeAsync(() => {
  // Arrange
  const mockError = {
    error: {
      code: 'INVALID_PAGE_TYPE',
      message: 'Livro simplex nao aceita verso'
    }
  };
  paginacaoService.uploadPagina.and.returnValue(throwError(mockError));

  component.uploadForm.patchValue({
    imagem: new File([''], 'test.jpg'),
    tipoPagina: 'VERSO'
  });

  // Act
  component.onSubmit();
  tick();

  // Assert
  expect(component.errorMessage).toBe('Livro simplex nao aceita verso');

  const errorElement = fixture.nativeElement.querySelector('mat-error');
  expect(errorElement.textContent).toContain('Livro simplex nao aceita verso');
}));
```

---

### TC01.05 - Validacao Numero Manual

```typescript
it('CN04-FE: deve validar numero de pagina manual', () => {
  // Arrange
  component.livro = { id: 'LIV-001', modo: 'SIMPLEX' };
  fixture.detectChanges();

  // Act
  const numeroPaginaControl = component.uploadForm.get('numeroPagina');
  numeroPaginaControl.setValue(0); // Invalido

  // Assert
  expect(numeroPaginaControl.valid).toBe(false);
  expect(numeroPaginaControl.errors?.['min']).toBeTruthy();

  // Valor valido
  numeroPaginaControl.setValue(5);
  expect(numeroPaginaControl.valid).toBe(true);
});
```

---

## TC02 - Upload Duplex

### TC02.01 - Renderizar Formulario Duplex

```typescript
it('CN06-FE: deve habilitar radio buttons para livro Duplex', () => {
  // Arrange
  component.livro = { id: 'LIV-002', modo: 'DUPLEX' };

  // Act
  fixture.detectChanges();

  // Assert
  const tipoPaginaField = component.uploadForm.get('tipoPagina');
  expect(tipoPaginaField.disabled).toBe(false);

  const radioButtons = fixture.nativeElement.querySelectorAll('mat-radio-button');
  expect(radioButtons.length).toBe(2); // FRENTE e VERSO
});
```

---

### TC02.02 - Campo Folha Aparece ao Selecionar Verso

```typescript
it('CN06-FE: deve exibir campo folha ao selecionar VERSO', () => {
  // Arrange
  component.livro = { id: 'LIV-002', modo: 'DUPLEX' };
  fixture.detectChanges();

  // Act
  component.uploadForm.patchValue({ tipoPagina: 'FRENTE' });
  fixture.detectChanges();

  // Assert - nao deve aparecer para FRENTE
  let folhaField = fixture.nativeElement.querySelector('input[formControlName="folha"]');
  expect(folhaField).toBeFalsy();

  // Act - selecionar VERSO
  component.uploadForm.patchValue({ tipoPagina: 'VERSO' });
  fixture.detectChanges();

  // Assert - deve aparecer para VERSO
  folhaField = fixture.nativeElement.querySelector('input[formControlName="folha"]');
  expect(folhaField).toBeTruthy();
});
```

---

### TC02.03 - Bloqueio de Verso sem Frente

```typescript
it('CN08-FE: deve desabilitar envio de verso sem frente', () => {
  // Arrange
  component.livro = { id: 'LIV-002', modo: 'DUPLEX' };
  component.paginas = []; // Nenhuma pagina
  fixture.detectChanges();

  // Act
  component.uploadForm.patchValue({
    tipoPagina: 'VERSO',
    folha: 1,
    imagem: new File([''], 'test.jpg')
  });
  fixture.detectChanges();

  // Assert
  expect(component.versoDesabilitado).toBe(true);

  const submitButton = fixture.nativeElement.querySelector('button[type="submit"]');
  expect(submitButton.disabled).toBe(true);

  const errorMessage = fixture.nativeElement.querySelector('mat-error');
  expect(errorMessage.textContent).toContain('nao possui frente');
});
```

---

### TC02.04 - Checkbox Verso em Branco

```typescript
it('CN09-FE: deve desabilitar upload ao marcar verso em branco', () => {
  // Arrange
  component.livro = { id: 'LIV-002', modo: 'DUPLEX' };
  component.uploadForm.patchValue({ tipoPagina: 'VERSO' });
  fixture.detectChanges();

  const imagemControl = component.uploadForm.get('imagem');

  // Act - marcar como branco
  component.uploadForm.patchValue({ versoEmBranco: true });
  component.toggleVersoEmBranco({ checked: true } as any);

  // Assert
  expect(imagemControl.disabled).toBe(true);
  expect(imagemControl.hasError('required')).toBe(false);

  // Act - desmarcar
  component.uploadForm.patchValue({ versoEmBranco: false });
  component.toggleVersoEmBranco({ checked: false } as any);

  // Assert
  expect(imagemControl.disabled).toBe(false);
  expect(imagemControl.hasError('required')).toBe(true); // sem imagem
});
```

---

### TC02.05 - Card de Folha Parcial

```typescript
describe('FolhaCardComponent', () => {
  it('CN07-FE: deve exibir folha com estado PARCIAL', () => {
    // Arrange
    const folha = {
      numero: 1,
      estado: 'PARCIAL',
      frente: { numero: 1, existe: true },
      verso: { numero: 2, existe: false }
    };

    component.folha = folha;
    fixture.detectChanges();

    // Assert
    const card = fixture.nativeElement.querySelector('.folha-card');
    expect(card.classList.contains('parcial')).toBe(true);

    const frenteIcon = fixture.nativeElement.querySelector('.frente mat-icon');
    expect(frenteIcon.textContent).toBe('check');

    const versoIcon = fixture.nativeElement.querySelector('.verso mat-icon');
    expect(versoIcon.textContent).toBe('schedule');

    const botaoInserirVerso = fixture.nativeElement.querySelector('button');
    expect(botaoInserirVerso.textContent).toContain('Inserir Verso');
  });
});
```

---

## TC03 - Dashboard de Integridade

### TC03.01 - Renderizar Status Geral

```typescript
describe('IntegridadeDashboardComponent', () => {
  it('CN11-FE: deve exibir status de integridade com lacunas', () => {
    // Arrange
    const mockRelatorio = {
      livro_id: 'LIV-001',
      status: 'INCONSISTENTE',
      resumo: {
        total_paginas: 45,
        paginas_faltantes: 2,
        duplicidades: 1
      },
      lacunas: [
        { tipo: 'PAGINA_FALTANTE', numero: 15, severidade: 'ALTA' },
        { tipo: 'DUPLICIDADE', numero: 30, severidade: 'CRITICA' }
      ]
    };

    component.relatorio = mockRelatorio;
    fixture.detectChanges();

    // Assert
    const totalPaginas = fixture.nativeElement.querySelector('.metrica .valor');
    expect(totalPaginas.textContent).toBe('45');

    const lacunasList = fixture.nativeElement.querySelectorAll('mat-list-item');
    expect(lacunasList.length).toBe(2);

    const statusIcon = fixture.nativeElement.querySelector('mat-icon');
    expect(statusIcon.getAttribute('color')).toBe('warn');
  });
});
```

---

### TC03.02 - Filtro de Lacunas

```typescript
it('CN12-FE: deve filtrar lacunas por tipo', () => {
  // Arrange
  component.lacunas = [
    { tipo: 'PAGINA_FALTANTE', numero: 15 },
    { tipo: 'PAGINA_FALTANTE', numero: 20 },
    { tipo: 'DUPLICIDADE', numero: 30 }
  ];
  fixture.detectChanges();

  // Act - filtrar apenas faltantes
  component.filtroTipo = 'PAGINA_FALTANTE';
  fixture.detectChanges();

  // Assert
  const lacunasFiltradas = component.lacunasFiltradas;
  expect(lacunasFiltradas.length).toBe(2);
  expect(lacunasFiltradas.every(l => l.tipo === 'PAGINA_FALTANTE')).toBe(true);

  // Act - mostrar todos
  component.filtroTipo = 'TODOS';
  expect(component.lacunasFiltradas.length).toBe(3);
});
```

---

### TC03.03 - Timeline Visual

```typescript
describe('TimelineComponent', () => {
  it('CN13-FE: deve gerar timeline com lacunas destacadas', () => {
    // Arrange
    component.paginas = [
      { numero: 1 },
      { numero: 2 },
      { numero: 4 },
      { numero: 5 }
    ];

    // Act
    const timeline = component.gerarTimeline();

    // Assert
    expect(timeline.length).toBe(5); // 1-5

    expect(timeline[0].existe).toBe(true);  // pagina 1
    expect(timeline[1].existe).toBe(true);  // pagina 2
    expect(timeline[2].existe).toBe(false); // pagina 3 - FALTANTE
    expect(timeline[3].existe).toBe(true);  // pagina 4
    expect(timeline[4].existe).toBe(true);  // pagina 5

    expect(timeline[2].classe).toBe('pagina-faltante');
    expect(timeline[2].tooltip).toContain('FALTANTE');
  });
});
```

---

### TC03.04 - Exportar PDF

```typescript
it('CN14-FE: deve exportar relatorio como PDF', fakeAsync(() => {
  // Arrange
  const mockBlob = new Blob(['PDF content'], { type: 'application/pdf' });
  spyOn(component.integridadeService, 'gerarRelatorioPDF').and.returnValue(of(mockBlob));

  spyOn(window.URL, 'createObjectURL').and.returnValue('blob:url');
  const linkSpy = jasmine.createSpyObj('a', ['click']);
  spyOn(document, 'createElement').and.returnValue(linkSpy);

  // Act
  component.exportarPDF();
  tick();

  // Assert
  expect(component.integridadeService.gerarRelatorioPDF).toHaveBeenCalledWith(component.livroId);
  expect(linkSpy.download).toContain('integridade-');
  expect(linkSpy.click).toHaveBeenCalled();
}));
```

---

### TC03.05 - Badge de Lacunas

```typescript
it('CN15-FE: deve exibir badge com total de lacunas', () => {
  // Arrange
  component.livro = {
    id: 'LIV-001',
    codigo: 'A-001',
    totalLacunas: 3
  };
  fixture.detectChanges();

  // Assert
  const badge = fixture.nativeElement.querySelector('[matBadge]');
  expect(badge.getAttribute('matBadge')).toBe('3');
  expect(badge.getAttribute('matBadgeColor')).toBe('warn');

  const icon = fixture.nativeElement.querySelector('mat-icon');
  expect(icon.textContent).toBe('warning');
});
```

---

## TC04 - Wizard de Correcao

### TC04.01 - Navegacao de Passos

```typescript
describe('CorrecaoWizardComponent', () => {
  it('CN16-FE: deve navegar pelos passos do wizard', () => {
    // Arrange
    component.paginaFaltante = 15;
    fixture.detectChanges();

    // Assert - passo inicial
    expect(component.stepper.selectedIndex).toBe(0);

    // Act - avancar para passo 2
    component.tipoCorrecao = 'INSERIR_PAGINA';
    component.stepper.next();
    fixture.detectChanges();

    // Assert
    expect(component.stepper.selectedIndex).toBe(1);

    // Act - avancar para confirmacao
    component.stepper.next();
    fixture.detectChanges();

    // Assert
    expect(component.stepper.selectedIndex).toBe(2);

    const confirmacao = fixture.nativeElement.querySelector('.confirmacao');
    expect(confirmacao.textContent).toContain('Pagina: 15');
    expect(confirmacao.textContent).toContain('INSERIR_PAGINA');
  });
});
```

---

### TC04.02 - Validacao de Campos por Tipo

```typescript
it('CN16-FE: deve validar campos conforme tipo de correcao', () => {
  // Arrange - tipo INSERIR_PAGINA
  component.tipoCorrecao = 'INSERIR_PAGINA';
  fixture.detectChanges();

  // Assert - campo arquivo e obrigatorio
  expect(component.correcaoForm.get('imagem').hasError('required')).toBe(true);

  // Act - tipo MARCAR_BRANCO
  component.tipoCorrecao = 'MARCAR_BRANCO';
  fixture.detectChanges();

  // Assert - campo justificativa e obrigatorio
  expect(component.correcaoForm.get('justificativa').hasError('required')).toBe(true);
});
```

---

### TC04.03 - Dialog de Confirmacao Renumeracao

```typescript
it('CN17-FE: deve exibir dialog de confirmacao para renumeracao', () => {
  // Arrange
  component.tipoCorrecao = 'RENUMERAR';
  component.paginasAfetadas = 10;

  spyOn(component.dialog, 'open').and.returnValue({
    afterClosed: () => of(true)
  } as any);

  // Act
  component.aplicarCorrecao();

  // Assert
  expect(component.dialog.open).toHaveBeenCalled();

  const dialogConfig = (component.dialog.open as jasmine.Spy).calls.mostRecent().args[1];
  expect(dialogConfig.data.paginasAfetadas).toBe(10);
  expect(dialogConfig.data.mensagem).toContain('nao pode ser desfeita');
});
```

---

### TC04.04 - Historico de Auditorias

```typescript
it('CN18-FE: deve exibir historico de auditorias', () => {
  // Arrange
  component.auditorias = [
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
  fixture.detectChanges();

  // Assert
  const auditItems = fixture.nativeElement.querySelectorAll('mat-list-item');
  expect(auditItems.length).toBe(2);

  expect(auditItems[0].textContent).toContain('INSERIR_PAGINA');
  expect(auditItems[0].textContent).toContain('Pagina 15');
  expect(auditItems[0].textContent).toContain('admin@cartorio.com');
});
```

---

### TC04.05 - Erro em Correcao

```typescript
it('CN19-FE: deve exibir erro quando correcao e invalida', fakeAsync(() => {
  // Arrange
  const mockError = {
    error: {
      code: 'INVALID_CORRECTION',
      message: 'Correcao criaria nova inconsistencia',
      details: {
        conflito: 'Pagina 4 ja existe'
      }
    }
  };

  spyOn(component.correcaoService, 'aplicarCorrecao').and.returnValue(throwError(mockError));

  // Act
  component.aplicarCorrecao();
  tick();

  // Assert
  expect(component.erro).toBeTruthy();
  expect(component.erro.message).toBe('Correcao criaria nova inconsistencia');

  fixture.detectChanges();
  const errorElement = fixture.nativeElement.querySelector('.correcao-erro');
  expect(errorElement.textContent).toContain('Correcao Invalida');
  expect(errorElement.textContent).toContain('Pagina 4 ja existe');
}));
```

---

### TC04.06 - Progresso de Correcao em Lote

```typescript
it('CN20-FE: deve exibir progresso ao corrigir em lote', fakeAsync(() => {
  // Arrange
  const lacunas = [
    { tipo: 'PAGINA_FALTANTE', numero: 15 },
    { tipo: 'PAGINA_FALTANTE', numero: 22 },
    { tipo: 'PAGINA_FALTANTE', numero: 30 }
  ];

  spyOn(component.correcaoService, 'corrigirLacuna').and.returnValue(of({ success: true }));

  // Act
  component.corrigirEmLote(lacunas);
  tick();

  // Assert
  expect(component.totalCorrecoes).toBe(3);
  expect(component.progressoCorrecao).toBe(100);
  expect(component.correcoes.every(c => c.status === 'SUCESSO')).toBe(true);

  fixture.detectChanges();
  const progressBar = fixture.nativeElement.querySelector('mat-progress-bar');
  expect(progressBar.getAttribute('value')).toBe('100');
}));
```

---

## TC05 - Responsividade

### TC05.01 - Layout Mobile

```typescript
it('CN21-FE: deve adaptar layout para mobile', () => {
  // Arrange - simular viewport mobile
  Object.defineProperty(window, 'innerWidth', {
    writable: true,
    configurable: true,
    value: 400
  });

  component.ngOnInit();
  fixture.detectChanges();

  // Assert
  const folhasGrid = fixture.nativeElement.querySelector('.folhas-grid');
  const computedStyle = window.getComputedStyle(folhasGrid);
  expect(computedStyle.gridTemplateColumns).toBe('1fr'); // coluna unica

  const timeline = fixture.nativeElement.querySelector('.sequencia-timeline');
  const timelineStyle = window.getComputedStyle(timeline);
  expect(timelineStyle.flexWrap).toBe('wrap');
});
```

---

## Mocks e Fixtures

### Mock de Servicos

```typescript
// mock-paginacao.service.ts

export const mockPaginacaoService = {
  uploadPagina: jasmine.createSpy('uploadPagina').and.returnValue(of({
    success: true,
    pagina: { numero: 1, folha: 1, tipo: 'FRENTE' }
  })),

  listarPaginas: jasmine.createSpy('listarPaginas').and.returnValue(of([
    { numero: 1, folha: 1, tipo: 'FRENTE' },
    { numero: 2, folha: 2, tipo: 'FRENTE' }
  ])),

  validarIntegridade: jasmine.createSpy('validarIntegridade').and.returnValue(of({
    status: 'INTEGRO',
    lacunas: []
  })),

  corrigirPaginacao: jasmine.createSpy('corrigirPaginacao').and.returnValue(of({
    success: true
  }))
};
```

---

## Comandos de Execucao

```bash
# Executar todos os testes de frontend RF072
ng test --include='**/*rf072*.spec.ts'

# Com cobertura
ng test --include='**/*rf072*.spec.ts' --code-coverage

# Apenas componente de upload
ng test --include='**/upload-pagina.component.spec.ts'

# Apenas dashboard de integridade
ng test --include='**/integridade-dashboard.component.spec.ts'

# Watch mode
ng test --include='**/*rf072*.spec.ts' --watch
```

---

## Metricas de Qualidade

| Componente | Cobertura Minima |
|------------|------------------|
| UploadPaginaComponent | 85% |
| FolhaCardComponent | 80% |
| IntegridadeDashboardComponent | 85% |
| CorrecaoWizardComponent | 85% |
| TimelineComponent | 75% |
| Services (mocked) | 90% |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
