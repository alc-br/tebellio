# Casos de Uso - RF066

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF066 - Controle de Folhas Disponiveis
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Consultar Folhas Disponiveis | Usuario verifica disponibilidade no livro |
| UC02 | Reservar Folha para Uso | Sistema reserva folha para lavratura |
| UC03 | Liberar Folha Reservada | Sistema libera folha nao utilizada |
| UC04 | Monitorar Capacidade | Sistema alerta sobre limite de folhas |

---

## UC01 - Consultar Folhas Disponiveis

### Descricao
Usuario consulta quantidade de folhas disponiveis em um livro.

### Atores
- Operador
- Administrador

### Pre-condicoes
- Livro aberto (nao encerrado)
- Acesso ao livro

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario acessa livro | - |
| 2 | - | Calcula folhas disponiveis |
| 3 | - | Exibe resumo de capacidade |
| 4 | Usuario visualiza detalhes | - |
| 5 | - | Exibe mapa de ocupacao |

### Interface de Consulta

```
+-------------------------------------------------------------------------+
| Controle de Folhas - NOTAS-45                                           |
+-------------------------------------------------------------------------+
|                                                                         |
| Capacidade do Livro:                                                    |
| +-------------------+-------------------+-------------------+           |
| | Total de Folhas   | Utilizadas        | Disponiveis       |           |
| |       300         |       287         |        13         |           |
| +-------------------+-------------------+-------------------+           |
|                                                                         |
| Ocupacao: [================================================>   ] 95.7%  |
|                                                                         |
| Status: ATENCAO - Menos de 5% de folhas disponiveis                    |
|                                                                         |
| Detalhamento:                                                           |
| +---------------------------------------------------------------------+ |
| | Categoria              | Quantidade | Percentual                    | |
| |------------------------|------------|-------------------------------| |
| | Folhas com atos        | 280        | 93.3%                         | |
| | Folhas em branco usadas| 5          | 1.7%                          | |
| | Reservadas (em uso)    | 2          | 0.7%                          | |
| | Disponiveis            | 13         | 4.3%                          | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Mapa de Ocupacao (ultimas 50 folhas):                                  |
| +---------------------------------------------------------------------+ |
| | 251-260: [X][X][X][X][X][X][X][X][X][X] 100%                        | |
| | 261-270: [X][X][X][X][X][X][X][X][X][X] 100%                        | |
| | 271-280: [X][X][X][X][X][X][X][X][X][X] 100%                        | |
| | 281-290: [X][X][X][X][X][X][X][R][R][ ] 70% (2 reserv.)             | |
| | 291-300: [ ][ ][ ][ ][ ][ ][ ][ ][ ][ ] 0%                          | |
| +---------------------------------------------------------------------+ |
| Legenda: [X] Utilizada  [R] Reservada  [ ] Disponivel                  |
|                                                                         |
| Proxima folha disponivel: 288                                          |
|                                                                         |
| Acoes:                                                                  |
| [Ver Historico de Uso]  [Exportar Relatorio]  [Solicitar Novo Livro]   |
|                                                                         |
+-------------------------------------------------------------------------+
```

### Modelo de Dados

```json
{
  "livro_id": "uuid",
  "numero_livro": 45,
  "capacidade": {
    "total_folhas": 300,
    "utilizadas": 287,
    "disponiveis": 13,
    "percentual_ocupacao": 95.7
  },
  "detalhamento": {
    "com_atos": 280,
    "em_branco_usadas": 5,
    "reservadas": 2,
    "livres": 13
  },
  "reservas_ativas": [
    {
      "folha": 288,
      "reservado_por": "usuario_id",
      "reservado_em": "2025-11-30T10:00:00Z",
      "expira_em": "2025-11-30T10:30:00Z"
    },
    {
      "folha": 289,
      "reservado_por": "usuario_id2",
      "reservado_em": "2025-11-30T10:05:00Z",
      "expira_em": "2025-11-30T10:35:00Z"
    }
  ],
  "proxima_disponivel": 290,
  "alerta": "ATENCAO",
  "consultado_em": "2025-11-30T10:10:00Z"
}
```

### Pos-condicoes
- Informacoes de capacidade exibidas
- Status atualizado

### Regras de Negocio Aplicaveis
- RN-066.1: Calculo em tempo real de disponibilidade

---

## UC02 - Reservar Folha para Uso

### Descricao
Sistema reserva automaticamente folha quando usuario inicia lavratura de ato.

### Atores
- Operador
- Sistema (automatico)

### Pre-condicoes
- Livro com folhas disponiveis
- Usuario com permissao de lavratura

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Operador inicia novo ato | - |
| 2 | - | Verifica folhas disponiveis |
| 3 | - | Identifica proxima folha livre |
| 4 | - | Cria reserva temporaria |
| 5 | - | Bloqueia folha para outros usuarios |
| 6 | - | Retorna numero da folha |
| 7 | Operador preenche ato | - |
| 8 | - | Mantem reserva ativa |
| 9 | Operador finaliza ato | - |
| 10 | - | Confirma uso da folha |
| 11 | - | Libera reserva |

### Interface de Reserva

```
+-------------------------------------------------------------------------+
| Nova Lavratura de Ato                                                   |
+-------------------------------------------------------------------------+
|                                                                         |
| Livro: NOTAS-45                                                         |
|                                                                         |
| Reserva de Folha:                                                       |
| +---------------------------------------------------------------------+ |
| | Status: OK FOLHA RESERVADA                                          | |
| |                                                                     | |
| | Folha atribuida: 290                                                | |
| | Reservada para: joao.silva                                          | |
| | Hora da reserva: 10:15:30                                           | |
| | Expira em: 30 minutos (10:45:30)                                    | |
| |                                                                     | |
| | Tempo restante: [==================>          ] 20:00               | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Tipo de Ato: [Escritura de Compra e Venda v]                           |
|                                                                         |
| [Iniciar Lavratura]  [Cancelar e Liberar Folha]                        |
|                                                                         |
+-------------------------------------------------------------------------+
```

### Gestao de Reservas

```
+-------------------------------------------------------------------------+
| Reservas Ativas - NOTAS-45                                              |
+-------------------------------------------------------------------------+
|                                                                         |
| Reservas em andamento: 3                                               |
|                                                                         |
| +---------------------------------------------------------------------+ |
| | Folha | Usuario       | Inicio    | Expira    | Tempo Rest. | Acao  | |
| |-------|---------------|-----------|-----------|-------------|-------| |
| | 288   | joao.silva    | 10:00     | 10:30     | 05:23       | [X]   | |
| | 289   | maria.santos  | 10:05     | 10:35     | 10:18       | [X]   | |
| | 290   | pedro.costa   | 10:15     | 10:45     | 20:05       | [X]   | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Proxima folha disponivel para reserva: 291                             |
|                                                                         |
| Configuracao de Reserva:                                                |
| Tempo maximo de reserva: 30 minutos                                    |
| Renovacao automatica: Desabilitada                                      |
| Liberacao por inatividade: 15 minutos                                  |
|                                                                         |
+-------------------------------------------------------------------------+
```

### Controle de Concorrencia

```json
{
  "reserva_config": {
    "tempo_maximo_minutos": 30,
    "tempo_inatividade_minutos": 15,
    "renovacao_automatica": false,
    "max_reservas_por_usuario": 1,
    "lock_type": "PESSIMISTIC"
  },
  "mecanismo": {
    "storage": "Redis",
    "key_pattern": "reserva:{livro_id}:{folha}",
    "ttl_segundos": 1800,
    "lock_retries": 3,
    "lock_timeout_ms": 5000
  }
}
```

### Fluxos Alternativos

**FA01 - Folha Indisponivel**
- **Condicao:** Todas as folhas reservadas ou usadas
- **Acao:** Sistema notifica e sugere aguardar ou outro livro

**FA02 - Reserva Expirada**
- **Condicao:** Tempo de reserva excedido
- **Acao:** Sistema libera folha automaticamente

### Excecoes

**EX01 - Conflito de Reserva**
- **Condicao:** Dois usuarios tentam mesma folha
- **Acao:** Primeiro ganha, segundo recebe proxima

### Pos-condicoes
- Folha reservada para usuario
- Lock ativo no sistema
- Timer de expiracao iniciado

### Regras de Negocio Aplicaveis
- RN-066.2: Reserva automatica na lavratura
- RN-066.3: Timeout de 30 minutos para reserva

---

## UC03 - Liberar Folha Reservada

### Descricao
Sistema libera folha quando reserva expira ou e cancelada.

### Atores
- Sistema (automatico)
- Operador (cancelamento manual)

### Pre-condicoes
- Reserva ativa existente

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Detecta reserva expirada/cancelada |
| 2 | - | Remove lock da folha |
| 3 | - | Atualiza status para disponivel |
| 4 | - | Notifica usuario (se expirada) |
| 5 | - | Registra liberacao |

### Cenarios de Liberacao

| Cenario | Trigger | Acao |
|---------|---------|------|
| Cancelamento | Usuario cancela | Liberacao imediata |
| Expiracao | Timer expira | Liberacao automatica |
| Conclusao | Ato finalizado | Marca como usada |
| Inatividade | 15 min sem acao | Liberacao automatica |

### Interface de Liberacao

```
+-------------------------------------------------------------------------+
| Liberacao de Reserva                                                    |
+-------------------------------------------------------------------------+
|                                                                         |
| Reserva expirada!                                                       |
|                                                                         |
| +---------------------------------------------------------------------+ |
| | Folha: 288                                                          | |
| | Livro: NOTAS-45                                                     | |
| | Usuario: joao.silva                                                 | |
| | Reservada em: 10:00:00                                              | |
| | Expirou em: 10:30:00                                                | |
| | Motivo: Tempo maximo excedido                                       | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| A folha 288 foi liberada e esta disponivel para outros usuarios.       |
|                                                                         |
| O trabalho nao salvo foi perdido.                                      |
|                                                                         |
| Deseja reservar uma nova folha?                                        |
| [Reservar Nova Folha]  [Fechar]                                        |
|                                                                         |
+-------------------------------------------------------------------------+
```

### Log de Liberacao

```json
{
  "liberacao_id": "uuid",
  "reserva_id": "uuid",
  "livro_id": "uuid",
  "folha": 288,
  "motivo": "EXPIRACAO",
  "detalhes": {
    "reservado_em": "2025-11-30T10:00:00Z",
    "expirou_em": "2025-11-30T10:30:00Z",
    "duracao_minutos": 30
  },
  "usuario_notificado": true,
  "liberado_em": "2025-11-30T10:30:01Z"
}
```

### Pos-condicoes
- Folha disponivel novamente
- Lock removido
- Usuario notificado

### Regras de Negocio Aplicaveis
- RN-066.4: Liberacao automatica por timeout
- RN-066.5: Notificacao ao usuario na expiracao

---

## UC04 - Monitorar Capacidade

### Descricao
Sistema monitora e alerta sobre niveis de ocupacao dos livros.

### Atores
- Sistema (automatico)
- Administrador (configuracao)

### Pre-condicoes
- Livros cadastrados
- Alertas configurados

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Monitora ocupacao dos livros |
| 2 | - | Detecta niveis de alerta |
| 3 | - | Gera notificacao |
| 4 | - | Envia para destinatarios |
| 5 | Administrador visualiza alertas | - |
| 6 | Administrador toma acao | - |

### Niveis de Alerta

| Nivel | Ocupacao | Cor | Acao |
|-------|----------|-----|------|
| NORMAL | < 80% | Verde | Nenhuma |
| ATENCAO | 80-90% | Amarelo | Notificacao informativa |
| ALERTA | 90-95% | Laranja | Notificacao urgente |
| CRITICO | > 95% | Vermelho | Bloqueio de novas reservas |

### Dashboard de Capacidade

```
+-------------------------------------------------------------------------+
| Monitor de Capacidade de Livros                                         |
+-------------------------------------------------------------------------+
|                                                                         |
| Filtros: [NOTAS v]  [Todos Status v]  [Ativos v]                       |
|                                                                         |
| Visao Geral:                                                            |
| +-------------------+-------------------+-------------------+           |
| | Livros Ativos     | Em Alerta         | Criticos          |           |
| |       12          |        3          |        1          |           |
| +-------------------+-------------------+-------------------+           |
|                                                                         |
| Detalhamento:                                                           |
| +---------------------------------------------------------------------+ |
| | Livro      | Comp.  | Total | Usadas | Disp. | Ocupacao | Status   | |
| |------------|--------|-------|--------|-------|----------|----------| |
| | NOTAS-45   | NOTAS  | 300   | 287    | 13    | 95.7%    | !! CRIT  | |
| | NOTAS-46   | NOTAS  | 300   | 275    | 25    | 91.7%    | ! ALERTA | |
| | CIVIL-12   | CIVIL  | 500   | 420    | 80    | 84.0%    | ATENCAO  | |
| | RTD-05     | RTD    | 200   | 150    | 50    | 75.0%    | OK       | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Livros Criticos (>95%):                                                 |
| +---------------------------------------------------------------------+ |
| | NOTAS-45: 13 folhas restantes (~5 dias de uso)                      | |
| | Acao recomendada: Iniciar processo de abertura do NOTAS-46          | |
| | [Abrir Novo Livro]  [Ver Detalhes]  [Silenciar Alerta]             | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Configuracao de Alertas:                                                |
| Nivel ATENCAO: 80%     Nivel ALERTA: 90%     Nivel CRITICO: 95%        |
| [Configurar Alertas]                                                    |
|                                                                         |
+-------------------------------------------------------------------------+
```

### Notificacoes

```
+-------------------------------------------------------------------------+
| Notificacao de Capacidade                                               |
+-------------------------------------------------------------------------+
|                                                                         |
| [!!] ALERTA CRITICO                                                    |
|                                                                         |
| O livro NOTAS-45 atingiu 95.7% de ocupacao!                            |
|                                                                         |
| Detalhes:                                                               |
| +---------------------------------------------------------------------+ |
| | Livro: NOTAS-45 (ESCRITURAS)                                        | |
| | Folhas totais: 300                                                  | |
| | Folhas utilizadas: 287                                              | |
| | Folhas disponiveis: 13                                              | |
| |                                                                     | |
| | Taxa de uso (ultimo mes): ~50 folhas/mes                            | |
| | Estimativa de esgotamento: ~5 dias uteis                            | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Acoes Recomendadas:                                                     |
| 1. Verificar se livro NOTAS-46 esta pronto para uso                   |
| 2. Se nao, iniciar processo de abertura de novo livro                 |
| 3. Comunicar equipe sobre transicao iminente                          |
|                                                                         |
| [Abrir Novo Livro]  [Marcar como Visto]  [Adiar por 24h]              |
|                                                                         |
+-------------------------------------------------------------------------+
```

### Configuracao de Alertas

```
+-------------------------------------------------------------------------+
| Configuracao de Alertas de Capacidade                                   |
+-------------------------------------------------------------------------+
|                                                                         |
| Niveis de Alerta:                                                       |
| +---------------------------------------------------------------------+ |
| | Nivel     | Percentual | Notificar          | Frequencia           | |
| |-----------|------------|--------------------|--------------------- | |
| | ATENCAO   | [80__]%    | [x] Email          | Uma vez              | |
| | ALERTA    | [90__]%    | [x] Email [x] SMS  | Diaria               | |
| | CRITICO   | [95__]%    | [x] Email [x] SMS  | A cada 4 horas       | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Destinatarios:                                                          |
| +---------------------------------------------------------------------+ |
| | Email                           | SMS           | Nivel Minimo     | |
| |---------------------------------|---------------|------------------| |
| | admin@cartorio.com.br           | (11) 99999    | ATENCAO          | |
| | tabeliao@cartorio.com.br        | (11) 98888    | ALERTA           | |
| | ti@cartorio.com.br              | -             | CRITICO          | |
| +---------------------------------------------------------------------+ |
| [+ Adicionar Destinatario]                                              |
|                                                                         |
| Opcoes:                                                                 |
| [x] Incluir estimativa de esgotamento                                  |
| [x] Sugerir acoes automaticamente                                      |
| [ ] Bloquear novas reservas em nivel CRITICO                           |
|                                                                         |
|                                              [Cancelar]  [Salvar]       |
+-------------------------------------------------------------------------+
```

### Pos-condicoes
- Monitoramento ativo
- Alertas enviados
- Acoes registradas

### Regras de Negocio Aplicaveis
- RN-066.6: Alerta em 80%, 90% e 95% de ocupacao
- RN-066.7: Estimativa de esgotamento baseada em taxa de uso
- RN-066.8: Sugestao automatica de abertura de novo livro

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-066.1 | RF061 | CN01-CN12 |
| UC02 | RN-066.2, RN-066.3 | UC01 | CN13-CN25 |
| UC03 | RN-066.4, RN-066.5 | UC02 | CN26-CN35 |
| UC04 | RN-066.6, RN-066.7, RN-066.8 | UC01 | CN36-CN48 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
