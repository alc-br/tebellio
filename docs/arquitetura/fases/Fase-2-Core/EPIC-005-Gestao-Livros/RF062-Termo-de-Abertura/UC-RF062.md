# Casos de Uso - RF062

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF062 - Termo de Abertura
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Gerar Termo de Abertura | Sistema gera termo automaticamente |
| UC02 | Configurar Modelo de Termo | Admin define template do termo |
| UC03 | Visualizar Termo | Usuario visualiza termo gerado |
| UC04 | Assinar Termo Digitalmente | Responsavel assina termo |
| UC05 | Reimprimir Termo | Usuario gera nova via do termo |

---

## UC01 - Gerar Termo de Abertura

### Descricao
Sistema gera automaticamente o Termo de Abertura como primeira pagina do livro.

### Atores
- Sistema (automatico)
- Administrador (solicitante)

### Pre-condicoes
- Livro recem-criado
- Modelo de termo configurado para a competencia

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Admin abre novo livro | - |
| 2 | - | Identifica modelo de termo da competencia |
| 3 | - | Coleta dados do livro |
| 4 | - | Substitui variaveis no modelo |
| 5 | - | Gera documento PDF |
| 6 | - | Vincula termo como pagina 0 do livro |
| 7 | - | Marca termo como pendente de assinatura |
| 8 | - | Notifica responsavel para assinatura |

### Dados do Termo

| Variavel | Origem | Exemplo |
|----------|--------|---------|
| {{NUMERO_LIVRO}} | Livro | "025" |
| {{TIPO_LIVRO}} | Tipo | "Livro A - Nascimentos" |
| {{SERIE}} | Serie | "SEDE" |
| {{DATA_ABERTURA}} | Sistema | "30 de novembro de 2025" |
| {{TOTAL_FOLHAS}} | Livro | "500 (quinhentas)" |
| {{CARTORIO_NOME}} | Tenant | "1o Oficio de Registro Civil" |
| {{CARTORIO_CNS}} | Tenant | "12345-6" |
| {{RESPONSAVEL}} | Usuario | "Joao da Silva" |
| {{COMARCA}} | Competencia | "Sao Paulo/SP" |

### Modelo Padrao de Termo

```
TERMO DE ABERTURA

Aos {{DATA_ABERTURA}}, neste {{CARTORIO_NOME}}, da Comarca de
{{COMARCA}}, {{RESPONSAVEL}}, abro o presente {{TIPO_LIVRO}},
numero {{NUMERO_LIVRO}}, pertencente a Serie {{SERIE}}, contendo
{{TOTAL_FOLHAS}} folhas numeradas e rubricadas, destinado ao
registro de {{FINALIDADE}}.

O referido e verdade e dou fe.

{{LOCAL}}, {{DATA_ABERTURA}}.

_____________________________
{{RESPONSAVEL}}
{{CARGO}}
```

### Fluxos Alternativos

**FA01 - Termo Manual**
- **Condicao:** Modelo permite edicao
- **Acao:** Sistema exibe editor para ajustes antes de gerar

**FA02 - Termo de Livro Importado**
- **Condicao:** Livro migrado de outro sistema
- **Acao:** Admin pode anexar termo original digitalizado

### Excecoes

**EX01 - Modelo Nao Configurado**
- **Condicao:** Competencia sem modelo de termo
- **Acao:** Sistema cria livro sem termo, alerta admin

**EX02 - Erro na Geracao**
- **Condicao:** Falha ao gerar PDF
- **Acao:** Sistema registra erro, permite gerar manualmente

### Pos-condicoes
- Termo gerado e vinculado ao livro
- Pendente assinatura digital

### Regras de Negocio Aplicaveis
- RN-062.1: Termo e primeira pagina do livro
- RN-062.2: Modelo configuravel por competencia

---

## UC02 - Configurar Modelo de Termo

### Descricao
Administrador define o template do termo de abertura para uma competencia.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario com permissao de configuracao
- Competencia selecionada

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa "Configuracoes > Modelos > Termo Abertura" | - |
| 2 | Seleciona competencia | - |
| 3 | - | Carrega modelo atual ou padrao |
| 4 | - | Exibe editor de template |
| 5 | Edita texto do modelo | - |
| 6 | Insere variaveis disponiveis | - |
| 7 | Clica em "Preview" | Sistema gera exemplo |
| 8 | Clica em "Salvar" | - |
| 9 | - | Valida template |
| 10 | - | Salva modelo |

### Editor de Template

| Recurso | Descricao |
|---------|-----------|
| Editor WYSIWYG | Formatacao visual |
| Variaveis | Lista de variaveis disponiveis |
| Preview | Visualizacao com dados de exemplo |
| Versoes | Historico de alteracoes |

### Variaveis Disponiveis

| Categoria | Variaveis |
|-----------|-----------|
| Livro | NUMERO_LIVRO, TIPO_LIVRO, SERIE, TOTAL_FOLHAS |
| Datas | DATA_ABERTURA, DATA_EXTENSO, ANO |
| Cartorio | CARTORIO_NOME, CNS, COMARCA, ENDERECO |
| Responsavel | RESPONSAVEL, CARGO, CPF |
| Outros | FINALIDADE, OBSERVACOES |

### Fluxos Alternativos

**FA01 - Importar Modelo Padrao**
- **Condicao:** Admin clica em "Usar Padrao CNJ"
- **Acao:** Sistema carrega modelo oficial

**FA02 - Duplicar de Outra Competencia**
- **Condicao:** Admin seleciona competencia fonte
- **Acao:** Sistema copia modelo

### Excecoes

**EX01 - Variavel Invalida**
- **Condicao:** Template contem variavel inexistente
- **Acao:** Sistema destaca erro no editor

### Pos-condicoes
- Modelo salvo
- Aplicado a novos livros

### Regras de Negocio Aplicaveis
- RN-062.2: Modelo por competencia
- RN-062.3: Variaveis padronizadas

---

## UC03 - Visualizar Termo

### Descricao
Usuario visualiza o termo de abertura de um livro.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Termo gerado para o livro
- Usuario com acesso ao livro

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Na visualizacao do livro, clica em "Termo de Abertura" | - |
| 2 | - | Carrega documento do termo |
| 3 | - | Exibe visualizador de PDF |

### Visualizador

| Recurso | Descricao |
|---------|-----------|
| Zoom | Ampliar/reduzir |
| Download | Baixar copia |
| Imprimir | Enviar para impressora |
| Assinatura | Status da assinatura digital |

### Informacoes de Assinatura

| Campo | Descricao |
|-------|-----------|
| Status | Assinado / Pendente |
| Assinante | Nome de quem assinou |
| Data/Hora | Quando foi assinado |
| Certificado | Dados do certificado digital |
| Validacao | Link para validar assinatura |

### Fluxos Alternativos

**FA01 - Download**
- **Condicao:** Usuario clica em "Download"
- **Acao:** Sistema baixa PDF do termo

**FA02 - Verificar Assinatura**
- **Condicao:** Usuario clica em "Validar Assinatura"
- **Acao:** Sistema exibe detalhes da assinatura

### Excecoes

**EX01 - Termo Nao Encontrado**
- **Condicao:** Livro sem termo
- **Acao:** Sistema exibe mensagem e opcao de gerar

### Pos-condicoes
- Nenhuma alteracao

### Regras de Negocio Aplicaveis
- Nenhuma especifica

---

## UC04 - Assinar Termo Digitalmente

### Descricao
Responsavel do cartorio assina digitalmente o termo de abertura.

### Atores
- Responsavel (Tabeliao/Registrador)

### Pre-condicoes
- Termo gerado e pendente
- Usuario com certificado digital configurado
- Permissao de assinatura

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa termo pendente de assinatura | - |
| 2 | Clica em "Assinar Termo" | - |
| 3 | - | Solicita selecao de certificado |
| 4 | Seleciona certificado | - |
| 5 | Informa PIN do certificado | - |
| 6 | - | Valida certificado |
| 7 | - | Aplica assinatura digital no PDF |
| 8 | - | Atualiza status do termo |
| 9 | - | Notifica sobre assinatura |
| 10 | - | Exibe termo assinado |

### Tipos de Certificado

| Tipo | Descricao |
|------|-----------|
| A1 | Arquivo PFX no computador |
| A3 | Token USB ou Smart Card |
| Cloud | Certificado em nuvem |

### Validacoes do Certificado

| Validacao | Descricao |
|-----------|-----------|
| Validade | Certificado nao expirado |
| Revogacao | Nao esta revogado (CRL/OCSP) |
| Titular | Nome confere com usuario |
| Tipo | ICP-Brasil valido |

### Fluxos Alternativos

**FA01 - Assinatura em Lote**
- **Condicao:** Multiplos termos pendentes
- **Acao:** Sistema permite assinar varios de uma vez

**FA02 - Delegacao de Assinatura**
- **Condicao:** Responsavel delega a substituto
- **Acao:** Substituto assina com seu certificado, referenciando delegacao

### Excecoes

**EX01 - Certificado Invalido**
- **Condicao:** Certificado expirado ou revogado
- **Acao:** Sistema bloqueia assinatura

**EX02 - PIN Incorreto**
- **Condicao:** Senha do certificado errada
- **Acao:** Sistema permite novas tentativas (max 3)

**EX03 - Falha na Assinatura**
- **Condicao:** Erro tecnico
- **Acao:** Sistema registra erro e permite retry

### Pos-condicoes
- Termo assinado digitalmente
- Livro pronto para uso
- Log de assinatura registrado

### Regras de Negocio Aplicaveis
- RN-062.4: Assinatura digital obrigatoria

---

## UC05 - Reimprimir Termo

### Descricao
Usuario gera nova via do termo de abertura para impressao.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Termo existe para o livro
- Usuario com permissao de visualizacao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Na visualizacao do termo, clica em "Imprimir" | - |
| 2 | - | Gera versao para impressao |
| 3 | - | Abre dialogo de impressao |
| 4 | Usuario configura impressora | - |
| 5 | Usuario confirma impressao | - |
| 6 | - | Registra log de impressao |

### Opcoes de Impressao

| Opcao | Descricao |
|-------|-----------|
| Copia Integral | Termo completo |
| Com QR Code | Inclui QR para validacao |
| Segunda Via | Marca d'agua "Segunda Via" |

### Fluxos Alternativos

**FA01 - Gerar PDF para Impressao**
- **Condicao:** Usuario prefere salvar antes de imprimir
- **Acao:** Sistema gera PDF otimizado para impressao

### Excecoes

Nenhuma

### Pos-condicoes
- Impressao realizada
- Log de impressao registrado

### Regras de Negocio Aplicaveis
- Nenhuma especifica

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-062.1, RN-062.2 | RF061 | CN01-CN12 |
| UC02 | RN-062.2, RN-062.3 | - | CN13-CN22 |
| UC03 | - | UC01 | CN23-CN28 |
| UC04 | RN-062.4 | UC01 | CN29-CN40 |
| UC05 | - | UC01 | CN41-CN45 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
