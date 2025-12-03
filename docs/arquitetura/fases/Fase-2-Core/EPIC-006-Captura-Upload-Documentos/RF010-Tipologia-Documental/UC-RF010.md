# Casos de Uso - RF010

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF010 - Tipologia Documental
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Classificar Documento como Ato de Livro | Usuario vincula documento a folha numerada |
| UC02 | Classificar Documento de Pasta | Usuario armazena documento auxiliar |
| UC03 | Configurar Tipos Documentais | Admin define tipos disponiveis |
| UC04 | Converter Tipo Documental | Admin altera classificacao de documento |

---

## UC01 - Classificar Documento como Ato de Livro

### Descricao
Usuario classifica documento como Ato de Livro, vinculando-o a folhas numeradas em livro especifico.

### Atores
- Operador/Escrevente

### Pre-condicoes
- Livro existe e esta aberto
- Usuario com permissao de upload
- Documento sendo enviado

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario inicia upload | - |
| 2 | - | Solicita tipo de documento |
| 3 | Usuario seleciona "Ato de Livro" | - |
| 4 | - | Exibe selecao de livro/pagina |
| 5 | Usuario seleciona livro | - |
| 6 | - | Sugere proxima pagina disponivel |
| 7 | Usuario confirma ou ajusta pagina | - |
| 8 | - | Valida vinculacao |
| 9 | - | Processa upload |
| 10 | - | Vincula documento a folha |

### Caracteristicas do Ato de Livro

| Caracteristica | Descricao |
|----------------|-----------|
| Vinculacao | Obrigatoria a livro e pagina |
| Numeracao | Sequencial dentro do livro |
| Paginacao | Respeita modo do livro (simplex/duplex) |
| Integridade | Hash calculado e armazenado |
| Imutabilidade | Nao pode ser excluido apos confirmacao |

### Campos Obrigatorios

| Campo | Tipo | Descricao |
|-------|------|-----------|
| Livro | Select | Livro destino |
| Pagina | Numero | Numero da pagina |
| Tipo de Ato | Select | Nascimento, Casamento, etc |
| Face | Select | Frente/Verso (se duplex) |

### Fluxos Alternativos

**FA01 - Multiplas Paginas**
- **Condicao:** Ato ocupa varias paginas
- **Acao:** Sistema permite definir intervalo

**FA02 - Pagina Especifica**
- **Condicao:** Usuario indica pagina diferente da sugerida
- **Acao:** Sistema valida disponibilidade

### Excecoes

**EX01 - Pagina Ocupada**
- **Condicao:** Pagina ja tem documento
- **Acao:** Sistema bloqueia ou solicita confirmacao de substituicao

**EX02 - Livro Fechado**
- **Condicao:** Livro nao aceita novas insercoes
- **Acao:** Sistema bloqueia "Livro fechado"

### Pos-condicoes
- Documento vinculado ao livro
- Pagina marcada como ocupada
- Metadados registrados

### Regras de Negocio Aplicaveis
- RN-010.1: Atos vinculados a folhas numeradas

---

## UC02 - Classificar Documento de Pasta

### Descricao
Usuario armazena documento auxiliar sem vinculacao a livro (documentos de suporte, anexos).

### Atores
- Operador/Escrevente

### Pre-condicoes
- Usuario com permissao de upload
- Pasta/processo de destino (opcional)

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario inicia upload | - |
| 2 | - | Solicita tipo de documento |
| 3 | Usuario seleciona "Documento de Pasta" | - |
| 4 | - | Exibe formulario de metadados |
| 5 | Usuario preenche informacoes | - |
| 6 | Usuario seleciona pasta destino | - |
| 7 | - | Processa upload |
| 8 | - | Armazena documento |

### Caracteristicas do Documento de Pasta

| Caracteristica | Descricao |
|----------------|-----------|
| Vinculacao | Opcional (pasta ou avulso) |
| Numeracao | Automatica, nao sequencial de livro |
| Organizacao | Por pasta/processo/categoria |
| Flexibilidade | Pode ser excluido/substituido |
| Retencao | Conforme politica configurada |

### Campos do Formulario

| Campo | Tipo | Obrigatorio |
|-------|------|-------------|
| Titulo | Texto | Sim |
| Tipo | Select | Sim |
| Pasta/Processo | Select | Nao |
| Descricao | Textarea | Nao |
| Tags | Multi-select | Nao |
| Validade | Date | Nao |

### Tipos de Documentos de Pasta

| Tipo | Descricao |
|------|-----------|
| IDENTIDADE | RG, CPF, CNH |
| COMPROVANTE | Residencia, renda |
| PROCURACAO | Procuracoes particulares |
| CERTIDAO | Certidoes de outros cartorios |
| ANEXO | Documentos anexos a atos |
| CORRESPONDENCIA | Oficios, comunicados |
| OUTROS | Documentos diversos |

### Fluxos Alternativos

**FA01 - Documento Avulso**
- **Condicao:** Usuario nao seleciona pasta
- **Acao:** Sistema armazena em area geral

**FA02 - Vincular a Ato**
- **Condicao:** Usuario vincula como anexo de ato
- **Acao:** Sistema cria relacionamento

### Excecoes

**EX01 - Pasta Nao Encontrada**
- **Condicao:** Pasta foi excluida
- **Acao:** Sistema permite criar nova pasta

### Pos-condicoes
- Documento armazenado
- Metadados indexados
- Disponivel para busca

### Regras de Negocio Aplicaveis
- RN-010.2: Documentos auxiliares sem numeracao

---

## UC03 - Configurar Tipos Documentais

### Descricao
Administrador define os tipos de documentos disponiveis no sistema.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario com permissao de configuracao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa "Configuracoes > Tipos Documentais" | - |
| 2 | - | Lista tipos existentes |
| 3 | Admin clica em "Novo Tipo" | - |
| 4 | - | Exibe formulario |
| 5 | Admin preenche dados | - |
| 6 | Admin define categoria (Ato/Pasta) | - |
| 7 | Admin clica em "Salvar" | - |
| 8 | - | Valida e salva tipo |

### Campos do Tipo Documental

| Campo | Tipo | Descricao |
|-------|------|-----------|
| Codigo | Texto | Identificador unico |
| Nome | Texto | Nome do tipo |
| Categoria | Select | ATO_LIVRO ou DOCUMENTO_PASTA |
| Competencias | Multi-select | Competencias que usam |
| Metadados | Config | Campos obrigatorios |
| Retencao | Numero | Tempo de retencao (anos) |
| Ativo | Boolean | Status |

### Fluxos Alternativos

**FA01 - Editar Tipo**
- **Condicao:** Admin edita tipo existente
- **Acao:** Sistema valida impacto em documentos

**FA02 - Desativar Tipo**
- **Condicao:** Tipo nao sera mais usado
- **Acao:** Sistema desativa sem excluir

### Excecoes

**EX01 - Tipo em Uso**
- **Condicao:** Tipo possui documentos vinculados
- **Acao:** Sistema impede exclusao

### Pos-condicoes
- Tipo configurado
- Disponivel para selecao

### Regras de Negocio Aplicaveis
- RN-010.3: Tipos configuraveis

---

## UC04 - Converter Tipo Documental

### Descricao
Administrador altera classificacao de documento (excecional).

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Documento existe
- Usuario com permissao especial
- Justificativa valida

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Admin localiza documento | - |
| 2 | Clica em "Alterar Tipo" | - |
| 3 | - | Exibe opcoes de conversao |
| 4 | Admin seleciona novo tipo | - |
| 5 | Admin informa justificativa | - |
| 6 | - | Valida compatibilidade |
| 7 | - | Solicita confirmacao |
| 8 | Admin confirma | - |
| 9 | - | Converte documento |
| 10 | - | Registra auditoria |

### Conversoes Permitidas

| De | Para | Permitido | Condicoes |
|----|------|-----------|-----------|
| Pasta | Ato de Livro | Sim | Se livro e pagina disponiveis |
| Ato de Livro | Pasta | Restrito | Requer aprovacao especial |

### Fluxos Alternativos

**FA01 - Conversao Negada**
- **Condicao:** Conversao nao permitida
- **Acao:** Sistema explica motivo

### Excecoes

**EX01 - Ato Ja Assinado**
- **Condicao:** Ato de livro tem assinatura
- **Acao:** Sistema bloqueia conversao

### Pos-condicoes
- Documento reclassificado
- Auditoria registrada

### Regras de Negocio Aplicaveis
- RN-010.3: Conversao restrita

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-010.1 | RF061 | CN01-CN15 |
| UC02 | RN-010.2 | - | CN16-CN25 |
| UC03 | RN-010.3 | - | CN26-CN32 |
| UC04 | RN-010.3 | UC01, UC02 | CN33-CN40 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
