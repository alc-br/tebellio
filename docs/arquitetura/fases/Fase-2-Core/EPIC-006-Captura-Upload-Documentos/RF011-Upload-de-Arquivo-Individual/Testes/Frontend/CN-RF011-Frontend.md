# Cenarios de Teste Frontend - RF011

**RF:** RF011 - Upload de Arquivo Individual
**Camada:** Frontend
**Framework:** Angular + Jasmine/Karma
**Data:** 2025-12-01
**Versao:** 1.0

---

## Objetivo

Validar a interface de usuario, interacoes drag-drop, validacoes visuais, barra de progresso e integracao com API mockada para upload de arquivo individual.

---

## Escopo dos Testes Frontend

### Incluido
- Renderizacao de componentes
- Drag and drop de arquivos
- Validacao visual de formatos
- Validacao visual de tamanhos
- Barra de progresso
- Feedback visual de sucesso/erro
- Integracao com servicos mockados
- Estados de loading/disabled
- Responsividade basica

### Excluido
- Validacao real de arquivos (backend)
- Processamento de arquivos
- Armazenamento
- OCR
- Testes E2E completos

---

## CN01 - Renderizacao da Area de Upload

**Caso de Uso:** UC01 - Fazer Upload de Arquivo

### Descricao
Verifica se componente de upload renderiza corretamente com todos elementos visuais.

### Pre-condicoes
- Usuario autenticado (mockado)
- Componente montado

### Dados de Entrada
```typescript
{
  userPermissions: ['UPLOAD_FILE'],
  maxFileSize: 52428800, // 50MB
  acceptedFormats: ['.pdf', '.tif', '.tiff', '.jpg', '.jpeg', '.png']
}
```

### Passos
1. Renderizar componente de upload
2. Verificar zona de drag-drop visivel
3. Verificar botao "Selecionar Arquivo" visivel
4. Verificar texto informativo sobre formatos
5. Verificar texto sobre tamanho maximo
6. Verificar icone de upload presente

### Resultado Esperado
- Zona de upload renderizada
- Elementos visuais presentes
- Textos informativos corretos
- Sem erros de console

### Pos-condicoes
- Componente pronto para interacao

### Criterios de Aceite
- [ ] Zona de drag-drop visivel
- [ ] Botao selecionar arquivo presente
- [ ] Texto "Formatos: PDF, TIFF, JPG, PNG" exibido
- [ ] Texto "Tamanho maximo: 50MB" exibido
- [ ] Sem warnings no console

---

## CN02 - Drag and Drop - Arquivo Valido

**Caso de Uso:** UC01 - Fazer Upload de Arquivo (FA01)

### Descricao
Verifica se drag-drop aceita arquivo valido e exibe feedback visual.

### Pre-condicoes
- Componente renderizado
- Arquivo PDF 5MB preparado (mock)

### Dados de Entrada
```typescript
{
  file: new File(['mock'], 'documento.pdf', { type: 'application/pdf' }),
  size: 5242880 // 5MB
}
```

### Passos
1. Simular drag de arquivo sobre zona
2. Verificar classe CSS 'drag-over' aplicada
3. Simular drop do arquivo
4. Verificar arquivo aceito
5. Verificar classe 'drag-over' removida
6. Verificar preview exibido

### Resultado Esperado
- Feedback visual durante drag
- Arquivo aceito no drop
- Preview do arquivo exibido
- Nome do arquivo correto

### Pos-condicoes
- Arquivo na lista de upload
- Preview visivel

### Criterios de Aceite
- [ ] Classe 'drag-over' aplicada durante drag
- [ ] Classe removida apos drop
- [ ] Arquivo adicionado a lista
- [ ] Nome do arquivo exibido
- [ ] Preview renderizado

---

## CN03 - Drag and Drop - Formato Invalido

**Caso de Uso:** UC01 - Fazer Upload de Arquivo (EX01)

### Descricao
Verifica se drag-drop rejeita arquivo com formato invalido e exibe mensagem de erro.

### Pre-condicoes
- Componente renderizado

### Dados de Entrada
```typescript
{
  file: new File(['mock'], 'documento.docx', { type: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document' }),
  size: 1048576 // 1MB
}
```

### Passos
1. Simular drag de arquivo DOCX
2. Simular drop do arquivo
3. Verificar validacao de formato
4. Verificar mensagem de erro exibida
5. Verificar arquivo nao adicionado

### Resultado Esperado
- Mensagem de erro: "Formato nao suportado. Use PDF, TIFF, JPG ou PNG"
- Arquivo rejeitado
- Estilo de erro aplicado

### Pos-condicoes
- Lista de upload vazia
- Mensagem de erro visivel

### Criterios de Aceite
- [ ] Arquivo rejeitado
- [ ] Mensagem de erro correta
- [ ] Classe CSS 'error' aplicada
- [ ] Lista permanece vazia

---

## CN04 - Drag and Drop - Arquivo Muito Grande

**Caso de Uso:** UC01 - Fazer Upload de Arquivo (EX02)

### Descricao
Verifica se drag-drop rejeita arquivo maior que 50MB.

### Pre-condicoes
- Componente renderizado

### Dados de Entrada
```typescript
{
  file: new File(['mock'], 'arquivo_grande.pdf', { type: 'application/pdf' }),
  size: 52428801 // 50MB + 1 byte
}
```

### Passos
1. Simular drag de arquivo 50MB+
2. Simular drop do arquivo
3. Verificar validacao de tamanho
4. Verificar mensagem de erro
5. Verificar arquivo nao adicionado

### Resultado Esperado
- Mensagem de erro: "Tamanho excede limite de 50MB"
- Arquivo rejeitado
- Feedback visual de erro

### Pos-condicoes
- Lista de upload vazia
- Erro exibido

### Criterios de Aceite
- [ ] Validacao de tamanho executada
- [ ] Mensagem de erro correta
- [ ] Arquivo rejeitado
- [ ] Icone de erro exibido

---

## CN05 - Selecao via Botao - Arquivo Valido

**Caso de Uso:** UC01 - Fazer Upload de Arquivo

### Descricao
Verifica se selecao de arquivo via botao funciona corretamente.

### Pre-condicoes
- Componente renderizado

### Dados de Entrada
```typescript
{
  file: new File(['mock'], 'contrato.pdf', { type: 'application/pdf' }),
  size: 2097152 // 2MB
}
```

### Passos
1. Clicar em botao "Selecionar Arquivo"
2. Simular selecao de arquivo PDF
3. Verificar arquivo aceito
4. Verificar nome exibido
5. Verificar tamanho formatado

### Resultado Esperado
- Arquivo aceito
- Nome: "contrato.pdf"
- Tamanho: "2.00 MB"
- Preview renderizado

### Pos-condicoes
- Arquivo na lista
- Botao upload habilitado

### Criterios de Aceite
- [ ] Input file disparado
- [ ] Arquivo adicionado
- [ ] Nome correto
- [ ] Tamanho formatado corretamente
- [ ] Botao upload habilitado

---

## CN06 - Barra de Progresso - Upload Iniciado

**Caso de Uso:** UC01 - Fazer Upload de Arquivo

### Descricao
Verifica se barra de progresso e exibida e atualizada durante upload.

### Pre-condicoes
- Arquivo selecionado
- Upload iniciado

### Dados de Entrada
```typescript
{
  file: new File(['mock'], 'documento.pdf', { type: 'application/pdf' }),
  uploadProgress: [0, 25, 50, 75, 100]
}
```

### Passos
1. Selecionar arquivo
2. Clicar em "Enviar"
3. Mockar progresso em 0%
4. Verificar barra em 0%
5. Mockar progresso em 50%
6. Verificar barra em 50%
7. Mockar progresso em 100%
8. Verificar barra em 100%

### Resultado Esperado
- Barra de progresso visivel
- Percentual correto em cada etapa
- Animacao fluida
- Texto de status atualizado

### Pos-condicoes
- Upload completo
- Barra em 100%

### Criterios de Aceite
- [ ] Barra renderizada
- [ ] Progresso atualizado corretamente
- [ ] Percentual exibido
- [ ] Status "Enviando..." exibido
- [ ] Status "Concluido" ao final

---

## CN07 - Barra de Progresso - Upload Pausado

**Caso de Uso:** UC01 - Fazer Upload de Arquivo (FA03)

### Descricao
Verifica se barra de progresso reflete estado pausado.

### Pre-condicoes
- Upload em andamento (50%)

### Dados de Entrada
```typescript
{
  uploadProgress: 50,
  uploadStatus: 'paused'
}
```

### Passos
1. Iniciar upload
2. Pausar upload em 50%
3. Verificar barra mantida em 50%
4. Verificar status "Pausado"
5. Verificar botao "Retomar" visivel

### Resultado Esperado
- Barra em 50% congelada
- Status: "Pausado"
- Botao "Retomar" disponivel

### Pos-condicoes
- Upload pausado
- Interface aguardando acao

### Criterios de Aceite
- [ ] Barra nao avanca
- [ ] Status "Pausado" exibido
- [ ] Botao "Retomar" presente
- [ ] Botao "Cancelar" presente

---

## CN08 - Feedback Visual - Upload com Sucesso

**Caso de Uso:** UC01 - Fazer Upload de Arquivo

### Descricao
Verifica se feedback visual de sucesso e exibido apos upload completo.

### Pre-condicoes
- Upload completo (100%)

### Dados de Entrada
```typescript
{
  uploadResponse: {
    success: true,
    fileId: 'abc123',
    message: 'Upload concluido com sucesso'
  }
}
```

### Passos
1. Completar upload
2. Verificar icone de sucesso
3. Verificar mensagem de sucesso
4. Verificar classe CSS 'success'
5. Verificar animacao de checkmark

### Resultado Esperado
- Icone verde de sucesso
- Mensagem: "Upload concluido com sucesso"
- Animacao de checkmark
- Classe 'success' aplicada

### Pos-condicoes
- Arquivo marcado como enviado
- Botao "Novo Upload" habilitado

### Criterios de Aceite
- [ ] Icone de sucesso visivel
- [ ] Mensagem correta
- [ ] Classe CSS aplicada
- [ ] Animacao executada
- [ ] Barra em verde

---

## CN09 - Feedback Visual - Upload com Erro

**Caso de Uso:** UC01 - Fazer Upload de Arquivo (EX03)

### Descricao
Verifica se feedback visual de erro e exibido em falha de upload.

### Pre-condicoes
- Upload iniciado
- Erro de rede simulado

### Dados de Entrada
```typescript
{
  uploadResponse: {
    success: false,
    error: 'NETWORK_ERROR',
    message: 'Falha na conexao. Tente novamente.'
  }
}
```

### Passos
1. Iniciar upload
2. Simular erro de rede
3. Verificar icone de erro
4. Verificar mensagem de erro
5. Verificar classe CSS 'error'
6. Verificar botao "Tentar Novamente"

### Resultado Esperado
- Icone vermelho de erro
- Mensagem: "Falha na conexao. Tente novamente."
- Botao "Tentar Novamente" visivel
- Classe 'error' aplicada

### Pos-condicoes
- Upload marcado como falho
- Opcoes de retry disponiveis

### Criterios de Aceite
- [ ] Icone de erro exibido
- [ ] Mensagem de erro correta
- [ ] Classe CSS 'error' aplicada
- [ ] Botao retry presente
- [ ] Barra em vermelho

---

## CN10 - Preview de Arquivo PDF

**Caso de Uso:** UC01 - Fazer Upload de Arquivo

### Descricao
Verifica se preview de arquivo PDF e gerado e exibido.

### Pre-condicoes
- Arquivo PDF selecionado

### Dados de Entrada
```typescript
{
  file: new File(['mock'], 'documento.pdf', { type: 'application/pdf' }),
  previewUrl: 'blob:http://localhost:4200/abc-123'
}
```

### Passos
1. Selecionar arquivo PDF
2. Aguardar geracao de preview
3. Verificar thumbnail exibido
4. Verificar icone PDF presente
5. Verificar nome do arquivo

### Resultado Esperado
- Thumbnail do PDF renderizado
- Icone de PDF visivel
- Nome do arquivo abaixo do preview

### Pos-condicoes
- Preview disponivel
- Arquivo pronto para upload

### Criterios de Aceite
- [ ] Thumbnail gerado
- [ ] Icone PDF presente
- [ ] Nome exibido
- [ ] Preview clicavel
- [ ] Sem erros de renderizacao

---

## CN11 - Preview de Arquivo de Imagem

**Caso de Uso:** UC01 - Fazer Upload de Arquivo

### Descricao
Verifica se preview de arquivo de imagem (JPG/PNG) e exibido.

### Pre-condicoes
- Arquivo JPG selecionado

### Dados de Entrada
```typescript
{
  file: new File(['mock'], 'foto.jpg', { type: 'image/jpeg' }),
  previewUrl: 'blob:http://localhost:4200/xyz-789'
}
```

### Passos
1. Selecionar arquivo JPG
2. Aguardar geracao de preview
3. Verificar imagem renderizada
4. Verificar dimensoes
5. Verificar nome do arquivo

### Resultado Esperado
- Imagem renderizada como preview
- Dimensoes corretas (proporcional)
- Nome do arquivo visivel

### Pos-condicoes
- Preview de imagem disponivel

### Criterios de Aceite
- [ ] Imagem renderizada
- [ ] Proporção mantida
- [ ] Nome exibido
- [ ] Preview responsivo
- [ ] Sem distorcao

---

## CN12 - Validacao de Formato - Cliente Side

**Caso de Uso:** UC01 - Fazer Upload de Arquivo (EX01)

### Descricao
Verifica se validacao de formato executa antes do upload.

### Pre-condicoes
- Componente renderizado

### Dados de Entrada
```typescript
{
  validFiles: [
    { name: 'doc.pdf', type: 'application/pdf' },
    { name: 'img.jpg', type: 'image/jpeg' },
    { name: 'scan.tiff', type: 'image/tiff' }
  ],
  invalidFiles: [
    { name: 'doc.docx', type: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document' },
    { name: 'video.mp4', type: 'video/mp4' }
  ]
}
```

### Passos
1. Tentar selecionar arquivo PDF - aceito
2. Tentar selecionar arquivo JPG - aceito
3. Tentar selecionar arquivo TIFF - aceito
4. Tentar selecionar arquivo DOCX - rejeitado
5. Tentar selecionar arquivo MP4 - rejeitado

### Resultado Esperado
- PDF, JPG, TIFF aceitos
- DOCX, MP4 rejeitados
- Mensagens de erro para invalidos

### Pos-condicoes
- Apenas arquivos validos na lista

### Criterios de Aceite
- [ ] PDF aceito
- [ ] JPG aceito
- [ ] TIFF aceito
- [ ] DOCX rejeitado com mensagem
- [ ] MP4 rejeitado com mensagem

---

## CN13 - Validacao de Tamanho - Cliente Side

**Caso de Uso:** UC01 - Fazer Upload de Arquivo (EX02)

### Descricao
Verifica se validacao de tamanho executa antes do upload.

### Pre-condicoes
- Componente renderizado

### Dados de Entrada
```typescript
{
  maxSize: 52428800, // 50MB
  files: [
    { name: 'pequeno.pdf', size: 1048576 }, // 1MB - OK
    { name: 'medio.pdf', size: 26214400 }, // 25MB - OK
    { name: 'exato.pdf', size: 52428800 }, // 50MB - OK
    { name: 'grande.pdf', size: 52428801 }  // 50MB + 1 byte - FALHA
  ]
}
```

### Passos
1. Selecionar arquivo 1MB - aceito
2. Selecionar arquivo 25MB - aceito
3. Selecionar arquivo 50MB exato - aceito
4. Selecionar arquivo 50MB + 1 byte - rejeitado

### Resultado Esperado
- Arquivos ate 50MB aceitos
- Arquivo 50MB + 1 byte rejeitado
- Mensagem de erro exibida

### Pos-condicoes
- Apenas arquivos dentro do limite

### Criterios de Aceite
- [ ] 1MB aceito
- [ ] 25MB aceito
- [ ] 50MB exato aceito
- [ ] 50MB + 1 byte rejeitado
- [ ] Mensagem de erro correta

---

## CN14 - Botao Upload - Estado Desabilitado

**Caso de Uso:** UC01 - Fazer Upload de Arquivo

### Descricao
Verifica se botao de upload e desabilitado quando nenhum arquivo selecionado.

### Pre-condicoes
- Componente renderizado
- Nenhum arquivo selecionado

### Dados de Entrada
```typescript
{
  files: []
}
```

### Passos
1. Renderizar componente
2. Verificar botao "Enviar" desabilitado
3. Verificar atributo disabled presente
4. Verificar classe CSS 'disabled'

### Resultado Esperado
- Botao "Enviar" desabilitado
- Atributo disabled="true"
- Classe 'disabled' aplicada

### Pos-condicoes
- Botao nao clicavel

### Criterios de Aceite
- [ ] Botao desabilitado
- [ ] Atributo disabled presente
- [ ] Classe CSS aplicada
- [ ] Cursor 'not-allowed'
- [ ] Tooltip explicativo

---

## CN15 - Botao Upload - Estado Habilitado

**Caso de Uso:** UC01 - Fazer Upload de Arquivo

### Descricao
Verifica se botao de upload e habilitado quando arquivo valido selecionado.

### Pre-condicoes
- Componente renderizado
- Arquivo valido selecionado

### Dados de Entrada
```typescript
{
  file: new File(['mock'], 'documento.pdf', { type: 'application/pdf' }),
  size: 5242880
}
```

### Passos
1. Selecionar arquivo valido
2. Verificar botao "Enviar" habilitado
3. Verificar atributo disabled ausente
4. Verificar classe CSS 'enabled'

### Resultado Esperado
- Botao "Enviar" habilitado
- Atributo disabled ausente
- Classe 'enabled' aplicada

### Pos-condicoes
- Botao clicavel

### Criterios de Aceite
- [ ] Botao habilitado
- [ ] Atributo disabled ausente
- [ ] Classe CSS 'enabled' aplicada
- [ ] Cursor 'pointer'
- [ ] Botao responsivo a clique

---

## CN16 - Cancelar Upload - Em Andamento

**Caso de Uso:** UC05 - Cancelar Upload

### Descricao
Verifica se botao cancelar interrompe upload em andamento.

### Pre-condicoes
- Upload em andamento (30%)

### Dados de Entrada
```typescript
{
  uploadProgress: 30,
  uploadStatus: 'uploading'
}
```

### Passos
1. Iniciar upload
2. Aguardar progresso 30%
3. Clicar em "Cancelar"
4. Verificar confirmacao exibida
5. Confirmar cancelamento
6. Verificar upload interrompido

### Resultado Esperado
- Modal de confirmacao exibido
- Upload cancelado apos confirmacao
- Barra de progresso removida
- Mensagem: "Upload cancelado"

### Pos-condicoes
- Upload interrompido
- Arquivo removido da lista

### Criterios de Aceite
- [ ] Modal de confirmacao exibido
- [ ] Upload cancelado
- [ ] Barra de progresso removida
- [ ] Mensagem de cancelamento
- [ ] Arquivo removido

---

## CN17 - Substituir Arquivo - Confirmar Substituicao

**Caso de Uso:** UC04 - Substituir Arquivo

### Descricao
Verifica se modal de confirmacao e exibido ao substituir arquivo.

### Pre-condicoes
- Arquivo ja enviado
- Usuario clica em "Substituir"

### Dados de Entrada
```typescript
{
  existingFile: {
    id: 'file-123',
    name: 'documento_v1.pdf'
  },
  newFile: new File(['mock'], 'documento_v2.pdf', { type: 'application/pdf' })
}
```

### Passos
1. Acessar arquivo existente
2. Clicar em "Substituir Arquivo"
3. Verificar modal de alerta
4. Verificar texto de advertencia
5. Verificar botoes "Cancelar" e "Substituir"

### Resultado Esperado
- Modal exibido
- Texto: "Voce tem certeza que deseja substituir este arquivo? A versao anterior sera mantida no historico."
- Botoes presentes

### Pos-condicoes
- Modal aguardando acao

### Criterios de Aceite
- [ ] Modal renderizado
- [ ] Texto de advertencia correto
- [ ] Botao "Cancelar" presente
- [ ] Botao "Substituir" presente
- [ ] Icone de alerta exibido

---

## CN18 - Responsividade - Mobile

**Caso de Uso:** UC01 - Fazer Upload de Arquivo

### Descricao
Verifica se componente de upload e responsivo em dispositivos moveis.

### Pre-condicoes
- Viewport mobile (375x667)

### Dados de Entrada
```typescript
{
  viewport: { width: 375, height: 667 }
}
```

### Passos
1. Definir viewport mobile
2. Renderizar componente
3. Verificar zona de upload ajustada
4. Verificar botoes em tamanho adequado
5. Verificar textos legiveis

### Resultado Esperado
- Layout adaptado para mobile
- Zona de upload em coluna
- Botoes com tamanho touch-friendly
- Textos legiveis

### Pos-condicoes
- Interface usavel em mobile

### Criterios de Aceite
- [ ] Layout responsivo
- [ ] Zona de upload visivel
- [ ] Botoes >= 44px altura
- [ ] Textos sem truncamento
- [ ] Sem scroll horizontal

---

## CN19 - Upload Multiplo - Limitacao

**Caso de Uso:** UC01 - Fazer Upload de Arquivo

### Descricao
Verifica se apenas um arquivo por vez e permitido (upload individual).

### Pre-condicoes
- Componente renderizado

### Dados de Entrada
```typescript
{
  files: [
    new File(['mock1'], 'doc1.pdf', { type: 'application/pdf' }),
    new File(['mock2'], 'doc2.pdf', { type: 'application/pdf' })
  ]
}
```

### Passos
1. Tentar selecionar multiplos arquivos
2. Verificar mensagem de limitacao
3. Verificar apenas primeiro arquivo aceito

### Resultado Esperado
- Mensagem: "Apenas um arquivo por vez"
- Somente primeiro arquivo na lista

### Pos-condicoes
- Lista com um arquivo

### Criterios de Aceite
- [ ] Apenas 1 arquivo aceito
- [ ] Mensagem informativa
- [ ] Input com multiple="false"
- [ ] Segundo arquivo rejeitado

---

## CN20 - Loading State - Durante Upload

**Caso de Uso:** UC01 - Fazer Upload de Arquivo

### Descricao
Verifica se estado de loading e exibido durante upload.

### Pre-condicoes
- Upload iniciado

### Dados de Entrada
```typescript
{
  uploadStatus: 'uploading'
}
```

### Passos
1. Iniciar upload
2. Verificar spinner de loading
3. Verificar botoes desabilitados
4. Verificar texto "Enviando..."
5. Verificar zona de upload desabilitada

### Resultado Esperado
- Spinner visivel
- Botoes desabilitados
- Texto "Enviando..." exibido
- Zona de upload com overlay

### Pos-condicoes
- Interface em estado de loading

### Criterios de Aceite
- [ ] Spinner renderizado
- [ ] Botoes desabilitados
- [ ] Texto de status correto
- [ ] Overlay na zona de upload
- [ ] Cursor wait/progress

---

## Configuracao de Ambiente de Testes

### Frameworks
```json
{
  "framework": "Jasmine",
  "runner": "Karma",
  "coverage": "Istanbul"
}
```

### Dependencias
```json
{
  "@angular/core": "^17.0.0",
  "@angular/common": "^17.0.0",
  "jasmine-core": "^5.0.0",
  "karma": "^6.4.0",
  "karma-jasmine": "^5.1.0",
  "karma-chrome-launcher": "^3.2.0"
}
```

### Configuracao Karma
```javascript
module.exports = function(config) {
  config.set({
    frameworks: ['jasmine', '@angular-devkit/build-angular'],
    browsers: ['Chrome', 'ChromeHeadless'],
    coverageReporter: {
      dir: require('path').join(__dirname, './coverage'),
      reporters: [
        { type: 'html' },
        { type: 'text-summary' },
        { type: 'lcovonly' }
      ]
    }
  });
};
```

---

## Mocks e Fixtures

### Mock de FileUploadService
```typescript
class MockFileUploadService {
  uploadFile(file: File): Observable<UploadProgress> {
    return of(
      { progress: 0, status: 'uploading' },
      { progress: 50, status: 'uploading' },
      { progress: 100, status: 'completed' }
    ).pipe(delay(100));
  }

  cancelUpload(): void {
    // Mock implementation
  }
}
```

### Mock de File
```typescript
const mockFile = new File(
  ['mock content'],
  'test.pdf',
  { type: 'application/pdf' }
);
Object.defineProperty(mockFile, 'size', { value: 5242880 });
```

---

## Metricas de Qualidade

| Metrica | Alvo | Minimo Aceitavel |
|---------|------|------------------|
| Cobertura de Codigo | 90% | 80% |
| Cobertura de Componentes | 100% | 95% |
| Cobertura de Servicos | 100% | 90% |
| Testes Passando | 100% | 100% |
| Tempo de Execucao | < 30s | < 60s |

---

## Matriz de Rastreabilidade

| Cenario | Caso de Uso | Prioridade | Complexidade |
|---------|-------------|------------|--------------|
| CN01 | UC01 | Alta | Baixa |
| CN02 | UC01-FA01 | Alta | Media |
| CN03 | UC01-EX01 | Alta | Media |
| CN04 | UC01-EX02 | Alta | Media |
| CN05 | UC01 | Alta | Baixa |
| CN06 | UC01 | Critica | Media |
| CN07 | UC01-FA03 | Media | Media |
| CN08 | UC01 | Alta | Baixa |
| CN09 | UC01-EX03 | Alta | Media |
| CN10 | UC01 | Media | Media |
| CN11 | UC01 | Media | Media |
| CN12 | UC01-EX01 | Alta | Baixa |
| CN13 | UC01-EX02 | Alta | Baixa |
| CN14 | UC01 | Media | Baixa |
| CN15 | UC01 | Media | Baixa |
| CN16 | UC05 | Alta | Media |
| CN17 | UC04 | Media | Media |
| CN18 | UC01 | Media | Alta |
| CN19 | UC01 | Baixa | Baixa |
| CN20 | UC01 | Media | Baixa |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial com 20 cenarios frontend |
