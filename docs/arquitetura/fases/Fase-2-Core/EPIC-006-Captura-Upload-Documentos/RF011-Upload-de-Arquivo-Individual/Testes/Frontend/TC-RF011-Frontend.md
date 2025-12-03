# Casos de Teste Frontend - RF011

**RF:** RF011 - Upload de Arquivo Individual
**Camada:** Frontend
**Framework:** Angular + Jasmine/Karma
**Data:** 2025-12-01
**Versao:** 1.0

---

## Indice de Casos de Teste

| ID | Cenario | Componente | Prioridade |
|----|---------|------------|------------|
| TC-RF011-F01 | Renderizacao inicial | UploadComponent | Alta |
| TC-RF011-F02 | Drag and drop valido | UploadComponent | Alta |
| TC-RF011-F03 | Drag and drop formato invalido | UploadComponent | Alta |
| TC-RF011-F04 | Drag and drop arquivo grande | UploadComponent | Alta |
| TC-RF011-F05 | Selecao via botao | UploadComponent | Alta |
| TC-RF011-F06 | Barra de progresso | ProgressBarComponent | Critica |
| TC-RF011-F07 | Feedback sucesso | UploadComponent | Alta |
| TC-RF011-F08 | Feedback erro | UploadComponent | Alta |
| TC-RF011-F09 | Preview PDF | FilePreviewComponent | Media |
| TC-RF011-F10 | Preview imagem | FilePreviewComponent | Media |
| TC-RF011-F11 | Validacao formato cliente | FileValidatorService | Alta |
| TC-RF011-F12 | Validacao tamanho cliente | FileValidatorService | Alta |
| TC-RF011-F13 | Estado botao upload | UploadComponent | Media |
| TC-RF011-F14 | Cancelar upload | UploadComponent | Alta |
| TC-RF011-F15 | Substituir arquivo | FileReplaceComponent | Media |
| TC-RF011-F16 | Responsividade mobile | UploadComponent | Media |
| TC-RF011-F17 | Loading state | UploadComponent | Media |
| TC-RF011-F18 | Integracao servico upload | FileUploadService | Alta |
| TC-RF011-F19 | Tratamento erro HTTP | FileUploadService | Alta |
| TC-RF011-F20 | Formatacao tamanho arquivo | FileSizePipe | Baixa |

---

## TC-RF011-F01: Renderizacao Inicial do Componente

**Cenario:** CN01
**Caso de Uso:** UC01
**Prioridade:** Alta

### Objetivo
Verificar se o componente de upload renderiza corretamente com todos os elementos visuais necessarios.

### Pre-condicoes
```typescript
// Setup do componente
TestBed.configureTestingModule({
  declarations: [UploadComponent],
  imports: [CommonModule, FormsModule],
  providers: [
    { provide: FileUploadService, useClass: MockFileUploadService }
  ]
});

fixture = TestBed.createComponent(UploadComponent);
component = fixture.componentInstance;
```

### Dados de Teste
```typescript
const config = {
  maxFileSize: 52428800, // 50MB
  acceptedFormats: ['.pdf', '.tif', '.tiff', '.jpg', '.jpeg', '.png'],
  multipleFiles: false
};
```

### Passos de Execucao
```typescript
it('deve renderizar componente de upload com elementos visuais', () => {
  // 1. Arrange
  fixture.detectChanges();
  const compiled = fixture.nativeElement;

  // 2. Act
  const dropZone = compiled.querySelector('.drop-zone');
  const selectButton = compiled.querySelector('.select-file-btn');
  const formatText = compiled.querySelector('.format-info');
  const sizeText = compiled.querySelector('.size-info');

  // 3. Assert
  expect(dropZone).toBeTruthy();
  expect(selectButton).toBeTruthy();
  expect(formatText?.textContent).toContain('PDF, TIFF, JPG, PNG');
  expect(sizeText?.textContent).toContain('50MB');
});
```

### Resultado Esperado
```typescript
✓ Zona de drag-drop renderizada
✓ Botao "Selecionar Arquivo" presente
✓ Texto informativo sobre formatos exibido
✓ Texto sobre tamanho maximo exibido
✓ Icone de upload visivel
✓ Sem erros no console
```

### Criterios de Aceite
- [ ] Componente renderizado sem erros
- [ ] Todos elementos visuais presentes
- [ ] Textos informativos corretos
- [ ] Estilos CSS aplicados

---

## TC-RF011-F02: Drag and Drop de Arquivo Valido

**Cenario:** CN02
**Caso de Uso:** UC01-FA01
**Prioridade:** Alta

### Objetivo
Verificar se drag-drop aceita arquivo valido e aplica feedback visual correto.

### Pre-condicoes
```typescript
component = fixture.componentInstance;
fixture.detectChanges();
```

### Dados de Teste
```typescript
const mockFile = new File(
  ['mock content'],
  'documento.pdf',
  { type: 'application/pdf' }
);
Object.defineProperty(mockFile, 'size', { value: 5242880 }); // 5MB
```

### Passos de Execucao
```typescript
it('deve aceitar arquivo valido via drag-drop', () => {
  // 1. Arrange
  const dropZone = fixture.nativeElement.querySelector('.drop-zone');
  const dragEvent = new DragEvent('dragover', {
    dataTransfer: new DataTransfer()
  });
  const dropEvent = new DragEvent('drop', {
    dataTransfer: new DataTransfer()
  });
  dropEvent.dataTransfer?.items.add(mockFile);

  // 2. Act - Drag Over
  dropZone.dispatchEvent(dragEvent);
  fixture.detectChanges();

  // 3. Assert - Drag Over
  expect(dropZone.classList.contains('drag-over')).toBe(true);

  // 4. Act - Drop
  dropZone.dispatchEvent(dropEvent);
  fixture.detectChanges();

  // 5. Assert - Drop
  expect(dropZone.classList.contains('drag-over')).toBe(false);
  expect(component.selectedFile).toBeTruthy();
  expect(component.selectedFile?.name).toBe('documento.pdf');
});
```

### Resultado Esperado
```typescript
✓ Classe 'drag-over' aplicada durante drag
✓ Classe removida apos drop
✓ Arquivo aceito e armazenado
✓ Nome do arquivo correto
✓ Preview iniciado
```

### Criterios de Aceite
- [ ] Feedback visual durante drag
- [ ] Arquivo aceito no drop
- [ ] Preview gerado
- [ ] Sem erros de validacao

---

## TC-RF011-F03: Rejeicao de Formato Invalido

**Cenario:** CN03
**Caso de Uso:** UC01-EX01
**Prioridade:** Alta

### Objetivo
Verificar se drag-drop rejeita arquivo com formato invalido.

### Pre-condicoes
```typescript
component = fixture.componentInstance;
fixture.detectChanges();
```

### Dados de Teste
```typescript
const invalidFile = new File(
  ['mock content'],
  'documento.docx',
  { type: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document' }
);
```

### Passos de Execucao
```typescript
it('deve rejeitar arquivo com formato invalido', () => {
  // 1. Arrange
  const dropZone = fixture.nativeElement.querySelector('.drop-zone');
  const dropEvent = new DragEvent('drop', {
    dataTransfer: new DataTransfer()
  });
  dropEvent.dataTransfer?.items.add(invalidFile);

  // 2. Act
  dropZone.dispatchEvent(dropEvent);
  fixture.detectChanges();

  // 3. Assert
  expect(component.selectedFile).toBeFalsy();
  expect(component.errorMessage).toContain('Formato nao suportado');

  const errorElement = fixture.nativeElement.querySelector('.error-message');
  expect(errorElement).toBeTruthy();
  expect(errorElement?.textContent).toContain('PDF, TIFF, JPG ou PNG');
});
```

### Resultado Esperado
```typescript
✓ Arquivo rejeitado
✓ Mensagem de erro exibida
✓ Classe CSS 'error' aplicada
✓ selectedFile permanece null
```

### Criterios de Aceite
- [ ] Validacao executada
- [ ] Mensagem de erro correta
- [ ] Arquivo nao aceito
- [ ] Feedback visual de erro

---

## TC-RF011-F04: Rejeicao de Arquivo Muito Grande

**Cenario:** CN04
**Caso de Uso:** UC01-EX02
**Prioridade:** Alta

### Objetivo
Verificar se drag-drop rejeita arquivo maior que 50MB.

### Pre-condicoes
```typescript
component = fixture.componentInstance;
fixture.detectChanges();
```

### Dados de Teste
```typescript
const largeFile = new File(
  ['mock content'],
  'arquivo_grande.pdf',
  { type: 'application/pdf' }
);
Object.defineProperty(largeFile, 'size', { value: 52428801 }); // 50MB + 1
```

### Passos de Execucao
```typescript
it('deve rejeitar arquivo maior que 50MB', () => {
  // 1. Arrange
  const dropZone = fixture.nativeElement.querySelector('.drop-zone');
  const dropEvent = new DragEvent('drop', {
    dataTransfer: new DataTransfer()
  });
  dropEvent.dataTransfer?.items.add(largeFile);

  // 2. Act
  dropZone.dispatchEvent(dropEvent);
  fixture.detectChanges();

  // 3. Assert
  expect(component.selectedFile).toBeFalsy();
  expect(component.errorMessage).toContain('Tamanho excede limite');
  expect(component.errorMessage).toContain('50MB');

  const errorElement = fixture.nativeElement.querySelector('.error-message');
  expect(errorElement).toBeTruthy();
});
```

### Resultado Esperado
```typescript
✓ Validacao de tamanho executada
✓ Arquivo rejeitado
✓ Mensagem de erro exibida
✓ Icone de erro presente
```

### Criterios de Aceite
- [ ] Tamanho validado corretamente
- [ ] Mensagem de erro apropriada
- [ ] Arquivo nao aceito
- [ ] Limite de 50MB respeitado

---

## TC-RF011-F05: Selecao de Arquivo via Botao

**Cenario:** CN05
**Caso de Uso:** UC01
**Prioridade:** Alta

### Objetivo
Verificar se selecao de arquivo via botao funciona corretamente.

### Pre-condicoes
```typescript
component = fixture.componentInstance;
fixture.detectChanges();
```

### Dados de Teste
```typescript
const mockFile = new File(
  ['mock content'],
  'contrato.pdf',
  { type: 'application/pdf' }
);
Object.defineProperty(mockFile, 'size', { value: 2097152 }); // 2MB
```

### Passos de Execucao
```typescript
it('deve aceitar arquivo via selecao de botao', () => {
  // 1. Arrange
  const fileInput = fixture.nativeElement.querySelector('input[type="file"]');
  const selectButton = fixture.nativeElement.querySelector('.select-file-btn');

  // 2. Act - Click button
  selectButton.click();

  // Simulate file selection
  const fileList = {
    0: mockFile,
    length: 1,
    item: (index: number) => mockFile
  };
  Object.defineProperty(fileInput, 'files', {
    value: fileList,
    writable: false
  });

  fileInput.dispatchEvent(new Event('change'));
  fixture.detectChanges();

  // 3. Assert
  expect(component.selectedFile).toBeTruthy();
  expect(component.selectedFile?.name).toBe('contrato.pdf');
  expect(component.formattedSize).toBe('2.00 MB');

  const uploadButton = fixture.nativeElement.querySelector('.upload-btn');
  expect(uploadButton.disabled).toBe(false);
});
```

### Resultado Esperado
```typescript
✓ Input file disparado
✓ Arquivo aceito
✓ Nome exibido corretamente
✓ Tamanho formatado: "2.00 MB"
✓ Botao upload habilitado
```

### Criterios de Aceite
- [ ] Botao selecionar funcional
- [ ] Arquivo aceito
- [ ] Informacoes exibidas
- [ ] Botao upload ativado

---

## TC-RF011-F06: Barra de Progresso Durante Upload

**Cenario:** CN06
**Caso de Uso:** UC01
**Prioridade:** Critica

### Objetivo
Verificar se barra de progresso e exibida e atualizada corretamente.

### Pre-condicoes
```typescript
component = fixture.componentInstance;
component.selectedFile = mockFile;
fixture.detectChanges();
```

### Dados de Teste
```typescript
const uploadProgress$ = new Subject<number>();
spyOn(fileUploadService, 'uploadFile').and.returnValue(uploadProgress$);
```

### Passos de Execucao
```typescript
it('deve exibir e atualizar barra de progresso', fakeAsync(() => {
  // 1. Arrange
  const uploadButton = fixture.nativeElement.querySelector('.upload-btn');

  // 2. Act - Start upload
  uploadButton.click();
  fixture.detectChanges();

  // 3. Assert - Progress at 0%
  let progressBar = fixture.nativeElement.querySelector('.progress-bar');
  expect(progressBar).toBeTruthy();
  expect(component.uploadProgress).toBe(0);

  // 4. Act - Update to 50%
  uploadProgress$.next(50);
  tick(100);
  fixture.detectChanges();

  // 5. Assert - Progress at 50%
  progressBar = fixture.nativeElement.querySelector('.progress-bar');
  expect(progressBar.style.width).toBe('50%');
  expect(component.uploadProgress).toBe(50);

  // 6. Act - Complete
  uploadProgress$.next(100);
  uploadProgress$.complete();
  tick(100);
  fixture.detectChanges();

  // 7. Assert - Complete
  expect(component.uploadProgress).toBe(100);
  expect(component.uploadStatus).toBe('completed');
}));
```

### Resultado Esperado
```typescript
✓ Barra renderizada ao iniciar upload
✓ Progresso atualizado corretamente
✓ Percentual exibido
✓ Status "Enviando..." mostrado
✓ Status "Concluido" ao final
```

### Criterios de Aceite
- [ ] Barra de progresso funcional
- [ ] Atualizacoes em tempo real
- [ ] Percentual correto
- [ ] Status sincronizado

---

## TC-RF011-F07: Feedback Visual de Sucesso

**Cenario:** CN08
**Caso de Uso:** UC01
**Prioridade:** Alta

### Objetivo
Verificar se feedback de sucesso e exibido apos upload completo.

### Pre-condicoes
```typescript
component = fixture.componentInstance;
component.selectedFile = mockFile;
```

### Dados de Teste
```typescript
const successResponse = {
  success: true,
  fileId: 'abc123',
  message: 'Upload concluido com sucesso'
};
```

### Passos de Execucao
```typescript
it('deve exibir feedback de sucesso apos upload', fakeAsync(() => {
  // 1. Arrange
  spyOn(fileUploadService, 'uploadFile').and.returnValue(
    of(successResponse).pipe(delay(100))
  );

  // 2. Act
  component.startUpload();
  tick(100);
  fixture.detectChanges();

  // 3. Assert
  const successIcon = fixture.nativeElement.querySelector('.success-icon');
  const successMessage = fixture.nativeElement.querySelector('.success-message');

  expect(successIcon).toBeTruthy();
  expect(successMessage?.textContent).toContain('Upload concluido com sucesso');
  expect(component.uploadStatus).toBe('success');

  const progressBar = fixture.nativeElement.querySelector('.progress-bar');
  expect(progressBar.classList.contains('success')).toBe(true);
}));
```

### Resultado Esperado
```typescript
✓ Icone de sucesso exibido
✓ Mensagem de sucesso correta
✓ Classe CSS 'success' aplicada
✓ Animacao de checkmark executada
✓ Barra verde
```

### Criterios de Aceite
- [ ] Feedback visual presente
- [ ] Mensagem apropriada
- [ ] Estilos corretos
- [ ] Status atualizado

---

## TC-RF011-F08: Feedback Visual de Erro

**Cenario:** CN09
**Caso de Uso:** UC01-EX03
**Prioridade:** Alta

### Objetivo
Verificar se feedback de erro e exibido em caso de falha.

### Pre-condicoes
```typescript
component = fixture.componentInstance;
component.selectedFile = mockFile;
```

### Dados de Teste
```typescript
const errorResponse = {
  success: false,
  error: 'NETWORK_ERROR',
  message: 'Falha na conexao. Tente novamente.'
};
```

### Passos de Execucao
```typescript
it('deve exibir feedback de erro em falha de upload', fakeAsync(() => {
  // 1. Arrange
  spyOn(fileUploadService, 'uploadFile').and.returnValue(
    throwError(() => errorResponse)
  );

  // 2. Act
  component.startUpload();
  tick(100);
  fixture.detectChanges();

  // 3. Assert
  const errorIcon = fixture.nativeElement.querySelector('.error-icon');
  const errorMessage = fixture.nativeElement.querySelector('.error-message');
  const retryButton = fixture.nativeElement.querySelector('.retry-btn');

  expect(errorIcon).toBeTruthy();
  expect(errorMessage?.textContent).toContain('Falha na conexao');
  expect(retryButton).toBeTruthy();
  expect(component.uploadStatus).toBe('error');

  const progressBar = fixture.nativeElement.querySelector('.progress-bar');
  expect(progressBar.classList.contains('error')).toBe(true);
}));
```

### Resultado Esperado
```typescript
✓ Icone de erro exibido
✓ Mensagem de erro correta
✓ Botao "Tentar Novamente" presente
✓ Classe CSS 'error' aplicada
✓ Barra vermelha
```

### Criterios de Aceite
- [ ] Erro capturado
- [ ] Feedback apropriado
- [ ] Opcao de retry disponivel
- [ ] Estilos de erro aplicados

---

## TC-RF011-F09: Preview de Arquivo PDF

**Cenario:** CN10
**Caso de Uso:** UC01
**Prioridade:** Media

### Objetivo
Verificar se preview de PDF e gerado e exibido corretamente.

### Pre-condicoes
```typescript
component = fixture.componentInstance;
```

### Dados de Teste
```typescript
const pdfFile = new File(
  ['mock pdf content'],
  'documento.pdf',
  { type: 'application/pdf' }
);
```

### Passos de Execucao
```typescript
it('deve gerar e exibir preview de PDF', fakeAsync(() => {
  // 1. Arrange
  spyOn(filePreviewService, 'generatePreview').and.returnValue(
    of('blob:http://localhost:4200/abc-123')
  );

  // 2. Act
  component.onFileSelected(pdfFile);
  tick(100);
  fixture.detectChanges();

  // 3. Assert
  const previewContainer = fixture.nativeElement.querySelector('.file-preview');
  const pdfIcon = fixture.nativeElement.querySelector('.pdf-icon');
  const fileName = fixture.nativeElement.querySelector('.file-name');

  expect(previewContainer).toBeTruthy();
  expect(pdfIcon).toBeTruthy();
  expect(fileName?.textContent).toBe('documento.pdf');
  expect(component.previewUrl).toBeTruthy();
}));
```

### Resultado Esperado
```typescript
✓ Preview gerado
✓ Thumbnail exibido
✓ Icone PDF presente
✓ Nome do arquivo correto
```

### Criterios de Aceite
- [ ] Preview renderizado
- [ ] Icone apropriado
- [ ] Informacoes corretas
- [ ] Sem erros de geracao

---

## TC-RF011-F10: Preview de Arquivo de Imagem

**Cenario:** CN11
**Caso de Uso:** UC01
**Prioridade:** Media

### Objetivo
Verificar se preview de imagem e exibido corretamente.

### Pre-condicoes
```typescript
component = fixture.componentInstance;
```

### Dados de Teste
```typescript
const imageFile = new File(
  ['mock image content'],
  'foto.jpg',
  { type: 'image/jpeg' }
);
```

### Passos de Execucao
```typescript
it('deve exibir preview de imagem', fakeAsync(() => {
  // 1. Arrange
  const mockUrl = 'blob:http://localhost:4200/xyz-789';
  spyOn(window.URL, 'createObjectURL').and.returnValue(mockUrl);

  // 2. Act
  component.onFileSelected(imageFile);
  tick(100);
  fixture.detectChanges();

  // 3. Assert
  const previewImage = fixture.nativeElement.querySelector('.preview-image');
  const fileName = fixture.nativeElement.querySelector('.file-name');

  expect(previewImage).toBeTruthy();
  expect(previewImage.src).toContain(mockUrl);
  expect(fileName?.textContent).toBe('foto.jpg');
}));
```

### Resultado Esperado
```typescript
✓ Imagem renderizada
✓ Proporcao mantida
✓ Nome exibido
✓ Preview responsivo
```

### Criterios de Aceite
- [ ] Imagem carregada
- [ ] Dimensoes corretas
- [ ] Sem distorcao
- [ ] Nome correto

---

## TC-RF011-F11: Validacao de Formato no Cliente

**Cenario:** CN12
**Caso de Uso:** UC01-EX01
**Prioridade:** Alta

### Objetivo
Testar servico de validacao de formato de arquivo.

### Pre-condicoes
```typescript
TestBed.configureTestingModule({
  providers: [FileValidatorService]
});
validator = TestBed.inject(FileValidatorService);
```

### Dados de Teste
```typescript
const validFiles = [
  new File([''], 'doc.pdf', { type: 'application/pdf' }),
  new File([''], 'img.jpg', { type: 'image/jpeg' }),
  new File([''], 'scan.tiff', { type: 'image/tiff' }),
  new File([''], 'photo.png', { type: 'image/png' })
];

const invalidFiles = [
  new File([''], 'doc.docx', { type: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document' }),
  new File([''], 'video.mp4', { type: 'video/mp4' }),
  new File([''], 'audio.mp3', { type: 'audio/mpeg' })
];
```

### Passos de Execucao
```typescript
it('deve validar formatos de arquivo corretamente', () => {
  // 1. Test valid files
  validFiles.forEach(file => {
    const result = validator.validateFormat(file);
    expect(result.valid).toBe(true);
    expect(result.error).toBeUndefined();
  });

  // 2. Test invalid files
  invalidFiles.forEach(file => {
    const result = validator.validateFormat(file);
    expect(result.valid).toBe(false);
    expect(result.error).toBeTruthy();
    expect(result.error).toContain('Formato nao suportado');
  });
});
```

### Resultado Esperado
```typescript
✓ PDF validado como valido
✓ JPG validado como valido
✓ TIFF validado como valido
✓ PNG validado como valido
✓ DOCX rejeitado
✓ MP4 rejeitado
✓ Mensagens de erro apropriadas
```

### Criterios de Aceite
- [ ] Formatos validos aceitos
- [ ] Formatos invalidos rejeitados
- [ ] Mensagens corretas
- [ ] Validacao consistente

---

## TC-RF011-F12: Validacao de Tamanho no Cliente

**Cenario:** CN13
**Caso de Uso:** UC01-EX02
**Prioridade:** Alta

### Objetivo
Testar servico de validacao de tamanho de arquivo.

### Pre-condicoes
```typescript
validator = TestBed.inject(FileValidatorService);
```

### Dados de Teste
```typescript
const testFiles = [
  { name: 'pequeno.pdf', size: 1048576, valid: true },      // 1MB
  { name: 'medio.pdf', size: 26214400, valid: true },       // 25MB
  { name: 'exato.pdf', size: 52428800, valid: true },       // 50MB
  { name: 'grande.pdf', size: 52428801, valid: false }      // 50MB + 1
];
```

### Passos de Execucao
```typescript
it('deve validar tamanho de arquivo corretamente', () => {
  testFiles.forEach(testCase => {
    // 1. Arrange
    const file = new File([''], testCase.name, { type: 'application/pdf' });
    Object.defineProperty(file, 'size', { value: testCase.size });

    // 2. Act
    const result = validator.validateSize(file, 52428800);

    // 3. Assert
    expect(result.valid).toBe(testCase.valid);
    if (!testCase.valid) {
      expect(result.error).toContain('Tamanho excede limite');
      expect(result.error).toContain('50MB');
    }
  });
});
```

### Resultado Esperado
```typescript
✓ 1MB aceito
✓ 25MB aceito
✓ 50MB exato aceito
✓ 50MB + 1 byte rejeitado
✓ Mensagem de erro correta
```

### Criterios de Aceite
- [ ] Limite respeitado
- [ ] Validacao precisa
- [ ] Mensagens apropriadas
- [ ] Edge cases tratados

---

## TC-RF011-F13: Estados do Botao Upload

**Cenario:** CN14, CN15
**Caso de Uso:** UC01
**Prioridade:** Media

### Objetivo
Verificar estados desabilitado/habilitado do botao upload.

### Pre-condicoes
```typescript
component = fixture.componentInstance;
fixture.detectChanges();
```

### Dados de Teste
```typescript
const validFile = new File([''], 'doc.pdf', { type: 'application/pdf' });
```

### Passos de Execucao
```typescript
it('deve gerenciar estados do botao upload', () => {
  // 1. Assert - Initial disabled state
  let uploadButton = fixture.nativeElement.querySelector('.upload-btn');
  expect(uploadButton.disabled).toBe(true);
  expect(uploadButton.classList.contains('disabled')).toBe(true);

  // 2. Act - Select file
  component.onFileSelected(validFile);
  fixture.detectChanges();

  // 3. Assert - Enabled state
  uploadButton = fixture.nativeElement.querySelector('.upload-btn');
  expect(uploadButton.disabled).toBe(false);
  expect(uploadButton.classList.contains('enabled')).toBe(true);

  // 4. Act - Start upload
  component.startUpload();
  fixture.detectChanges();

  // 5. Assert - Disabled during upload
  uploadButton = fixture.nativeElement.querySelector('.upload-btn');
  expect(uploadButton.disabled).toBe(true);
});
```

### Resultado Esperado
```typescript
✓ Botao desabilitado inicialmente
✓ Botao habilitado com arquivo
✓ Botao desabilitado durante upload
✓ Classes CSS corretas
```

### Criterios de Aceite
- [ ] Estados corretos
- [ ] Transicoes funcionais
- [ ] Estilos aplicados
- [ ] UX consistente

---

## TC-RF011-F14: Cancelar Upload em Andamento

**Cenario:** CN16
**Caso de Uso:** UC05
**Prioridade:** Alta

### Objetivo
Verificar se cancelamento de upload funciona corretamente.

### Pre-condicoes
```typescript
component = fixture.componentInstance;
component.selectedFile = mockFile;
```

### Dados de Teste
```typescript
const uploadProgress$ = new Subject<number>();
spyOn(fileUploadService, 'uploadFile').and.returnValue(uploadProgress$);
spyOn(fileUploadService, 'cancelUpload');
```

### Passos de Execucao
```typescript
it('deve cancelar upload em andamento', fakeAsync(() => {
  // 1. Arrange - Start upload
  component.startUpload();
  uploadProgress$.next(30);
  tick(100);
  fixture.detectChanges();

  // 2. Act - Click cancel
  const cancelButton = fixture.nativeElement.querySelector('.cancel-btn');
  cancelButton.click();
  fixture.detectChanges();

  // 3. Assert - Confirmation modal
  const confirmModal = fixture.nativeElement.querySelector('.confirm-modal');
  expect(confirmModal).toBeTruthy();

  // 4. Act - Confirm cancellation
  const confirmButton = fixture.nativeElement.querySelector('.confirm-cancel-btn');
  confirmButton.click();
  tick(100);
  fixture.detectChanges();

  // 5. Assert - Upload cancelled
  expect(fileUploadService.cancelUpload).toHaveBeenCalled();
  expect(component.uploadStatus).toBe('cancelled');

  const cancelMessage = fixture.nativeElement.querySelector('.cancel-message');
  expect(cancelMessage?.textContent).toContain('Upload cancelado');
}));
```

### Resultado Esperado
```typescript
✓ Modal de confirmacao exibido
✓ Upload cancelado apos confirmacao
✓ Barra de progresso removida
✓ Mensagem de cancelamento
✓ Arquivo removido da lista
```

### Criterios de Aceite
- [ ] Cancelamento funcional
- [ ] Confirmacao solicitada
- [ ] Upload interrompido
- [ ] Interface limpa

---

## TC-RF011-F15: Substituir Arquivo Existente

**Cenario:** CN17
**Caso de Uso:** UC04
**Prioridade:** Media

### Objetivo
Verificar fluxo de substituicao de arquivo.

### Pre-condicoes
```typescript
component = fixture.componentInstance;
component.existingFile = {
  id: 'file-123',
  name: 'documento_v1.pdf'
};
```

### Dados de Teste
```typescript
const newFile = new File([''], 'documento_v2.pdf', { type: 'application/pdf' });
```

### Passos de Execucao
```typescript
it('deve exibir modal de confirmacao ao substituir arquivo', () => {
  // 1. Arrange
  fixture.detectChanges();

  // 2. Act - Click replace
  const replaceButton = fixture.nativeElement.querySelector('.replace-file-btn');
  replaceButton.click();
  fixture.detectChanges();

  // 3. Assert - Warning modal
  const warningModal = fixture.nativeElement.querySelector('.warning-modal');
  const warningText = fixture.nativeElement.querySelector('.warning-text');

  expect(warningModal).toBeTruthy();
  expect(warningText?.textContent).toContain('versao anterior sera mantida no historico');

  // 4. Assert - Buttons
  const cancelBtn = fixture.nativeElement.querySelector('.modal-cancel-btn');
  const confirmBtn = fixture.nativeElement.querySelector('.modal-confirm-btn');

  expect(cancelBtn).toBeTruthy();
  expect(confirmBtn).toBeTruthy();
  expect(confirmBtn?.textContent).toContain('Substituir');
});
```

### Resultado Esperado
```typescript
✓ Modal de alerta exibido
✓ Texto de advertencia correto
✓ Botoes "Cancelar" e "Substituir"
✓ Icone de alerta presente
```

### Criterios de Aceite
- [ ] Modal renderizado
- [ ] Advertencia clara
- [ ] Opcoes disponiveis
- [ ] UX intuitiva

---

## TC-RF011-F16: Responsividade Mobile

**Cenario:** CN18
**Caso de Uso:** UC01
**Prioridade:** Media

### Objetivo
Verificar responsividade do componente em viewport mobile.

### Pre-condicoes
```typescript
// Simular viewport mobile
Object.defineProperty(window, 'innerWidth', { value: 375, writable: true });
Object.defineProperty(window, 'innerHeight', { value: 667, writable: true });
window.dispatchEvent(new Event('resize'));
```

### Dados de Teste
```typescript
const viewport = { width: 375, height: 667 };
```

### Passos de Execucao
```typescript
it('deve ser responsivo em dispositivos moveis', () => {
  // 1. Arrange
  fixture.detectChanges();

  // 2. Assert - Layout
  const dropZone = fixture.nativeElement.querySelector('.drop-zone');
  const selectButton = fixture.nativeElement.querySelector('.select-file-btn');

  const dropZoneStyles = window.getComputedStyle(dropZone);
  const buttonStyles = window.getComputedStyle(selectButton);

  // 3. Assert - Drop zone
  expect(dropZone.offsetWidth).toBeLessThanOrEqual(375);
  expect(dropZoneStyles.display).not.toBe('none');

  // 4. Assert - Button size (touch-friendly)
  expect(parseInt(buttonStyles.height)).toBeGreaterThanOrEqual(44);

  // 5. Assert - No horizontal scroll
  expect(document.body.scrollWidth).toBeLessThanOrEqual(375);
});
```

### Resultado Esperado
```typescript
✓ Layout adaptado para mobile
✓ Zona de upload visivel
✓ Botoes >= 44px altura
✓ Textos legiveis
✓ Sem scroll horizontal
```

### Criterios de Aceite
- [ ] Interface responsiva
- [ ] Touch-friendly
- [ ] Sem quebras de layout
- [ ] Textos sem truncamento

---

## TC-RF011-F17: Loading State Durante Upload

**Cenario:** CN20
**Caso de Uso:** UC01
**Prioridade:** Media

### Objetivo
Verificar estado de loading durante upload.

### Pre-condicoes
```typescript
component = fixture.componentInstance;
component.selectedFile = mockFile;
```

### Dados de Teste
```typescript
const uploadDelay = 1000; // 1 segundo
```

### Passos de Execucao
```typescript
it('deve exibir estado de loading durante upload', fakeAsync(() => {
  // 1. Arrange
  spyOn(fileUploadService, 'uploadFile').and.returnValue(
    of({ progress: 100 }).pipe(delay(uploadDelay))
  );

  // 2. Act
  component.startUpload();
  fixture.detectChanges();

  // 3. Assert - Loading state
  const spinner = fixture.nativeElement.querySelector('.loading-spinner');
  const uploadButton = fixture.nativeElement.querySelector('.upload-btn');
  const statusText = fixture.nativeElement.querySelector('.upload-status');
  const dropZone = fixture.nativeElement.querySelector('.drop-zone');

  expect(spinner).toBeTruthy();
  expect(uploadButton.disabled).toBe(true);
  expect(statusText?.textContent).toContain('Enviando');
  expect(dropZone.classList.contains('disabled')).toBe(true);

  // 4. Act - Complete upload
  tick(uploadDelay);
  fixture.detectChanges();

  // 5. Assert - Loading finished
  const spinnerAfter = fixture.nativeElement.querySelector('.loading-spinner');
  expect(spinnerAfter).toBeFalsy();
}));
```

### Resultado Esperado
```typescript
✓ Spinner visivel
✓ Botoes desabilitados
✓ Texto "Enviando..." exibido
✓ Overlay na zona de upload
✓ Cursor wait/progress
```

### Criterios de Aceite
- [ ] Loading state ativo
- [ ] Interface bloqueada
- [ ] Feedback visual
- [ ] Estado limpo apos upload

---

## TC-RF011-F18: Integracao com Servico de Upload

**Cenario:** CN06
**Caso de Uso:** UC01
**Prioridade:** Alta

### Objetivo
Testar integracao entre componente e servico de upload.

### Pre-condicoes
```typescript
TestBed.configureTestingModule({
  imports: [HttpClientTestingModule],
  providers: [FileUploadService]
});
service = TestBed.inject(FileUploadService);
httpMock = TestBed.inject(HttpTestingController);
```

### Dados de Teste
```typescript
const mockFile = new File(['content'], 'test.pdf', { type: 'application/pdf' });
const expectedResponse = {
  success: true,
  fileId: 'file-123',
  url: '/files/file-123'
};
```

### Passos de Execucao
```typescript
it('deve integrar com servico de upload', fakeAsync(() => {
  // 1. Arrange
  let uploadResult: any;

  // 2. Act
  service.uploadFile(mockFile).subscribe(result => {
    uploadResult = result;
  });

  // 3. Assert - HTTP request
  const req = httpMock.expectOne('/api/files/upload');
  expect(req.request.method).toBe('POST');
  expect(req.request.body instanceof FormData).toBe(true);

  // 4. Act - Respond
  req.flush(expectedResponse);
  tick();

  // 5. Assert - Response
  expect(uploadResult).toEqual(expectedResponse);

  httpMock.verify();
}));
```

### Resultado Esperado
```typescript
✓ Request HTTP enviado
✓ FormData criado corretamente
✓ Endpoint correto
✓ Response processado
✓ Observable completo
```

### Criterios de Aceite
- [ ] Integracao funcional
- [ ] Request correto
- [ ] Response tratado
- [ ] Sem memory leaks

---

## TC-RF011-F19: Tratamento de Erro HTTP

**Cenario:** CN09
**Caso de Uso:** UC01-EX03
**Prioridade:** Alta

### Objetivo
Testar tratamento de erros HTTP no servico.

### Pre-condicoes
```typescript
service = TestBed.inject(FileUploadService);
httpMock = TestBed.inject(HttpTestingController);
```

### Dados de Teste
```typescript
const mockFile = new File(['content'], 'test.pdf', { type: 'application/pdf' });
const errorResponse = {
  status: 500,
  statusText: 'Internal Server Error',
  error: { message: 'Upload failed' }
};
```

### Passos de Execucao
```typescript
it('deve tratar erros HTTP corretamente', fakeAsync(() => {
  // 1. Arrange
  let errorResult: any;

  // 2. Act
  service.uploadFile(mockFile).subscribe({
    next: () => fail('should have failed'),
    error: (error) => {
      errorResult = error;
    }
  });

  // 3. Assert - HTTP request
  const req = httpMock.expectOne('/api/files/upload');

  // 4. Act - Error response
  req.flush(errorResponse.error, {
    status: errorResponse.status,
    statusText: errorResponse.statusText
  });
  tick();

  // 5. Assert - Error handled
  expect(errorResult).toBeTruthy();
  expect(errorResult.status).toBe(500);

  httpMock.verify();
}));
```

### Resultado Esperado
```typescript
✓ Erro capturado
✓ Status code correto
✓ Mensagem de erro disponivel
✓ Observable em erro
✓ Sem uncaught exceptions
```

### Criterios de Aceite
- [ ] Erros tratados
- [ ] Informacoes preservadas
- [ ] Observable completo
- [ ] Sem vazamentos

---

## TC-RF011-F20: Formatacao de Tamanho de Arquivo

**Cenario:** CN05
**Caso de Uso:** UC01
**Prioridade:** Baixa

### Objetivo
Testar pipe de formatacao de tamanho de arquivo.

### Pre-condicoes
```typescript
pipe = new FileSizePipe();
```

### Dados de Teste
```typescript
const testCases = [
  { bytes: 0, expected: '0 Bytes' },
  { bytes: 1024, expected: '1.00 KB' },
  { bytes: 1048576, expected: '1.00 MB' },
  { bytes: 1073741824, expected: '1.00 GB' },
  { bytes: 2097152, expected: '2.00 MB' },
  { bytes: 52428800, expected: '50.00 MB' }
];
```

### Passos de Execucao
```typescript
it('deve formatar tamanho de arquivo corretamente', () => {
  testCases.forEach(testCase => {
    // Act
    const result = pipe.transform(testCase.bytes);

    // Assert
    expect(result).toBe(testCase.expected);
  });
});
```

### Resultado Esperado
```typescript
✓ 0 bytes = "0 Bytes"
✓ 1 KB = "1.00 KB"
✓ 1 MB = "1.00 MB"
✓ 1 GB = "1.00 GB"
✓ 2 MB = "2.00 MB"
✓ 50 MB = "50.00 MB"
```

### Criterios de Aceite
- [ ] Formatacao correta
- [ ] Casas decimais apropriadas
- [ ] Unidades corretas
- [ ] Edge cases tratados

---

## Configuracao de Testes

### karma.conf.js
```javascript
module.exports = function(config) {
  config.set({
    basePath: '',
    frameworks: ['jasmine', '@angular-devkit/build-angular'],
    plugins: [
      require('karma-jasmine'),
      require('karma-chrome-launcher'),
      require('karma-jasmine-html-reporter'),
      require('karma-coverage')
    ],
    client: {
      jasmine: {
        random: false
      },
      clearContext: false
    },
    jasmineHtmlReporter: {
      suppressAll: true
    },
    coverageReporter: {
      dir: require('path').join(__dirname, './coverage/ged-frontend'),
      subdir: '.',
      reporters: [
        { type: 'html' },
        { type: 'text-summary' },
        { type: 'lcovonly' }
      ],
      check: {
        global: {
          statements: 80,
          branches: 80,
          functions: 80,
          lines: 80
        }
      }
    },
    reporters: ['progress', 'kjhtml', 'coverage'],
    port: 9876,
    colors: true,
    logLevel: config.LOG_INFO,
    autoWatch: true,
    browsers: ['Chrome', 'ChromeHeadless'],
    singleRun: false,
    restartOnFileChange: true
  });
};
```

### test.ts
```typescript
import 'zone.js';
import 'zone.js/testing';
import { getTestBed } from '@angular/core/testing';
import {
  BrowserDynamicTestingModule,
  platformBrowserDynamicTesting
} from '@angular/platform-browser-dynamic/testing';

getTestBed().initTestEnvironment(
  BrowserDynamicTestingModule,
  platformBrowserDynamicTesting(),
);
```

---

## Metricas de Qualidade

| Metrica | Valor Esperado |
|---------|----------------|
| Cobertura de Codigo | >= 90% |
| Testes Passando | 100% |
| Tempo de Execucao | < 30 segundos |
| Sem Warnings | 0 |
| Sem Erros Console | 0 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial com 20 casos de teste frontend |
