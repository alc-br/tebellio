# Casos de Uso - RF063

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF063 - Fechamento de Livro
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Fechar Livro | Admin encerra livro para novas insercoes |
| UC02 | Gerar Termo de Encerramento | Sistema gera termo de fechamento |
| UC03 | Reabrir Livro | Admin reabre livro fechado (excecional) |
| UC04 | Registrar Retificacao | Usuario registra retificacao em livro fechado |
| UC05 | Arquivar Livro | Admin move livro para arquivo historico |

---

## UC01 - Fechar Livro

### Descricao
Administrador encerra um livro, impedindo novas insercoes de atos.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Livro com status ABERTO
- Usuario com permissao de fechamento
- Todos os atos do livro finalizados

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Na visualizacao do livro, clica em "Fechar Livro" | - |
| 2 | - | Verifica pendencias do livro |
| 3 | - | Exibe resumo do fechamento |
| 4 | - | Solicita motivo do fechamento |
| 5 | Admin seleciona motivo | - |
| 6 | Admin confirma fechamento | - |
| 7 | - | Altera status para FECHADO |
| 8 | - | Bloqueia novas insercoes |
| 9 | - | Inicia geracao do Termo de Encerramento |
| 10 | - | Exibe mensagem de sucesso |

### Resumo do Fechamento

| Informacao | Valor |
|------------|-------|
| Primeiro Ato | Numero e data |
| Ultimo Ato | Numero e data |
| Total de Atos | Quantidade |
| Folhas Utilizadas | X de Y |
| Paginas Preenchidas | Total |
| Pendencias | Se houver |

### Motivos de Fechamento

| Motivo | Descricao |
|--------|-----------|
| LIMITE_FOLHAS | Atingiu limite de folhas |
| ENCERRAMENTO_ANUAL | Fechamento anual obrigatorio |
| SUBSTITUICAO | Abertura de novo livro |
| ORDEM_JUDICIAL | Determinacao judicial |
| OUTRO | Outro motivo (informar) |

### Validacoes Pre-Fechamento

| Validacao | Obrigatoria | Descricao |
|-----------|-------------|-----------|
| Atos Pendentes | Sim | Nenhum ato em rascunho |
| Digitalizacao | Configuravel | Todos atos digitalizados |
| Assinaturas | Configuravel | Todos atos assinados |
| Lacunas | Alerta | Verificar lacunas de numeracao |

### Fluxos Alternativos

**FA01 - Fechamento com Pendencias**
- **Condicao:** Existem pendencias nao bloqueantes
- **Acao:** Sistema alerta e permite prosseguir com justificativa

**FA02 - Fechamento Antecipado**
- **Condicao:** Livro nao atingiu limite
- **Acao:** Sistema solicita justificativa obrigatoria

### Excecoes

**EX01 - Atos Pendentes**
- **Condicao:** Existem atos em rascunho
- **Acao:** Sistema bloqueia "Finalize os atos pendentes antes de fechar"

**EX02 - Livro Ja Fechado**
- **Condicao:** Livro nao esta ABERTO
- **Acao:** Sistema informa status atual

### Pos-condicoes
- Livro com status FECHADO
- Novas insercoes bloqueadas
- Retificacoes ainda permitidas
- Termo de Encerramento gerado

### Regras de Negocio Aplicaveis
- RN-063.1: Fechamento impede novas insercoes
- RN-063.2: Retificacoes permitidas via processo

---

## UC02 - Gerar Termo de Encerramento

### Descricao
Sistema gera automaticamente o Termo de Encerramento ao fechar o livro.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Livro sendo fechado
- Modelo de termo configurado

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Fechamento do livro iniciado |
| 2 | - | Coleta estatisticas do livro |
| 3 | - | Identifica modelo de termo |
| 4 | - | Substitui variaveis |
| 5 | - | Gera documento PDF |
| 6 | - | Vincula como ultima pagina |
| 7 | - | Marca pendente de assinatura |

### Dados do Termo de Encerramento

| Variavel | Origem |
|----------|--------|
| {{NUMERO_LIVRO}} | Livro |
| {{DATA_ABERTURA}} | Livro |
| {{DATA_ENCERRAMENTO}} | Sistema |
| {{PRIMEIRO_ATO}} | Estatisticas |
| {{ULTIMO_ATO}} | Estatisticas |
| {{TOTAL_ATOS}} | Estatisticas |
| {{FOLHAS_UTILIZADAS}} | Estatisticas |
| {{FOLHAS_EM_BRANCO}} | Calculo |
| {{MOTIVO}} | Fechamento |

### Modelo Padrao

```
TERMO DE ENCERRAMENTO

Contém este {{TIPO_LIVRO}} numero {{NUMERO_LIVRO}}, da Serie
{{SERIE}}, {{TOTAL_FOLHAS}} folhas, das quais {{FOLHAS_UTILIZADAS}}
foram utilizadas e {{FOLHAS_EM_BRANCO}} encontram-se em branco,
devidamente inutilizadas.

O primeiro ato foi registrado em {{DATA_PRIMEIRO_ATO}}, sob numero
{{NUMERO_PRIMEIRO_ATO}}, e o ultimo em {{DATA_ULTIMO_ATO}}, sob
numero {{NUMERO_ULTIMO_ATO}}, perfazendo um total de {{TOTAL_ATOS}}
atos registrados.

Encerro o presente livro por {{MOTIVO_EXTENSO}}.

{{LOCAL}}, {{DATA_ENCERRAMENTO}}.

_____________________________
{{RESPONSAVEL}}
{{CARGO}}
```

### Fluxos Alternativos

**FA01 - Termo com Observacoes**
- **Condicao:** Admin adiciona observacoes no fechamento
- **Acao:** Sistema inclui observacoes no termo

### Excecoes

**EX01 - Modelo Nao Encontrado**
- **Condicao:** Sem modelo de encerramento
- **Acao:** Sistema usa modelo generico

### Pos-condicoes
- Termo gerado
- Pendente assinatura

### Regras de Negocio Aplicaveis
- RN-063.3: Termo de encerramento obrigatorio
- RN-063.4: Modelo configuravel

---

## UC03 - Reabrir Livro

### Descricao
Administrador reabre livro fechado em situacoes excepcionais.

### Atores
- Administrador do Cartorio
- Super Admin (autorizacao)

### Pre-condicoes
- Livro com status FECHADO
- Justificativa valida
- Aprovacao de nivel superior (configuravel)

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Na visualizacao do livro, clica em "Reabrir Livro" | - |
| 2 | - | Exibe alerta sobre excepcionalidade |
| 3 | - | Solicita justificativa detalhada |
| 4 | Admin preenche justificativa | - |
| 5 | - | Solicita autorizacao de nivel superior |
| 6 | Super Admin autoriza | - |
| 7 | - | Invalida Termo de Encerramento |
| 8 | - | Altera status para ABERTO |
| 9 | - | Registra evento com detalhes |
| 10 | - | Exibe mensagem de sucesso |

### Campos da Solicitacao

| Campo | Tipo | Obrigatorio |
|-------|------|-------------|
| Justificativa | Textarea | Sim |
| Motivo | Select | Sim |
| Documento Comprobatorio | Upload | Configuravel |

### Motivos de Reabertura

| Motivo | Descricao |
|--------|-----------|
| ERRO_FECHAMENTO | Livro fechado por engano |
| ORDEM_JUDICIAL | Determinacao judicial |
| CORRECAO | Necessidade de correcao |
| COMPLEMENTO | Registro pendente |

### Fluxo de Aprovacao

```
[Admin Solicita] -> [Super Admin Avalia] -> [Aprova/Rejeita]
                                                   |
                              [Se aprovado] -> [Livro Reaberto]
                              [Se rejeitado] -> [Solicitacao negada]
```

### Fluxos Alternativos

**FA01 - Reabertura Direta**
- **Condicao:** Configuracao permite sem aprovacao
- **Acao:** Admin reabre diretamente

**FA02 - Rejeitado**
- **Condicao:** Super Admin rejeita
- **Acao:** Sistema notifica admin, mantem livro fechado

### Excecoes

**EX01 - Livro Arquivado**
- **Condicao:** Livro com status ARQUIVADO
- **Acao:** Sistema bloqueia "Livros arquivados nao podem ser reabertos"

**EX02 - Novo Livro Aberto**
- **Condicao:** Ja existe livro posterior aberto
- **Acao:** Sistema alerta sobre sequencia

### Pos-condicoes
- Livro reaberto
- Termo de Encerramento invalidado
- Log de auditoria detalhado

### Regras de Negocio Aplicaveis
- RN-063.5: Reabertura excepcional com autorizacao

---

## UC04 - Registrar Retificacao

### Descricao
Usuario registra retificacao em ato de livro fechado.

### Atores
- Escrevente/Registrador

### Pre-condicoes
- Livro fechado
- Ato existe no livro
- Usuario com permissao de retificacao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Localiza ato a retificar | - |
| 2 | Clica em "Retificar" | - |
| 3 | - | Exibe formulario de retificacao |
| 4 | Informa tipo de retificacao | - |
| 5 | Descreve alteracao | - |
| 6 | Anexa documento comprobatorio | - |
| 7 | Clica em "Registrar" | - |
| 8 | - | Valida dados |
| 9 | - | Cria averbacao/retificacao |
| 10 | - | Vincula ao ato original |
| 11 | - | Exibe confirmacao |

### Tipos de Retificacao

| Tipo | Descricao |
|------|-----------|
| ADMINISTRATIVA | Correcao de erro material |
| JUDICIAL | Por ordem judicial |
| AVERBACAO | Anotacao complementar |
| CANCELAMENTO | Cancelamento do ato |

### Campos do Formulario

| Campo | Tipo | Obrigatorio |
|-------|------|-------------|
| Tipo | Select | Sim |
| Fundamento Legal | Texto | Sim |
| Descricao Alteracao | Textarea | Sim |
| Valor Anterior | Texto | Sim |
| Valor Corrigido | Texto | Sim |
| Documento Base | Upload | Configuravel |
| Numero Processo | Texto | Se judicial |

### Vinculacao

```
Ato Original (Livro Fechado)
    |
    +-- Retificacao 1 (Administrativa)
    |
    +-- Averbacao 1 (Casamento)
    |
    +-- Retificacao 2 (Judicial)
```

### Fluxos Alternativos

**FA01 - Retificacao com Novo Registro**
- **Condicao:** Retificacao gera novo ato
- **Acao:** Sistema cria ato em livro corrente, vincula

### Excecoes

**EX01 - Ato Nao Encontrado**
- **Condicao:** Ato nao existe
- **Acao:** Sistema exibe erro

**EX02 - Sem Permissao**
- **Condicao:** Usuario sem permissao
- **Acao:** Sistema bloqueia

### Pos-condicoes
- Retificacao registrada
- Vinculada ao ato original
- Log de auditoria registrado

### Regras de Negocio Aplicaveis
- RN-063.2: Retificacoes em livro fechado

---

## UC05 - Arquivar Livro

### Descricao
Administrador move livro fechado para arquivo historico.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Livro com status FECHADO
- Periodo minimo desde fechamento (configuravel)

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Na visualizacao do livro fechado | - |
| 2 | Clica em "Arquivar Livro" | - |
| 3 | - | Verifica criterios de arquivamento |
| 4 | - | Exibe confirmacao |
| 5 | Admin confirma | - |
| 6 | - | Altera status para ARQUIVADO |
| 7 | - | Move para area de arquivo |
| 8 | - | Atualiza indices |
| 9 | - | Exibe confirmacao |

### Criterios de Arquivamento

| Criterio | Valor Padrao | Configuravel |
|----------|--------------|--------------|
| Tempo desde fechamento | 1 ano | Sim |
| Retificacoes pendentes | Nenhuma | Sim |
| Digitalizacao completa | Sim | Sim |

### Impacto do Arquivamento

| Aspecto | Comportamento |
|---------|---------------|
| Consulta | Permitida |
| Retificacao | Permitida |
| Reabertura | Bloqueada |
| Listagem | Area separada |
| Backup | Cold storage |

### Fluxos Alternativos

**FA01 - Arquivamento em Lote**
- **Condicao:** Admin seleciona multiplos livros
- **Acao:** Sistema arquiva todos de uma vez

### Excecoes

**EX01 - Criterio Nao Atendido**
- **Condicao:** Livro nao atende criterios
- **Acao:** Sistema informa pendencias

### Pos-condicoes
- Livro arquivado
- Movido para area historica

### Regras de Negocio Aplicaveis
- Nenhuma especifica

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-063.1, RN-063.2 | RF061 | CN01-CN15 |
| UC02 | RN-063.3, RN-063.4 | UC01 | CN16-CN25 |
| UC03 | RN-063.5 | UC01 | CN26-CN35 |
| UC04 | RN-063.2 | UC01 | CN36-CN45 |
| UC05 | - | UC01 | CN46-CN52 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
