# Casos de Uso - RF026

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF026 - Conversao para PDF Pesquisavel
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Gerar PDF Pesquisavel | Sistema cria PDF com texto embutido |
| UC02 | Converter Imagem para PDF/A | Sistema converte para formato arquivamento |
| UC03 | Exportar PDF Pesquisavel | Usuario baixa documento pesquisavel |
| UC04 | Converter em Lote | Admin converte multiplos documentos |

---

## UC01 - Gerar PDF Pesquisavel

### Descricao
Sistema gera PDF com camada de texto invisivel baseado no OCR.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Documento com OCR concluido
- Texto extraido disponivel

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Recebe documento processado |
| 2 | - | Carrega imagem original |
| 3 | - | Carrega texto OCR |
| 4 | - | Mapeia posicao das palavras |
| 5 | - | Cria camada de texto invisivel |
| 6 | - | Gera PDF com imagem + texto |
| 7 | - | Armazena PDF pesquisavel |

### Estrutura do PDF Pesquisavel

```
PDF Pesquisavel
├── Camada Visual (imagem original)
│   └── Renderizada para visualizacao
└── Camada de Texto (invisivel)
    └── Posicionada sobre as palavras
    └── Selecionavel e buscavel
```

### Processo de Geracao

```
[IMAGEM] + [OCR] -> [MAPEAMENTO] -> [PDF SANDWICH]
                         |               |
                         v               v
                    Coordenadas     Imagem +
                    das palavras    Texto oculto
```

### Exemplo de PDF Sandwich

```
Pagina do PDF:
┌─────────────────────────────────────────┐
│ ┌─────────────────────────────────────┐ │
│ │      CAMADA VISUAL (IMAGEM)         │ │
│ │                                     │ │
│ │  "Aos quinze dias do mes de..."     │ │ <- Visivel
│ │                                     │ │
│ └─────────────────────────────────────┘ │
│ ┌─────────────────────────────────────┐ │
│ │      CAMADA TEXTO (INVISIVEL)       │ │
│ │                                     │ │
│ │  Aos quinze dias do mês de...       │ │ <- Selecionavel
│ │                                     │ │
│ └─────────────────────────────────────┘ │
└─────────────────────────────────────────┘
```

### Configuracoes de Geracao

| Parametro | Opcoes | Padrao |
|-----------|--------|--------|
| Qualidade Imagem | Alta, Media, Baixa | Alta |
| Compressao | JPEG, LZW, ZIP | JPEG |
| DPI | 150, 200, 300 | 200 |
| Cor | Colorido, Tons de cinza, P&B | Original |
| Versao PDF | 1.4, 1.5, 1.7 | 1.7 |

### Fluxos Alternativos

**FA01 - Multiplas Paginas**
- **Condicao:** Documento com varias paginas
- **Acao:** Sistema processa todas em sequencia

**FA02 - Ja e PDF**
- **Condicao:** Documento original e PDF
- **Acao:** Sistema adiciona camada ao existente

### Excecoes

**EX01 - OCR Incompleto**
- **Condicao:** Texto parcialmente extraido
- **Acao:** Sistema gera com texto disponivel

### Pos-condicoes
- PDF pesquisavel gerado
- Disponivel para download

### Regras de Negocio Aplicaveis
- RN-026.1: PDF com texto embutido

---

## UC02 - Converter Imagem para PDF/A

### Descricao
Sistema converte documento para formato PDF/A para arquivamento de longo prazo.

### Atores
- Sistema (automatico)
- Administrador (configuracao)

### Pre-condicoes
- Documento digitalizado
- Perfil PDF/A configurado

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Recebe imagem para conversao |
| 2 | - | Identifica perfil PDF/A requerido |
| 3 | - | Converte cores para perfil |
| 4 | - | Embute fontes necessarias |
| 5 | - | Adiciona metadados XMP |
| 6 | - | Gera PDF/A conforme norma |
| 7 | - | Valida conformidade |

### Perfis PDF/A

| Perfil | Uso | Caracteristicas |
|--------|-----|-----------------|
| PDF/A-1b | Arquivamento basico | Visual preservado |
| PDF/A-1a | Arquivamento estruturado | Acessibilidade |
| PDF/A-2b | Arquivamento moderno | JPEG2000, transparencia |
| PDF/A-2u | Unicode | Texto pesquisavel |
| PDF/A-3 | Anexos | Arquivos embutidos |

### Requisitos PDF/A

| Requisito | Descricao |
|-----------|-----------|
| Fontes | Todas embutidas |
| Cores | Perfil ICC definido |
| Transparencia | Achatada (PDF/A-1) |
| Criptografia | Proibida |
| JavaScript | Proibido |
| Metadados | XMP obrigatorio |
| Audio/Video | Proibido |

### Metadados XMP

```xml
<x:xmpmeta xmlns:x="adobe:ns:meta/">
  <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
    <rdf:Description rdf:about=""
      xmlns:dc="http://purl.org/dc/elements/1.1/"
      xmlns:pdf="http://ns.adobe.com/pdf/1.3/"
      xmlns:pdfaid="http://www.aiim.org/pdfa/ns/id/">
      <dc:title>Certidao de Nascimento - 12345</dc:title>
      <dc:creator>Cartorio XYZ</dc:creator>
      <dc:date>2025-11-30</dc:date>
      <pdfaid:part>2</pdfaid:part>
      <pdfaid:conformance>U</pdfaid:conformance>
    </rdf:Description>
  </rdf:RDF>
</x:xmpmeta>
```

### Fluxos Alternativos

**FA01 - Conversao Automatica**
- **Condicao:** Config habilitada
- **Acao:** Sistema converte na ingestao

**FA02 - Perfil por Tipo**
- **Condicao:** Tipos diferentes
- **Acao:** Sistema usa perfil configurado

### Excecoes

**EX01 - Falha na Validacao**
- **Condicao:** PDF nao atende norma
- **Acao:** Sistema registra e tenta corrigir

### Pos-condicoes
- PDF/A gerado
- Conformidade validada

### Regras de Negocio Aplicaveis
- RN-026.2: Conformidade PDF/A

---

## UC03 - Exportar PDF Pesquisavel

### Descricao
Usuario baixa documento em formato PDF pesquisavel.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Documento existe
- PDF pesquisavel disponivel

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario acessa documento | - |
| 2 | Clica em "Exportar PDF" | - |
| 3 | - | Exibe opcoes de exportacao |
| 4 | Usuario seleciona formato | - |
| 5 | Usuario confirma | - |
| 6 | - | Gera/recupera PDF |
| 7 | - | Disponibiliza download |
| 8 | Usuario baixa arquivo | - |

### Opcoes de Exportacao

```
┌─────────────────────────────────────────────────────────────┐
│ Exportar Documento                                          │
├─────────────────────────────────────────────────────────────┤
│ Formato de Exportacao:                                      │
│                                                             │
│ (●) PDF Pesquisavel                                         │
│     Imagem + texto selecionavel                            │
│                                                             │
│ ( ) PDF/A-2u (Arquivamento)                                │
│     Formato padrao para preservacao digital                │
│                                                             │
│ ( ) PDF Simples (apenas imagem)                            │
│     Menor tamanho, sem texto                               │
│                                                             │
│ ( ) Imagem Original (TIFF/JPEG)                            │
│     Arquivo original digitalizado                          │
│                                                             │
│ Opcoes:                                                     │
│ [ ] Incluir marca d'agua                                   │
│ [ ] Proteger contra edicao                                 │
│ [ ] Incluir metadados do cartorio                          │
│                                                             │
│ [Cancelar]                              [Exportar]          │
└─────────────────────────────────────────────────────────────┘
```

### Formatos Disponiveis

| Formato | Extensao | Caracteristica |
|---------|----------|----------------|
| PDF Pesquisavel | .pdf | Texto + imagem |
| PDF/A | .pdf | Arquivamento |
| PDF Simples | .pdf | Apenas imagem |
| TIFF | .tif | Imagem alta resolucao |
| JPEG | .jpg | Imagem comprimida |
| PNG | .png | Imagem sem perda |

### Marca D'Agua

```
┌─────────────────────────────────────────┐
│                                         │
│                                         │
│           CARTORIO XYZ                  │
│           Copia Digital                 │
│           30/11/2025                    │
│                                         │
│          [DOCUMENTO AQUI]               │
│                                         │
│                                         │
└─────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Gerar sob Demanda**
- **Condicao:** PDF nao existe ainda
- **Acao:** Sistema gera antes de download

**FA02 - Exportacao Multipla**
- **Condicao:** Usuario seleciona varios
- **Acao:** Sistema gera ZIP

### Excecoes

**EX01 - Documento Restrito**
- **Condicao:** Sem permissao de download
- **Acao:** Sistema bloqueia exportacao

### Pos-condicoes
- Arquivo disponibilizado
- Log de download registrado

### Regras de Negocio Aplicaveis
- RN-026.3: Exportacao de documentos

---

## UC04 - Converter em Lote

### Descricao
Administrador converte multiplos documentos para PDF pesquisavel.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Documentos com OCR
- Permissao de admin

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Admin acessa "Conversao em Lote" | - |
| 2 | - | Exibe filtros de selecao |
| 3 | Admin define criterios | - |
| 4 | - | Lista documentos |
| 5 | Admin seleciona docs | - |
| 6 | Admin configura conversao | - |
| 7 | Admin inicia lote | - |
| 8 | - | Processa em background |
| 9 | - | Notifica conclusao |

### Interface de Conversao em Lote

```
┌─────────────────────────────────────────────────────────────────────┐
│ Conversao para PDF Pesquisavel - Lote                               │
├─────────────────────────────────────────────────────────────────────┤
│ FILTROS                                                             │
│ Status PDF: [Sem PDF Pesquisavel  v]  OCR: [Concluido        v]   │
│ Periodo:    [01/01/2020] ate [31/12/2024]                          │
│ Tipo:       [Todos                v]  Livro: [Todos          v]   │
│                                                                     │
│ [Buscar]                                                           │
├─────────────────────────────────────────────────────────────────────┤
│ RESULTADO: 2.345 documentos sem PDF pesquisavel                     │
│                                                                     │
│ [x] Selecionar Todos (com OCR)                                     │
│ Selecionados: 2.100 (sem OCR: 245 - nao selecionaveis)            │
├─────────────────────────────────────────────────────────────────────┤
│ CONFIGURACAO                                                        │
│                                                                     │
│ Formato: [PDF/A-2u           v]    Qualidade: [Alta          v]   │
│                                                                     │
│ [ ] Sobrescrever existentes                                        │
│ [x] Manter original apos conversao                                 │
│ [x] Notificar ao concluir                                          │
│                                                                     │
│ Estimativa: ~3 horas para 2.100 documentos                         │
│ Espaco necessario: ~4.2 GB                                         │
│                                                                     │
│ [Cancelar]                              [Iniciar Conversao]        │
└─────────────────────────────────────────────────────────────────────┘
```

### Monitoramento de Lote

```
┌─────────────────────────────────────────────────────────────┐
│ Conversao Lote #789 - Em Andamento                          │
├─────────────────────────────────────────────────────────────┤
│ Progresso: [████████████████░░░░] 80%                      │
│                                                             │
│ Total: 2.100       Convertidos: 1.680                      │
│ Sucesso: 1.670     Falhas: 10                              │
│                                                             │
│ Velocidade: 12 docs/min                                    │
│ Tempo Restante: ~35 min                                    │
│                                                             │
│ Espaco Usado: 3.4 GB / 4.2 GB estimado                    │
│                                                             │
│ [Pausar]  [Cancelar]  [Ver Falhas]  [Ver Log]             │
└─────────────────────────────────────────────────────────────┘
```

### Relatorio Final

```
┌─────────────────────────────────────────────────────────────┐
│ Relatorio - Conversao Lote #789                             │
├─────────────────────────────────────────────────────────────┤
│ Status: Concluido                                           │
│ Duracao: 2h 45min                                          │
│                                                             │
│ RESULTADO                                                   │
│ Total Processados: 2.100                                   │
│ Sucesso: 2.090 (99.5%)                                     │
│ Falhas: 10 (0.5%)                                          │
│                                                             │
│ ESPACO                                                      │
│ Tamanho Total: 4.1 GB                                      │
│ Media por Doc: 2.0 MB                                      │
│                                                             │
│ FALHAS                                                      │
│ #12345 - OCR incompleto                                    │
│ #12678 - Imagem corrompida                                 │
│ ... (8 mais)                                               │
│                                                             │
│ [Exportar Relatorio]  [Reprocessar Falhas]  [Fechar]       │
└─────────────────────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Agendar Conversao**
- **Condicao:** Admin quer fora do horario
- **Acao:** Sistema agenda para madrugada

**FA02 - Reprocessar Falhas**
- **Condicao:** Algumas conversoes falharam
- **Acao:** Sistema tenta novamente

### Excecoes

**EX01 - Espaco Insuficiente**
- **Condicao:** Disco cheio
- **Acao:** Sistema alerta e pausa

### Pos-condicoes
- Documentos convertidos
- Relatorio disponivel
- Admin notificado

### Regras de Negocio Aplicaveis
- RN-026.4: Conversao em massa

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-026.1 | RF020 | CN01-CN15 |
| UC02 | RN-026.2 | UC01 | CN16-CN28 |
| UC03 | RN-026.3 | UC01 | CN29-CN40 |
| UC04 | RN-026.4 | UC01 | CN41-CN52 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
