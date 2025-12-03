# Casos de Uso - RF018

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF018 - Exclusao Logica de Pagina
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Excluir Pagina Logicamente | Usuario marca pagina como excluida |
| UC02 | Restaurar Pagina Excluida | Usuario recupera pagina da lixeira |
| UC03 | Consultar Paginas Excluidas | Usuario visualiza lixeira do livro |
| UC04 | Expurgar Paginas Definitivamente | Sistema remove paginas apos periodo |

---

## UC01 - Excluir Pagina Logicamente

### Descricao
Usuario marca uma pagina como logicamente excluida, sem remover fisicamente o arquivo.

### Atores
- Operador
- Administrador

### Pre-condicoes
- Livro aberto (nao encerrado)
- Usuario com permissao de exclusao
- Pagina existente e ativa

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario seleciona pagina | - |
| 2 | Usuario solicita exclusao | - |
| 3 | - | Verifica restricoes |
| 4 | - | Solicita justificativa |
| 5 | Usuario informa motivo | - |
| 6 | - | Solicita confirmacao |
| 7 | Usuario confirma | - |
| 8 | - | Marca pagina como excluida |
| 9 | - | Atualiza numeracao visivel |
| 10 | - | Registra no audit log |
| 11 | - | Move para lixeira logica |

### Interface de Exclusao

```
+-------------------------------------------------------------------------+
| Excluir Pagina                                                          |
+-------------------------------------------------------------------------+
|                                                                         |
| Livro: NOTAS-45                                                         |
| Pagina: Folha 123 (Frente e Verso)                                     |
|                                                                         |
| Informacoes da Pagina:                                                  |
| +---------------------------------------------------------------------+ |
| | Escritura: 12.567                                                   | |
| | Data: 15/06/2025                                                    | |
| | Partes: Joao Silva, Maria Santos                                    | |
| | [Thumbnail Frente]    [Thumbnail Verso]                             | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Tipo de Exclusao:                                                       |
| [*] Exclusao logica (pode ser restaurada em ate 90 dias)               |
| [ ] Exclusao definitiva (requer aprovacao do tabeliao)                 |
|                                                                         |
| Motivo da Exclusao (obrigatorio):                                      |
| [v Selecione o motivo]                                                  |
|    > Digitalizacao em duplicidade                                      |
|    > Pagina digitalizada incorretamente                                |
|    > Arquivo corrompido                                                |
|    > Erro de indexacao (folha errada)                                  |
|    > Documento nao pertence a este livro                               |
|    > Outro (especificar)                                               |
|                                                                         |
| Descricao adicional:                                                    |
| +---------------------------------------------------------------------+ |
| | Esta pagina foi digitalizada duas vezes por erro do operador.       | |
| | A versao correta esta na folha 122.                                 | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| !! Atencao:                                                            |
| * A pagina sera movida para a lixeira                                  |
| * Podera ser restaurada em ate 90 dias                                 |
| * A numeracao das folhas subsequentes NAO sera alterada                |
| * A folha 123 ficara marcada como "Excluida"                           |
|                                                                         |
|                                         [Cancelar]  [Confirmar Exclusao]|
+-------------------------------------------------------------------------+
```

### Modelo de Dados

```json
{
  "exclusao_id": "uuid",
  "pagina_id": "uuid",
  "livro_id": "uuid",
  "folha": 123,
  "lado": "AMBOS",
  "status_anterior": "ATIVO",
  "status_atual": "EXCLUIDO_LOGICO",
  "motivo": {
    "categoria": "DUPLICIDADE",
    "descricao": "Esta pagina foi digitalizada duas vezes por erro do operador. A versao correta esta na folha 122."
  },
  "excluido_por": "usuario_id",
  "excluido_em": "2025-11-30T10:00:00Z",
  "expira_em": "2026-02-28T10:00:00Z",
  "restauravel": true,
  "arquivo_preservado": true
}
```

### Estados da Pagina

```
+-------------------------------------------------------------------------+
| Ciclo de Vida da Pagina                                                 |
+-------------------------------------------------------------------------+
|                                                                         |
|   [ATIVO] ---(exclusao)--> [EXCLUIDO_LOGICO] ---(restauracao)--> [ATIVO]|
|                                  |                                      |
|                                  | (90 dias)                           |
|                                  v                                      |
|                           [EXPURGADO]                                   |
|                                  |                                      |
|                           (arquivo removido)                            |
|                                  v                                      |
|                           [REMOVIDO]                                    |
|                                                                         |
+-------------------------------------------------------------------------+
```

### Fluxos Alternativos

**FA01 - Pagina Assinada**
- **Condicao:** Pagina possui assinatura digital
- **Acao:** Sistema requer aprovacao do tabeliao

**FA02 - Ultima Pagina do Ato**
- **Condicao:** Exclusao removeria ato completo
- **Acao:** Sistema alerta e sugere exclusao do ato inteiro

### Excecoes

**EX01 - Livro Encerrado**
- **Condicao:** Livro possui termo de encerramento
- **Acao:** Sistema bloqueia exclusao

**EX02 - Pagina em Correicao**
- **Condicao:** Pagina com anotacao de corregedor
- **Acao:** Sistema bloqueia ate finalizacao da correicao

### Pos-condicoes
- Pagina marcada como excluida
- Arquivo preservado na lixeira
- Audit log atualizado
- Indice de busca atualizado

### Regras de Negocio Aplicaveis
- RN-018.1: Exclusao logica preserva arquivo por 90 dias
- RN-018.2: Justificativa obrigatoria para exclusao

---

## UC02 - Restaurar Pagina Excluida

### Descricao
Usuario recupera pagina previamente excluida da lixeira logica.

### Atores
- Administrador

### Pre-condicoes
- Pagina na lixeira (status EXCLUIDO_LOGICO)
- Dentro do periodo de retencao (90 dias)
- Usuario com permissao de restauracao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Administrador acessa lixeira | - |
| 2 | - | Lista paginas excluidas |
| 3 | Administrador seleciona pagina | - |
| 4 | - | Exibe detalhes da exclusao |
| 5 | Administrador solicita restauracao | - |
| 6 | - | Verifica posicao disponivel |
| 7 | - | Solicita confirmacao |
| 8 | Administrador confirma | - |
| 9 | - | Restaura pagina |
| 10 | - | Atualiza status |
| 11 | - | Registra no audit log |

### Interface de Restauracao

```
+-------------------------------------------------------------------------+
| Lixeira - Paginas Excluidas                                             |
+-------------------------------------------------------------------------+
|                                                                         |
| Livro: NOTAS-45 | Paginas na lixeira: 3                                |
|                                                                         |
| Filtros: [Todos os Motivos v] [Ultimo mes v]                           |
|                                                                         |
| Paginas Excluidas:                                                      |
| +---------------------------------------------------------------------+ |
| | Folha | Excluida em   | Motivo          | Expira em   | Acao       | |
| |-------|---------------|-----------------|-------------|------------| |
| | 123   | 30/11/2025    | Duplicidade     | 28/02/2026  | [Restaurar]| |
| | 145   | 25/11/2025    | Arquivo corrupt.| 23/02/2026  | [Restaurar]| |
| | 200   | 01/11/2025    | Erro indexacao  | 30/01/2026  | [Restaurar]| |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Detalhes da Pagina Selecionada (Folha 123):                            |
| +---------------------------------------------------------------------+ |
| | Escritura: 12.567                                                   | |
| | Excluida por: joao.silva                                            | |
| | Motivo: Digitalizacao em duplicidade                                | |
| | Descricao: Esta pagina foi digitalizada duas vezes...               | |
| |                                                                     | |
| | [Thumbnail Frente]    [Thumbnail Verso]                             | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Restaurar para:                                                         |
| [*] Posicao original (Folha 123) - Disponivel                          |
| [ ] Nova posicao: [___]                                                |
|                                                                         |
| Justificativa da Restauracao:                                          |
| +---------------------------------------------------------------------+ |
| | Exclusao realizada por engano - documento correto                   | |
| +---------------------------------------------------------------------+ |
|                                                                         |
|                                     [Cancelar]  [Confirmar Restauracao] |
+-------------------------------------------------------------------------+
```

### Cenarios de Restauracao

| Cenario | Posicao Original | Acao |
|---------|------------------|------|
| Disponivel | Folha 123 livre | Restaura na posicao original |
| Ocupada | Folha 123 em uso | Oferece nova posicao |
| Conflito | Outra pagina no lugar | Solicita decisao do usuario |

### Pos-condicoes
- Pagina restaurada e ativa
- Audit log atualizado
- Indice de busca atualizado

### Regras de Negocio Aplicaveis
- RN-018.3: Restauracao apenas por administrador
- RN-018.4: Restauracao dentro do periodo de 90 dias

---

## UC03 - Consultar Paginas Excluidas

### Descricao
Usuario visualiza historico de paginas excluidas logicamente.

### Atores
- Operador
- Administrador

### Pre-condicoes
- Acesso ao modulo de lixeira
- Permissao de visualizacao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario acessa lixeira | - |
| 2 | - | Lista paginas excluidas do tenant |
| 3 | Usuario aplica filtros | - |
| 4 | - | Atualiza listagem |
| 5 | Usuario visualiza detalhes | - |
| 6 | - | Exibe informacoes completas |

### Interface de Consulta

```
+-------------------------------------------------------------------------+
| Consulta de Paginas Excluidas                                           |
+-------------------------------------------------------------------------+
|                                                                         |
| Filtros:                                                                |
| Livro: [Todos v]  Competencia: [Todas v]  Periodo: [Ultimo trimestre v]|
| Motivo: [Todos v]  Status: [Na lixeira v]                              |
|                                                                         |
| Resultado: 45 paginas encontradas                                       |
|                                                                         |
| +---------------------------------------------------------------------+ |
| | Livro     | Folha | Excluida   | Expira     | Motivo     | Status   | |
| |-----------|-------|------------|------------|------------|----------| |
| | NOTAS-45  | 123   | 30/11/2025 | 28/02/2026 | Duplicid.  | Lixeira  | |
| | NOTAS-45  | 145   | 25/11/2025 | 23/02/2026 | Corrompido | Lixeira  | |
| | NOTAS-44  | 89    | 15/10/2025 | 13/01/2026 | Erro index | Lixeira  | |
| | CIVIL-12  | 200   | 01/09/2025 | Expirado   | Duplicid.  | Expurgado| |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Estatisticas:                                                           |
| +-------------------+-------------------+-------------------+           |
| | Na Lixeira        | Expurgadas        | Total Historico   |           |
| |      42           |       3           |      45           |           |
| +-------------------+-------------------+-------------------+           |
|                                                                         |
| Por Motivo:                                                             |
| +---------------------------------------------------------------------+ |
| | Duplicidade      ██████████████ 25 (56%)                            | |
| | Corrompido       ████████ 12 (27%)                                  | |
| | Erro Indexacao   ████ 5 (11%)                                       | |
| | Outros           ██ 3 (6%)                                          | |
| +---------------------------------------------------------------------+ |
|                                                                         |
|                                        [Exportar CSV]  [Exportar PDF]   |
+-------------------------------------------------------------------------+
```

### Pos-condicoes
- Consulta realizada
- Dados exibidos

### Regras de Negocio Aplicaveis
- RN-018.5: Historico mantido por 5 anos

---

## UC04 - Expurgar Paginas Definitivamente

### Descricao
Sistema remove definitivamente paginas apos periodo de retencao.

### Atores
- Sistema (job agendado)
- Administrador (manual com aprovacao)

### Pre-condicoes
- Paginas com status EXCLUIDO_LOGICO
- Periodo de retencao expirado (90 dias)

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Sistema inicia job de expurgo | - |
| 2 | - | Identifica paginas expiradas |
| 3 | - | Verifica ausencia de bloqueios |
| 4 | - | Gera relatorio pre-expurgo |
| 5 | - | Notifica administrador |
| 6 | Administrador aprova (se manual) | - |
| 7 | - | Remove arquivos fisicos |
| 8 | - | Atualiza status para EXPURGADO |
| 9 | - | Registra no audit log |
| 10 | - | Gera relatorio de expurgo |

### Interface de Expurgo Manual

```
+-------------------------------------------------------------------------+
| Expurgo de Paginas - Aprovacao                                          |
+-------------------------------------------------------------------------+
|                                                                         |
| !! ATENCAO: Operacao Irreversivel                                      |
|                                                                         |
| Paginas pendentes de expurgo: 15                                       |
|                                                                         |
| Criterios de Selecao:                                                   |
| * Status: EXCLUIDO_LOGICO                                              |
| * Periodo de retencao: > 90 dias                                       |
| * Sem bloqueios ou restricoes                                          |
|                                                                         |
| Resumo por Competencia:                                                 |
| +---------------------------------------------------------------------+ |
| | Competencia | Livros | Paginas | Tamanho   | Ultima Exclusao        | |
| |-------------|--------|---------|-----------|------------------------| |
| | NOTAS       | 3      | 10      | 45 MB     | 01/09/2025             | |
| | CIVIL       | 1      | 3       | 12 MB     | 15/08/2025             | |
| | RTD         | 1      | 2       | 8 MB      | 20/08/2025             | |
| |-------------|--------|---------|-----------|------------------------| |
| | TOTAL       | 5      | 15      | 65 MB     |                        | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Lista Detalhada:                                                        |
| +---------------------------------------------------------------------+ |
| | # | Livro     | Folha | Excluida em | Expira em  | [x] Expurgar    | |
| |---|-----------|-------|-------------|------------|------------------| |
| | 1 | NOTAS-42  | 78    | 01/06/2025  | 30/08/2025 | [x]              | |
| | 2 | NOTAS-42  | 79    | 01/06/2025  | 30/08/2025 | [x]              | |
| | 3 | NOTAS-43  | 150   | 15/06/2025  | 13/09/2025 | [x]              | |
| | ...|          |       |             |            |                  | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Confirmo que revisei a lista e autorizo o expurgo definitivo:          |
| [x] Li e compreendo que esta operacao e irreversivel                   |
| [x] Confirmo que os documentos nao sao mais necessarios                |
|                                                                         |
| Autorizacao:                                                            |
| Senha do Administrador: [**********]                                   |
|                                                                         |
|                                         [Cancelar]  [Executar Expurgo]  |
+-------------------------------------------------------------------------+
```

### Job Automatico de Expurgo

```json
{
  "job_config": {
    "nome": "ExpurgoPaginasExcluidas",
    "frequencia": "DIARIO",
    "horario": "03:00",
    "ativo": true
  },
  "criterios": {
    "status": "EXCLUIDO_LOGICO",
    "dias_retencao": 90,
    "sem_bloqueios": true
  },
  "acoes": {
    "notificar_admin": true,
    "aguardar_aprovacao": false,
    "gerar_relatorio": true
  },
  "ultima_execucao": {
    "data": "2025-11-30T03:00:00Z",
    "paginas_expurgadas": 5,
    "espaco_liberado_mb": 25.3,
    "status": "SUCESSO"
  }
}
```

### Relatorio de Expurgo

```
+-------------------------------------------------------------------------+
|                    RELATORIO DE EXPURGO DE PAGINAS                      |
|                                                                         |
| ========================================================================|
|                                                                         |
| Data de Execucao: 30/11/2025 03:00                                     |
| Tipo: Automatico (Job Agendado)                                        |
|                                                                         |
| RESUMO                                                                  |
| ------------------------------------------------------------------------+
| Paginas analisadas: 15                                                  |
| Paginas expurgadas: 15                                                  |
| Espaco liberado: 65 MB                                                  |
|                                                                         |
| DETALHAMENTO                                                            |
| ------------------------------------------------------------------------+
| # | Livro     | Folha | Excluida em | Motivo Original   | Hash SHA-256 |
| --|-----------|-------|-------------|-------------------|--------------|
| 1 | NOTAS-42  | 78    | 01/06/2025  | Duplicidade       | a7f3c2b1...  |
| 2 | NOTAS-42  | 79    | 01/06/2025  | Duplicidade       | b8g4d3c2...  |
| ...                                                                     |
|                                                                         |
| CERTIFICACAO                                                            |
| ------------------------------------------------------------------------+
| Este relatorio certifica que as paginas listadas foram removidas       |
| definitivamente do sistema em conformidade com a politica de retencao. |
|                                                                         |
| ========================================================================|
| Sistema GED Notarial v3.0 | Relatorio gerado automaticamente           |
+-------------------------------------------------------------------------+
```

### Pos-condicoes
- Arquivos removidos do storage
- Status atualizado para EXPURGADO
- Espaco em disco liberado
- Relatorio de expurgo gerado
- Audit log registrado

### Regras de Negocio Aplicaveis
- RN-018.6: Expurgo automatico apos 90 dias
- RN-018.7: Relatorio de expurgo obrigatorio
- RN-018.8: Hash preservado para auditoria futura

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-018.1, RN-018.2 | RF011, RF016 | CN01-CN18 |
| UC02 | RN-018.3, RN-018.4 | UC01 | CN19-CN28 |
| UC03 | RN-018.5 | UC01 | CN29-CN35 |
| UC04 | RN-018.6, RN-018.7, RN-018.8 | UC01 | CN36-CN48 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
