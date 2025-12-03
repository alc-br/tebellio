# Casos de Uso - RF034

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF034 - Exportacao de Resultados
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Exportar Lista para Excel | Usuario exporta resultados em planilha |
| UC02 | Exportar para PDF | Usuario gera relatorio em PDF |
| UC03 | Exportar Documentos em Lote | Usuario baixa multiplos documentos |
| UC04 | Agendar Exportacao | Usuario programa exportacao periodica |

---

## UC01 - Exportar Lista para Excel

### Descricao
Usuario exporta lista de resultados da busca em formato Excel.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Busca realizada com resultados
- Usuario com permissao de exportacao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario realiza busca | - |
| 2 | Clica em "Exportar" | - |
| 3 | - | Exibe opcoes de exportacao |
| 4 | Usuario seleciona "Excel" | - |
| 5 | Usuario escolhe colunas | - |
| 6 | Usuario confirma | - |
| 7 | - | Gera arquivo Excel |
| 8 | - | Disponibiliza download |

### Interface de Exportacao

```
┌─────────────────────────────────────────────────────────┐
│ Exportar Resultados                                     │
├─────────────────────────────────────────────────────────┤
│ Formato: (●) Excel (.xlsx)                             │
│          ( ) CSV (.csv)                                │
│          ( ) PDF (Relatorio)                           │
│                                                         │
│ Registros: 234 documentos                              │
│ [x] Todos os resultados                                │
│ [ ] Apenas selecionados (0)                            │
│ [ ] Pagina atual (20)                                  │
│                                                         │
│ Colunas a Exportar:                                     │
│ [x] Numero do Registro                                 │
│ [x] Tipo de Documento                                  │
│ [x] Nome Principal                                     │
│ [x] Data do Registro                                   │
│ [x] Livro/Pagina                                       │
│ [ ] CPF                                                │
│ [ ] Texto OCR                                          │
│ [ ] Metadados Completos                                │
│                                                         │
│ [Cancelar]                          [Exportar]         │
└─────────────────────────────────────────────────────────┘
```

### Colunas Disponiveis

| Coluna | Tipo | Exemplo |
|--------|------|---------|
| numero_registro | Texto | 12345 |
| tipo | Texto | Nascimento |
| nome_principal | Texto | Joao da Silva |
| data_registro | Data | 15/01/2024 |
| livro | Texto | A-001 |
| pagina | Numero | 125 |
| competencia | Texto | CIVIL |
| serie | Texto | SEDE |
| cpf | Texto | 123.456.789-00 |
| texto_ocr | Texto Longo | ... |

### Estrutura do Excel

```
┌─────┬─────────────┬────────────┬──────────────────┬─────────────┬───────┐
│ #   │ Numero      │ Tipo       │ Nome             │ Data        │ Livro │
├─────┼─────────────┼────────────┼──────────────────┼─────────────┼───────┤
│ 1   │ 12345       │ Nascimento │ Joao da Silva    │ 15/01/2024  │ A-001 │
│ 2   │ 12346       │ Nascimento │ Maria Santos     │ 16/01/2024  │ A-001 │
│ 3   │ 12347       │ Casamento  │ Pedro e Ana      │ 17/01/2024  │ B-001 │
└─────┴─────────────┴────────────┴──────────────────┴─────────────┴───────┘
```

### Limites de Exportacao

| Limite | Valor |
|--------|-------|
| Max Registros | 10.000 |
| Max Tamanho | 50 MB |
| Timeout | 5 minutos |

### Fluxos Alternativos

**FA01 - Exportar como CSV**
- **Condicao:** Usuario prefere CSV
- **Acao:** Sistema gera arquivo CSV

**FA02 - Muitos Registros**
- **Condicao:** > 10.000 resultados
- **Acao:** Sistema sugere filtrar ou agendar

### Excecoes

**EX01 - Timeout**
- **Condicao:** Exportacao demora demais
- **Acao:** Sistema agenda em background

### Pos-condicoes
- Arquivo gerado
- Download disponivel
- Log de exportacao registrado

### Regras de Negocio Aplicaveis
- RN-034.1: Exportacao para Excel

---

## UC02 - Exportar para PDF

### Descricao
Usuario gera relatorio em PDF dos resultados.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Busca com resultados

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario clica em Exportar PDF | - |
| 2 | - | Exibe opcoes de relatorio |
| 3 | Usuario configura layout | - |
| 4 | Usuario confirma | - |
| 5 | - | Gera PDF |
| 6 | - | Disponibiliza download |

### Opcoes de Relatorio PDF

```
┌─────────────────────────────────────────────────────────┐
│ Gerar Relatorio PDF                                     │
├─────────────────────────────────────────────────────────┤
│ Modelo:                                                 │
│ (●) Lista Simples                                      │
│ ( ) Lista com Thumbnails                               │
│ ( ) Relatorio Detalhado                                │
│ ( ) Ficha Individual (1 por pagina)                    │
│                                                         │
│ Cabecalho:                                              │
│ [x] Logo do Cartorio                                   │
│ [x] Data de Geracao                                    │
│ [x] Criterios da Busca                                 │
│                                                         │
│ Rodape:                                                 │
│ [x] Numeracao de Paginas                               │
│ [ ] Assinatura Digital                                 │
│                                                         │
│ Orientacao: [Retrato v]   Tamanho: [A4 v]             │
│                                                         │
│ [Pre-visualizar]              [Gerar PDF]              │
└─────────────────────────────────────────────────────────┘
```

### Modelos de Relatorio

| Modelo | Descricao | Uso |
|--------|-----------|-----|
| Lista Simples | Tabela compacta | Listagens rapidas |
| Com Thumbnails | Tabela + miniatura | Identificacao visual |
| Detalhado | Todos metadados | Documentacao completa |
| Ficha Individual | 1 documento/pagina | Impressao individual |

### Estrutura do PDF

```
┌─────────────────────────────────────────────┐
│ [LOGO]  Cartorio XYZ                        │
│         Relatorio de Busca                  │
│         Gerado em: 30/11/2025               │
├─────────────────────────────────────────────┤
│ Criterios: "joao silva" + Nascimento + 2024 │
│ Resultados: 234 documentos                  │
├─────────────────────────────────────────────┤
│                                             │
│ # | Numero | Tipo | Nome | Data | Livro    │
│---|--------|------|------|------|----------|
│ 1 | 12345  | Nasc | Joao | 15/01| A-001   │
│ 2 | 12346  | Nasc | Maria| 16/01| A-001   │
│ ...                                         │
│                                             │
├─────────────────────────────────────────────┤
│                              Pagina 1 de 12 │
└─────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Pre-visualizacao**
- **Condicao:** Usuario quer ver antes
- **Acao:** Sistema exibe preview no navegador

**FA02 - PDF com Assinatura**
- **Condicao:** Usuario solicita assinatura
- **Acao:** Sistema aplica certificado digital

### Excecoes

**EX01 - PDF Muito Grande**
- **Condicao:** > 100 paginas
- **Acao:** Sistema sugere dividir

### Pos-condicoes
- PDF gerado
- Download disponivel

### Regras de Negocio Aplicaveis
- RN-034.2: Relatorio PDF

---

## UC03 - Exportar Documentos em Lote

### Descricao
Usuario baixa multiplos documentos em arquivo ZIP.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Documentos selecionados
- Permissao de download

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario seleciona documentos | - |
| 2 | Clica em "Baixar Selecionados" | - |
| 3 | - | Exibe opcoes de download |
| 4 | Usuario configura formato | - |
| 5 | Usuario confirma | - |
| 6 | - | Compacta documentos |
| 7 | - | Disponibiliza ZIP |

### Interface de Download em Lote

```
┌─────────────────────────────────────────────────────────┐
│ Download em Lote                                        │
├─────────────────────────────────────────────────────────┤
│ Documentos Selecionados: 15                            │
│ Tamanho Estimado: 45 MB                                │
│                                                         │
│ Formato dos Arquivos:                                   │
│ (●) PDF Pesquisavel                                    │
│ ( ) PDF/A (Arquivamento)                               │
│ ( ) Imagem Original (TIFF/JPEG)                        │
│                                                         │
│ Organizacao:                                            │
│ (●) Pasta Unica                                        │
│ ( ) Por Tipo de Documento                              │
│ ( ) Por Livro                                          │
│ ( ) Por Data                                           │
│                                                         │
│ Nomenclatura:                                           │
│ [numero_tipo_nome.pdf              v]                  │
│ Preview: 12345_nascimento_joao_silva.pdf               │
│                                                         │
│ [ ] Incluir relatorio de indice                        │
│ [ ] Incluir metadados em JSON                          │
│                                                         │
│ [Cancelar]                    [Baixar ZIP]             │
└─────────────────────────────────────────────────────────┘
```

### Estrutura do ZIP

```
download_20251130_143000.zip
├── 12345_nascimento_joao_silva.pdf
├── 12346_nascimento_maria_santos.pdf
├── 12347_casamento_pedro_ana.pdf
├── ...
├── indice.xlsx           (opcional)
└── metadados.json        (opcional)
```

### Organizacao por Pasta

```
Por Tipo:
├── Nascimento/
│   ├── 12345_joao_silva.pdf
│   └── 12346_maria_santos.pdf
├── Casamento/
│   └── 12347_pedro_ana.pdf
└── indice.xlsx

Por Livro:
├── A-001/
│   ├── pag_125_12345.pdf
│   └── pag_127_12346.pdf
├── B-001/
│   └── pag_045_12347.pdf
└── indice.xlsx
```

### Limites

| Limite | Valor |
|--------|-------|
| Max Documentos | 100 |
| Max Tamanho ZIP | 500 MB |
| Timeout | 10 minutos |

### Fluxos Alternativos

**FA01 - Download Grande**
- **Condicao:** > 100 MB
- **Acao:** Sistema processa em background e notifica

**FA02 - Link Temporario**
- **Condicao:** ZIP muito grande
- **Acao:** Sistema gera link valido por 24h

### Excecoes

**EX01 - Documento Sem Arquivo**
- **Condicao:** PDF nao existe
- **Acao:** Sistema pula e registra no log

### Pos-condicoes
- ZIP gerado
- Download disponivel
- Log registrado

### Regras de Negocio Aplicaveis
- RN-034.3: Download em lote

---

## UC04 - Agendar Exportacao

### Descricao
Usuario programa exportacao periodica automatica.

### Atores
- Usuario Autenticado
- Administrador

### Pre-condicoes
- Busca ou filtro definido
- Permissao de agendamento

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario configura busca/filtros | - |
| 2 | Clica em "Agendar Exportacao" | - |
| 3 | - | Exibe formulario de agendamento |
| 4 | Usuario define frequencia | - |
| 5 | Usuario define destino | - |
| 6 | Usuario confirma | - |
| 7 | - | Cria job agendado |
| 8 | - | Executa na frequencia definida |

### Interface de Agendamento

```
┌─────────────────────────────────────────────────────────┐
│ Agendar Exportacao Automatica                           │
├─────────────────────────────────────────────────────────┤
│ Busca/Filtros a Exportar:                              │
│ Query: "nascimento" + Data: ultimo mes                 │
│                                                         │
│ Frequencia:                                             │
│ ( ) Diario                                             │
│ (●) Semanal (Segunda-feira)                            │
│ ( ) Mensal (Dia 1)                                     │
│ ( ) Personalizado [Cron: ________]                     │
│                                                         │
│ Horario: [06:00 v]                                     │
│                                                         │
│ Formato: [Excel (.xlsx) v]                             │
│                                                         │
│ Destino:                                                │
│ [x] Enviar por e-mail                                  │
│     Para: [relatorios@cartorio.com.br         ]        │
│ [ ] Salvar em pasta compartilhada                      │
│     Caminho: [________________________]                │
│ [ ] Webhook/API                                        │
│     URL: [________________________]                    │
│                                                         │
│ Nome do Agendamento:                                    │
│ [Relatorio Semanal Nascimentos               ]         │
│                                                         │
│ [Cancelar]                          [Agendar]          │
└─────────────────────────────────────────────────────────┘
```

### Frequencias

| Frequencia | Descricao |
|------------|-----------|
| Diario | Todo dia no horario |
| Semanal | Dia da semana especifico |
| Mensal | Dia do mes especifico |
| Cron | Expressao cron customizada |

### Destinos de Exportacao

| Destino | Descricao |
|---------|-----------|
| E-mail | Envia como anexo |
| Pasta | Salva em diretorio |
| Webhook | POST para URL |
| FTP/SFTP | Upload para servidor |
| S3 | Amazon S3 bucket |

### Gerenciamento de Agendamentos

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Meus Agendamentos                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│ Nome                    │ Frequencia │ Proxima │ Status │ Acoes        │
│─────────────────────────│────────────│─────────│────────│──────────────│
│ Rel. Semanal Nasc.     │ Seg 06:00  │ 02/12   │ ✓ Ativo│ [E] [P] [X] │
│ Rel. Mensal Completo   │ Dia 1 00:00│ 01/12   │ ✓ Ativo│ [E] [P] [X] │
│ Backup Diario          │ Diario 23:00│ Hoje   │ ⏸ Pausa│ [E] [▶] [X] │
│                                                                         │
│ [E] Editar  [P] Pausar  [▶] Retomar  [X] Excluir                       │
└─────────────────────────────────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Executar Agora**
- **Condicao:** Usuario quer testar
- **Acao:** Sistema executa imediatamente

**FA02 - Pausar Agendamento**
- **Condicao:** Usuario quer suspender
- **Acao:** Sistema pausa sem excluir

### Excecoes

**EX01 - Falha na Execucao**
- **Condicao:** Job falha
- **Acao:** Sistema notifica e tenta novamente

**EX02 - E-mail Invalido**
- **Condicao:** E-mail nao entrega
- **Acao:** Sistema notifica admin

### Pos-condicoes
- Agendamento criado
- Job sera executado na frequencia

### Regras de Negocio Aplicaveis
- RN-034.4: Exportacao agendada

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-034.1 | RF030 | CN01-CN15 |
| UC02 | RN-034.2 | RF030 | CN16-CN28 |
| UC03 | RN-034.3 | RF030 | CN29-CN42 |
| UC04 | RN-034.4 | UC01, UC02, UC03 | CN43-CN55 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
