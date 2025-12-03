# Casos de Uso - RF044

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF044 - Assinatura em Lote (Batch)
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Selecionar Documentos para Lote | Usuario seleciona multiplos documentos para assinar |
| UC02 | Configurar Assinatura em Lote | Usuario define parametros da assinatura batch |
| UC03 | Executar Assinatura em Lote | Sistema processa assinaturas sequencialmente |
| UC04 | Monitorar Progresso do Lote | Sistema exibe status de cada documento |
| UC05 | Tratar Falhas em Lote | Sistema gerencia erros sem interromper lote |

---

## UC01 - Selecionar Documentos para Lote

### Descricao
Usuario seleciona multiplos documentos para assinar em uma unica operacao.

### Atores
- Usuario Autenticado (Escrevente/Tabeliao)

### Pre-condicoes
- Usuario autenticado com permissao de assinatura
- Certificado digital valido configurado
- Documentos disponiveis para assinatura

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario acessa area de assinaturas | - |
| 2 | - | Exibe lista de documentos pendentes |
| 3 | Usuario marca documentos para lote | - |
| 4 | - | Valida compatibilidade dos documentos |
| 5 | - | Exibe resumo da selecao |
| 6 | Usuario confirma selecao | - |
| 7 | - | Prepara lote para assinatura |

### Interface de Selecao

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Assinatura em Lote                                    [Limpar] [Assinar]│
├─────────────────────────────────────────────────────────────────────────┤
│ Filtros: [Todos ▼] [Data ▼] [Tipo ▼] [Competencia ▼]                   │
│                                                                         │
│ [x] Selecionar Todos (147 documentos)                                  │
│                                                                         │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ [ ] │ Documento        │ Livro    │ Folha │ Data      │ Status     ││
│ │─────│──────────────────│──────────│───────│───────────│────────────││
│ │ [x] │ Escritura 12345  │ NOTAS-45 │ 123   │ 30/11/25  │ Pendente   ││
│ │ [x] │ Procuracao 678   │ NOTAS-45 │ 124   │ 30/11/25  │ Pendente   ││
│ │ [x] │ Nascimento 901   │ CIVIL-12 │ 456   │ 30/11/25  │ Pendente   ││
│ │ [x] │ Casamento 234    │ CIVIL-12 │ 457   │ 30/11/25  │ Pendente   ││
│ │ [ ] │ Obito 567        │ CIVIL-12 │ 458   │ 29/11/25  │ Assinado   ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ Selecionados: 4 documentos                    Tamanho total: 12.5 MB   │
└─────────────────────────────────────────────────────────────────────────┘
```

### Limites de Selecao

| Parametro | Limite | Motivo |
|-----------|--------|--------|
| Max documentos | 500 | Performance |
| Max tamanho total | 500 MB | Memoria |
| Timeout por doc | 30s | Timeout token |
| Max por sessao | 1000 | Limite diario |

### Fluxos Alternativos

**FA01 - Filtrar por Criterio**
- **Condicao:** Usuario quer selecionar por livro/data
- **Acao:** Sistema aplica filtro e marca automatico

**FA02 - Importar Lista**
- **Condicao:** Usuario tem lista de IDs
- **Acao:** Sistema importa e seleciona por ID

### Excecoes

**EX01 - Documento Ja Assinado**
- **Condicao:** Documento ja possui assinatura
- **Acao:** Sistema exclui do lote e notifica

**EX02 - Limite Excedido**
- **Condicao:** Selecao ultrapassa limite
- **Acao:** Sistema solicita reducao

### Pos-condicoes
- Lote de documentos preparado
- Documentos validados para assinatura

### Regras de Negocio Aplicaveis
- RN-044.1: Limite maximo de documentos por lote

---

## UC02 - Configurar Assinatura em Lote

### Descricao
Usuario define parametros aplicaveis a todas as assinaturas do lote.

### Atores
- Usuario Autenticado (Escrevente/Tabeliao)

### Pre-condicoes
- Lote de documentos selecionado
- Certificado digital disponivel

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Exibe configuracoes do lote |
| 2 | Usuario seleciona certificado | - |
| 3 | - | Valida certificado |
| 4 | Usuario define posicao da assinatura | - |
| 5 | Usuario configura carimbo de tempo | - |
| 6 | Usuario define tratamento de erros | - |
| 7 | Usuario confirma configuracoes | - |
| 8 | - | Prepara processamento |

### Interface de Configuracao

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Configuracoes do Lote                                                   │
├─────────────────────────────────────────────────────────────────────────┤
│ Certificado Digital:                                                    │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ [*] JOAO SILVA (e-CPF A3)                                          ││
│ │     Valido ate: 15/03/2026 | ICP-Brasil                            ││
│ │ [ ] CARTORIO XYZ (e-CNPJ A3)                                       ││
│ │     Valido ate: 20/08/2026 | ICP-Brasil                            ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ Tipo de Assinatura:                                                     │
│ [*] PAdES (PDF)  [ ] CAdES (P7S)  [ ] XAdES (XML)                      │
│                                                                         │
│ Posicao da Assinatura Visivel:                                          │
│ ┌───────────┐                                                           │
│ │ ┌───┐     │  Pagina: [Ultima ▼]                                      │
│ │ │ A │     │  Posicao: [Rodape Direito ▼]                             │
│ │ └───┘     │                                                           │
│ └───────────┘                                                           │
│                                                                         │
│ Carimbo de Tempo (TSA):                                                 │
│ [x] Incluir timestamp RFC 3161                                          │
│ TSA: [ICP-Brasil Timestamp ▼]                                           │
│                                                                         │
│ Em caso de erro:                                                        │
│ [*] Continuar com proximos  [ ] Parar lote  [ ] Perguntar              │
│                                                                         │
│ Motivo/Observacao (opcional):                                           │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ Assinatura de encerramento mensal                                   ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│                                      [Cancelar]  [Iniciar Assinatura]  │
└─────────────────────────────────────────────────────────────────────────┘
```

### Opcoes de Configuracao

| Opcao | Valores | Padrao |
|-------|---------|--------|
| Tipo assinatura | PAdES, CAdES, XAdES | PAdES |
| Posicao visual | Rodape, Cabecalho, Custom | Rodape Direito |
| Pagina | Primeira, Ultima, Todas | Ultima |
| Timestamp | Sim, Nao | Sim |
| Em erro | Continuar, Parar, Perguntar | Continuar |

### Fluxos Alternativos

**FA01 - Usar Configuracao Salva**
- **Condicao:** Usuario tem perfil salvo
- **Acao:** Sistema carrega configuracoes anteriores

### Excecoes

**EX01 - Certificado Expirado**
- **Condicao:** Certificado selecionado expirou
- **Acao:** Sistema bloqueia e solicita outro

### Pos-condicoes
- Configuracoes definidas
- Lote pronto para processamento

### Regras de Negocio Aplicaveis
- RN-044.2: Configuracao uniforme para lote

---

## UC03 - Executar Assinatura em Lote

### Descricao
Sistema processa assinaturas de todos os documentos do lote.

### Atores
- Sistema (automatico)
- Usuario (autenticacao)

### Pre-condicoes
- Lote configurado
- Certificado valido
- PIN/senha informados

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario insere PIN do certificado | - |
| 2 | - | Valida PIN |
| 3 | - | Inicia processamento do lote |
| 4 | - | Para cada documento: |
| 5 | - | → Calcula hash do documento |
| 6 | - | → Envia hash para assinatura |
| 7 | - | → Recebe assinatura do HSM/Token |
| 8 | - | → Incorpora assinatura no documento |
| 9 | - | → Solicita timestamp (se config) |
| 10 | - | → Atualiza status do documento |
| 11 | - | Finaliza lote |
| 12 | - | Gera relatorio de execucao |

### Arquitetura de Processamento

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Processamento em Lote                                                   │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  [Lote: 500 docs]                                                       │
│        │                                                                │
│        v                                                                │
│  ┌─────────────────┐                                                   │
│  │ Fila de         │                                                   │
│  │ Processamento   │                                                   │
│  └────────┬────────┘                                                   │
│           │                                                             │
│           v                                                             │
│  ┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐    │
│  │ Worker 1        │    │ Worker 2        │    │ Worker N        │    │
│  │ (Thread Pool)   │    │ (Thread Pool)   │    │ (Thread Pool)   │    │
│  └────────┬────────┘    └────────┬────────┘    └────────┬────────┘    │
│           │                      │                      │              │
│           └──────────────────────┼──────────────────────┘              │
│                                  │                                      │
│                                  v                                      │
│                    ┌─────────────────────────┐                         │
│                    │ HSM / Token / SmartCard │                         │
│                    │ (Assinatura Criptog.)   │                         │
│                    └─────────────────────────┘                         │
│                                  │                                      │
│                                  v                                      │
│                    ┌─────────────────────────┐                         │
│                    │ TSA (Carimbo de Tempo)  │                         │
│                    └─────────────────────────┘                         │
│                                  │                                      │
│                                  v                                      │
│                    ┌─────────────────────────┐                         │
│                    │ Armazenamento Final     │                         │
│                    └─────────────────────────┘                         │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Otimizacoes de Performance

| Tecnica | Descricao | Ganho |
|---------|-----------|-------|
| Hash Batch | Calcula hashes em paralelo | 3x |
| Session Reuse | Mantem sessao HSM aberta | 2x |
| Pipeline | Assina enquanto calcula proximo | 1.5x |
| TSA Batch | Agrupa requests de timestamp | 2x |

### Metricas de Processamento

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Velocidade Estimada                                                     │
├─────────────────────────────────────────────────────────────────────────┤
│ Certificado A1 (software): ~50 docs/minuto                             │
│ Certificado A3 (token):    ~20 docs/minuto                             │
│ Certificado A3 (HSM):      ~200 docs/minuto                            │
│                                                                         │
│ Lote de 500 docs:                                                       │
│ • A1: ~10 minutos                                                       │
│ • A3 Token: ~25 minutos                                                 │
│ • A3 HSM: ~2.5 minutos                                                  │
└─────────────────────────────────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - PIN Cacheado**
- **Condicao:** PIN ainda valido na sessao
- **Acao:** Sistema usa PIN em cache

**FA02 - Processamento Asssincrono**
- **Condicao:** Lote muito grande (>100 docs)
- **Acao:** Sistema processa em background

### Excecoes

**EX01 - PIN Incorreto**
- **Condicao:** PIN invalido
- **Acao:** Sistema solicita novamente (max 3x)

**EX02 - Token Desconectado**
- **Condicao:** Token removido durante processo
- **Acao:** Sistema pausa e aguarda reconexao

**EX03 - Timeout de Sessao**
- **Condicao:** Sessao HSM expirou
- **Acao:** Sistema reconecta automaticamente

### Pos-condicoes
- Documentos assinados
- Relatorio gerado
- Audit trail registrado

### Regras de Negocio Aplicaveis
- RN-044.3: Processamento sequencial com retry

---

## UC04 - Monitorar Progresso do Lote

### Descricao
Sistema exibe progresso em tempo real durante a execucao do lote.

### Atores
- Usuario (consulta)
- Sistema (atualizacao)

### Pre-condicoes
- Lote em execucao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Inicia processamento |
| 2 | - | Atualiza barra de progresso |
| 3 | - | Exibe documento atual |
| 4 | - | Mostra tempo estimado |
| 5 | - | Registra erros em tempo real |
| 6 | Usuario consulta status | - |
| 7 | - | Exibe detalhes do item |

### Interface de Monitoramento

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Assinatura em Lote - Em Andamento                            [Pausar]  │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ Progresso Geral:                                                        │
│ ████████████████████████░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ 45% (225/500) │
│                                                                         │
│ Documento Atual: Escritura 12345 (Livro NOTAS-45, Folha 123)           │
│ Status: Aguardando resposta do TSA...                                   │
│                                                                         │
│ Tempo Decorrido: 05:32          Tempo Restante: ~06:45                 │
│ Velocidade: 40 docs/min                                                 │
│                                                                         │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ Resumo                                                              ││
│ │────────────────────────────────────────────────────────────────────││
│ │ ✓ Sucesso:     220                                                 ││
│ │ ⚠ Avisos:      3                                                   ││
│ │ ✗ Erros:       2                                                   ││
│ │ ○ Pendentes:   275                                                 ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ Ultimas Operacoes:                                                      │
│ 10:45:32 ✓ Escritura 12344 - Assinado com sucesso                      │
│ 10:45:30 ✓ Procuracao 678 - Assinado com sucesso                       │
│ 10:45:28 ✗ Certidao 901 - Erro: Arquivo corrompido                     │
│ 10:45:25 ✓ Nascimento 234 - Assinado com sucesso                       │
│ 10:45:23 ⚠ Casamento 567 - Assinado (TSA timeout, sem timestamp)       │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estados do Documento

| Estado | Icone | Descricao |
|--------|-------|-----------|
| Pendente | ○ | Aguardando processamento |
| Processando | ◐ | Em assinatura |
| Sucesso | ✓ | Assinado com sucesso |
| Aviso | ⚠ | Assinado com ressalvas |
| Erro | ✗ | Falha na assinatura |
| Ignorado | ⊘ | Pulado pelo usuario |

### Acoes Durante Execucao

| Acao | Descricao |
|------|-----------|
| Pausar | Interrompe apos doc atual |
| Retomar | Continua de onde parou |
| Pular | Ignora documento com erro |
| Cancelar | Aborta lote inteiro |

### Fluxos Alternativos

**FA01 - Notificacao de Conclusao**
- **Condicao:** Lote em background
- **Acao:** Sistema notifica usuario ao finalizar

### Excecoes

**EX01 - Conexao Perdida**
- **Condicao:** Usuario perde conexao
- **Acao:** Sistema continua e salva status

### Pos-condicoes
- Progresso atualizado
- Log de execucao disponivel

### Regras de Negocio Aplicaveis
- RN-044.4: Monitoramento em tempo real

---

## UC05 - Tratar Falhas em Lote

### Descricao
Sistema gerencia erros durante a execucao sem interromper o lote completo.

### Atores
- Sistema (automatico)
- Usuario (decisao)

### Pre-condicoes
- Lote em execucao
- Documento com falha detectado

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Detecta falha em documento |
| 2 | - | Classifica tipo de erro |
| 3 | - | Verifica politica de retry |
| 4 | - | Tenta recuperar (se aplicavel) |
| 5 | - | Registra erro no log |
| 6 | - | Continua com proximo documento |
| 7 | - | Inclui falha no relatorio final |

### Classificacao de Erros

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Tipos de Erro e Tratamento                                              │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ RECUPERAVEIS (Retry Automatico)                                         │
│ ├── Timeout de rede           → Retry 3x com backoff                   │
│ ├── TSA temporariamente indisponivel → Retry ou skip timestamp         │
│ └── HSM ocupado               → Aguarda e retenta                      │
│                                                                         │
│ NAO RECUPERAVEIS (Skip Documento)                                       │
│ ├── Arquivo corrompido        → Log + pula                             │
│ ├── Documento ja assinado     → Log + pula                             │
│ ├── Permissao negada          → Log + pula                             │
│ └── Formato nao suportado     → Log + pula                             │
│                                                                         │
│ CRITICOS (Pausa Lote)                                                   │
│ ├── Certificado revogado      → Para e alerta                          │
│ ├── HSM desconectado          → Pausa ate reconexao                    │
│ └── PIN bloqueado             → Para imediatamente                     │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estrategias de Retry

| Erro | Tentativas | Intervalo | Backoff |
|------|------------|-----------|---------|
| Timeout rede | 3 | 2s, 4s, 8s | Exponencial |
| TSA indisponivel | 2 | 5s | Linear |
| HSM ocupado | 5 | 1s | Constante |

### Relatorio de Erros

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Relatorio de Erros - Lote #12345                                        │
├─────────────────────────────────────────────────────────────────────────┤
│ Data: 30/11/2025 10:45                                                  │
│ Total Processados: 500 | Sucesso: 495 | Erros: 5                       │
│                                                                         │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ #  │ Documento     │ Erro                      │ Acao Tomada       ││
│ │────│───────────────│───────────────────────────│───────────────────││
│ │ 1  │ Escritura 123 │ Arquivo corrompido (CRC)  │ Pulado            ││
│ │ 2  │ Certidao 456  │ Ja possui assinatura      │ Pulado            ││
│ │ 3  │ Procuracao 78 │ Timeout TSA (3x)          │ Assinado s/ stamp ││
│ │ 4  │ Registro 901  │ PDF protegido por senha   │ Pulado            ││
│ │ 5  │ Contrato 234  │ Tamanho excede limite     │ Pulado            ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ [Reprocessar Falhos]  [Exportar Relatorio]  [Fechar]                   │
└─────────────────────────────────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Reprocessar Falhos**
- **Condicao:** Usuario quer tentar novamente
- **Acao:** Sistema cria novo lote apenas com falhos

**FA02 - Assinatura Parcial**
- **Condicao:** TSA falhou mas assinatura OK
- **Acao:** Sistema assina sem timestamp e marca

### Excecoes

**EX01 - Taxa de Erro Alta**
- **Condicao:** > 10% de erros
- **Acao:** Sistema sugere pausar para investigacao

### Pos-condicoes
- Erros registrados
- Documentos validos assinados
- Relatorio de falhas disponivel

### Regras de Negocio Aplicaveis
- RN-044.5: Continuidade do lote em caso de erro individual

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-044.1 | RF043 | CN01-CN10 |
| UC02 | RN-044.2 | UC01 | CN11-CN20 |
| UC03 | RN-044.3 | UC02 | CN21-CN35 |
| UC04 | RN-044.4 | UC03 | CN36-CN45 |
| UC05 | RN-044.5 | UC03 | CN46-CN55 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
