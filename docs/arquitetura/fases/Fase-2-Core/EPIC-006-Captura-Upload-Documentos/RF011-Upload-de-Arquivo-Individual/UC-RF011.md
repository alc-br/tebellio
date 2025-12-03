# Casos de Uso - RF011

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF011 - Upload de Arquivo Individual
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Fazer Upload de Arquivo | Usuario envia arquivo individual |
| UC02 | Validar Arquivo Enviado | Sistema valida formato e integridade |
| UC03 | Processar Arquivo | Sistema processa e armazena arquivo |
| UC04 | Substituir Arquivo | Usuario substitui arquivo existente |
| UC05 | Cancelar Upload | Usuario cancela upload em andamento |

---

## UC01 - Fazer Upload de Arquivo

### Descricao
Usuario envia arquivo individual para o sistema com validacao de formato e tamanho.

### Atores
- Operador/Escrevente

### Pre-condicoes
- Usuario autenticado com permissao de upload
- Navegador compativel

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario acessa area de upload | - |
| 2 | - | Exibe zona de upload (drag-drop) |
| 3 | Usuario seleciona arquivo | - |
| 4 | - | Valida formato e tamanho |
| 5 | - | Inicia upload com progresso |
| 6 | - | Exibe barra de progresso |
| 7 | - | Upload concluido |
| 8 | - | Exibe preview do arquivo |
| 9 | Usuario confirma | - |
| 10 | - | Processa e armazena |

### Formatos Aceitos

| Formato | Extensao | MIME Type | Uso |
|---------|----------|-----------|-----|
| PDF | .pdf | application/pdf | Documentos |
| TIFF | .tif, .tiff | image/tiff | Digitalizacao |
| JPEG | .jpg, .jpeg | image/jpeg | Fotos |
| PNG | .png | image/png | Imagens |

### Limites de Arquivo

| Parametro | Valor | Configuravel |
|-----------|-------|--------------|
| Tamanho Maximo | 50 MB | Sim |
| Resolucao Minima | 150 DPI | Sim |
| Resolucao Recomendada | 300 DPI | - |
| Paginas PDF | Ilimitado | - |

### Interface de Upload

```
┌─────────────────────────────────────┐
│                                     │
│    Arraste arquivos aqui            │
│         ou                          │
│    [Selecionar Arquivo]             │
│                                     │
│    Formatos: PDF, TIFF, JPG, PNG    │
│    Tamanho maximo: 50MB             │
│                                     │
└─────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Drag and Drop**
- **Condicao:** Usuario arrasta arquivo
- **Acao:** Sistema aceita e inicia upload

**FA02 - Upload via Camera**
- **Condicao:** Dispositivo movel
- **Acao:** Sistema permite captura direta

**FA03 - Upload de Scanner**
- **Condicao:** Scanner TWAIN conectado
- **Acao:** Sistema integra com scanner

### Excecoes

**EX01 - Formato Invalido**
- **Condicao:** Arquivo nao e PDF/TIFF/JPG/PNG
- **Acao:** Sistema rejeita "Formato nao suportado"

**EX02 - Arquivo Muito Grande**
- **Condicao:** Arquivo > 50MB
- **Acao:** Sistema rejeita "Tamanho excede limite"

**EX03 - Falha na Conexao**
- **Condicao:** Conexao interrompida
- **Acao:** Sistema permite retomar upload

### Pos-condicoes
- Arquivo enviado
- Aguardando processamento

### Regras de Negocio Aplicaveis
- RN-011.1: Formatos aceitos
- RN-011.2: Limite de tamanho

---

## UC02 - Validar Arquivo Enviado

### Descricao
Sistema valida formato, integridade e qualidade do arquivo enviado.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Arquivo recebido pelo servidor

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Recebe arquivo |
| 2 | - | Verifica extensao |
| 3 | - | Valida magic bytes |
| 4 | - | Calcula hash SHA-256 |
| 5 | - | Verifica integridade |
| 6 | - | Analisa qualidade (DPI, corrupcao) |
| 7 | - | Retorna resultado |

### Validacoes Executadas

| Validacao | Descricao | Acao em Falha |
|-----------|-----------|---------------|
| Extensao | Verifica extensao do arquivo | Rejeita |
| Magic Bytes | Verifica header do arquivo | Rejeita |
| Integridade | Verifica se arquivo corrompido | Rejeita |
| Virus | Scan de antivirus | Rejeita |
| Resolucao | Verifica DPI minimo | Alerta |
| Legibilidade | Verifica contraste | Alerta |

### Verificacao de Magic Bytes

| Formato | Magic Bytes |
|---------|-------------|
| PDF | %PDF |
| TIFF | 49 49 ou 4D 4D |
| JPEG | FF D8 FF |
| PNG | 89 50 4E 47 |

### Resultado da Validacao

```json
{
  "valid": true,
  "hash": "sha256:abc123...",
  "format": "PDF",
  "size": 2548576,
  "pages": 3,
  "resolution": 300,
  "warnings": [],
  "errors": []
}
```

### Fluxos Alternativos

**FA01 - Validacao com Alertas**
- **Condicao:** Arquivo valido com ressalvas
- **Acao:** Sistema aceita e exibe alertas

### Excecoes

**EX01 - Arquivo Corrompido**
- **Condicao:** Nao passa em integridade
- **Acao:** Sistema rejeita "Arquivo corrompido"

**EX02 - Virus Detectado**
- **Condicao:** Antivirus detecta ameaca
- **Acao:** Sistema rejeita e registra incidente

### Pos-condicoes
- Arquivo validado
- Hash calculado
- Pronto para processamento

### Regras de Negocio Aplicaveis
- RN-011.3: Validacao de integridade

---

## UC03 - Processar Arquivo

### Descricao
Sistema processa arquivo validado, extrai informacoes e armazena.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Arquivo validado
- Usuario confirmou upload

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Recebe arquivo validado |
| 2 | - | Gera thumbnail/preview |
| 3 | - | Extrai metadados EXIF |
| 4 | - | Converte para formato padrao |
| 5 | - | Armazena em storage |
| 6 | - | Indexa para busca |
| 7 | - | Enfileira para OCR |
| 8 | - | Atualiza status |

### Pipeline de Processamento

```
[UPLOAD] -> [VALIDACAO] -> [PROCESSAMENTO] -> [ARMAZENAMENTO] -> [INDEXACAO] -> [OCR]
```

### Armazenamento

| Camada | Proposito | Localizacao |
|--------|-----------|-------------|
| Hot | Acesso frequente | SSD/S3 Standard |
| Warm | Acesso ocasional | HDD/S3 IA |
| Cold | Arquivo | Glacier |

### Estrutura de Armazenamento

```
/storage/
  /{tenant_id}/
    /{ano}/
      /{mes}/
        /{hash[0:2]}/
          /{hash[2:4]}/
            /{document_id}/
              original.pdf
              thumbnail.jpg
              metadata.json
              ocr.txt
```

### Fluxos Alternativos

**FA01 - Processamento Assincrono**
- **Condicao:** Arquivo grande
- **Acao:** Sistema processa em background

### Excecoes

**EX01 - Falha no Storage**
- **Condicao:** Storage indisponivel
- **Acao:** Sistema enfileira e tenta novamente

### Pos-condicoes
- Arquivo armazenado
- Metadados extraidos
- Disponivel para consulta

### Regras de Negocio Aplicaveis
- RN-011.4: Armazenamento seguro

---

## UC04 - Substituir Arquivo

### Descricao
Usuario substitui arquivo existente por nova versao.

### Atores
- Operador/Escrevente

### Pre-condicoes
- Arquivo existe
- Usuario com permissao de edicao
- Documento permite substituicao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario acessa documento | - |
| 2 | Clica em "Substituir Arquivo" | - |
| 3 | - | Verifica permissao |
| 4 | - | Exibe alerta |
| 5 | Usuario confirma | - |
| 6 | Usuario seleciona novo arquivo | - |
| 7 | - | Valida novo arquivo |
| 8 | - | Mantem versao anterior |
| 9 | - | Substitui arquivo principal |
| 10 | - | Registra versao |

### Versionamento

| Versao | Arquivo | Status |
|--------|---------|--------|
| v1 | original_v1.pdf | Historico |
| v2 | original_v2.pdf | Historico |
| v3 | original.pdf | Atual |

### Restricoes de Substituicao

| Tipo Documento | Permitido | Condicao |
|----------------|-----------|----------|
| Documento Pasta | Sim | Livre |
| Ato de Livro | Restrito | Apenas antes de assinatura |
| Ato Assinado | Nao | Bloqueado |

### Fluxos Alternativos

**FA01 - Manter Ambas Versoes**
- **Condicao:** Usuario escolhe manter versoes
- **Acao:** Sistema vincula como versoes paralelas

### Excecoes

**EX01 - Documento Bloqueado**
- **Condicao:** Ato ja assinado
- **Acao:** Sistema bloqueia "Documento nao pode ser alterado"

### Pos-condicoes
- Novo arquivo como versao atual
- Versao anterior preservada
- Log de alteracao registrado

### Regras de Negocio Aplicaveis
- RN-011.4: Versionamento de arquivos

---

## UC05 - Cancelar Upload

### Descricao
Usuario cancela upload em andamento.

### Atores
- Operador/Escrevente

### Pre-condicoes
- Upload em andamento

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario clica em "Cancelar" | - |
| 2 | - | Interrompe transferencia |
| 3 | - | Remove dados parciais |
| 4 | - | Confirma cancelamento |

### Fluxos Alternativos

**FA01 - Cancelar na Fila**
- **Condicao:** Arquivo aguardando processamento
- **Acao:** Sistema remove da fila

### Excecoes

**EX01 - Upload Ja Concluido**
- **Condicao:** Upload terminou durante cancelamento
- **Acao:** Sistema permite excluir arquivo

### Pos-condicoes
- Upload cancelado
- Dados removidos

### Regras de Negocio Aplicaveis
- Nenhuma especifica

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-011.1, RN-011.2 | - | CN01-CN15 |
| UC02 | RN-011.3 | UC01 | CN16-CN28 |
| UC03 | RN-011.4 | UC02 | CN29-CN38 |
| UC04 | RN-011.4 | UC03 | CN39-CN48 |
| UC05 | - | UC01 | CN49-CN52 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
