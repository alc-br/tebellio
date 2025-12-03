# Casos de Uso - RF080

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF080 - Portal do Juiz Corregedor
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Acessar Portal de Correicao | Corregedor acessa o portal via link |
| UC02 | Visualizar Dashboard de Correicao | Corregedor ve resumo da serventia |
| UC03 | Navegar por Livros | Corregedor seleciona livros para inspecao |
| UC04 | Registrar Presenca | Sistema registra acesso do corregedor |

---

## UC01 - Acessar Portal de Correicao

### Descricao
Juiz Corregedor acessa o portal de correicao atraves de link seguro temporario.

### Atores
- Juiz Corregedor

### Pre-condicoes
- Link de correicao valido e nao expirado
- Serventia cadastrada no sistema

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Corregedor clica no link recebido | - |
| 2 | - | Valida token do link |
| 3 | - | Verifica periodo de validade |
| 4 | - | Carrega dados da serventia |
| 5 | - | Registra acesso no log |
| 6 | - | Exibe dashboard de correicao |

### Arquitetura de Acesso

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Fluxo de Acesso ao Portal de Correicao                                  │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  [Juiz Corregedor]                                                      │
│        │                                                                │
│        │ Clica no link:                                                │
│        │ https://ged.cartorio.com.br/correicao/abc123xyz789            │
│        │                                                                │
│        ▼                                                                │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Validacao do Link                                                │   │
│  │ ─────────────────────────────────────────────────────────────── │   │
│  │ 1. Token valido? (JWT/Hash)                                     │   │
│  │ 2. Nao expirado? (< 72 horas)                                   │   │
│  │ 3. Nao revogado?                                                │   │
│  │ 4. IP permitido? (opcional)                                     │   │
│  └────────────────────────────┬────────────────────────────────────┘   │
│                               │                                         │
│               ┌───────────────┴───────────────┐                        │
│               │                               │                         │
│               ▼                               ▼                         │
│  ┌─────────────────────┐         ┌─────────────────────┐              │
│  │ Acesso Permitido    │         │ Acesso Negado       │              │
│  │ • Carrega portal    │         │ • Exibe mensagem    │              │
│  │ • Registra presenca │         │ • Log de tentativa  │              │
│  │ • Inicia sessao     │         │ • Alerta admin      │              │
│  └─────────────────────┘         └─────────────────────┘              │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Tela de Boas-Vindas

```
┌─────────────────────────────────────────────────────────────────────────┐
│                     PORTAL DE CORREICAO ONLINE                          │
│                     Sistema GED Notarial v3.0                           │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│                    Bem-vindo, Exmo. Sr. Juiz Corregedor                │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Dados da Correicao                                               │   │
│  │ ─────────────────────────────────────────────────────────────── │   │
│  │ Serventia: 1º Tabelionato de Notas de Sao Paulo                 │   │
│  │ CNS: 12345-6                                                     │   │
│  │ Tabeliao: Dr. Joao da Silva Santos                              │   │
│  │                                                                  │   │
│  │ Periodo de Acesso:                                               │   │
│  │ Inicio: 30/11/2025 08:00                                        │   │
│  │ Termino: 02/12/2025 08:00 (72 horas)                            │   │
│  │                                                                  │   │
│  │ Livros Disponiveis para Inspecao: 45                            │   │
│  │ Documentos Totais: 125.678                                      │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│                         [Iniciar Correicao]                            │
│                                                                         │
│  Este acesso esta sendo registrado conforme Provimento CNJ 74/2018     │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Link Quase Expirando**
- **Condicao:** Menos de 6 horas restantes
- **Acao:** Sistema alerta sobre expiracao proxima

### Excecoes

**EX01 - Link Expirado**
- **Condicao:** Passou do periodo de validade
- **Acao:** Exibe mensagem e orienta contato com cartorio

**EX02 - Link Revogado**
- **Condicao:** Link foi cancelado pelo cartorio
- **Acao:** Exibe mensagem de acesso negado

### Pos-condicoes
- Acesso registrado
- Sessao de correicao iniciada

### Regras de Negocio Aplicaveis
- RN-080.1: Acesso via link temporario seguro

---

## UC02 - Visualizar Dashboard de Correicao

### Descricao
Corregedor visualiza resumo geral da serventia para direcionamento da inspeçao.

### Atores
- Juiz Corregedor

### Pre-condicoes
- Acesso ao portal validado
- Dados da serventia carregados

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Corregedor acessa dashboard | - |
| 2 | - | Carrega estatisticas da serventia |
| 3 | - | Exibe resumo de livros |
| 4 | - | Mostra indicadores de conformidade |
| 5 | Corregedor navega pelo dashboard | - |

### Interface do Dashboard

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Dashboard de Correicao - 1º Tabelionato de Notas              [Sair]   │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ ┌─────────────────────┐ ┌─────────────────────┐ ┌─────────────────────┐│
│ │ Livros Ativos       │ │ Documentos 2025     │ │ Assinaturas         ││
│ │        12           │ │      15.678         │ │    100%             ││
│ │ 5 NOTAS | 4 CIVIL   │ │ +12% vs 2024        │ │ Todos assinados     ││
│ │ 2 RTD | 1 PROT      │ │                     │ │                     ││
│ └─────────────────────┘ └─────────────────────┘ └─────────────────────┘│
│                                                                         │
│ Livros por Competencia:                                                 │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ Competencia   │ Livros │ Docs 2025 │ Folhas Usadas │ Status         ││
│ │───────────────│────────│───────────│───────────────│────────────────││
│ │ NOTAS         │ 5      │ 8.456     │ 85%           │ ✓ Regular      ││
│ │ CIVIL         │ 4      │ 4.123     │ 72%           │ ✓ Regular      ││
│ │ RTD           │ 2      │ 2.567     │ 60%           │ ✓ Regular      ││
│ │ PROTESTO      │ 1      │ 532       │ 45%           │ ✓ Regular      ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ Verificacoes de Conformidade:                                           │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ ✓ Todos os livros possuem termo de abertura                        ││
│ │ ✓ Nenhum livro com folhas em branco no meio                        ││
│ │ ✓ Sequencia de numeracao correta                                   ││
│ │ ✓ Todas as assinaturas digitais ICP-Brasil validas                 ││
│ │ ✓ Hash de integridade verificado em 100% dos documentos            ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ Acoes Rapidas:                                                          │
│ [Ver Todos os Livros]  [Buscar Documento]  [Minhas Anotacoes]          │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Indicadores de Conformidade

| Indicador | Verificacao | Status |
|-----------|-------------|--------|
| Termos de Abertura | Todos os livros tem | ✓/✗ |
| Sequencia de Folhas | Sem gaps ou duplicatas | ✓/✗ |
| Assinaturas | Todos docs assinados | ✓/✗ |
| Integridade | Hashes verificados | ✓/✗ |
| Prazos | Atos dentro do prazo | ✓/✗ |

### Fluxos Alternativos

**FA01 - Irregularidade Detectada**
- **Condicao:** Sistema detectou pendencia
- **Acao:** Destaca em vermelho com link para detalhes

### Pos-condicoes
- Dashboard visualizado
- Navegacao registrada

### Regras de Negocio Aplicaveis
- RN-080.2: Dashboard com indicadores de conformidade

---

## UC03 - Navegar por Livros

### Descricao
Corregedor seleciona e navega pelos livros da serventia.

### Atores
- Juiz Corregedor

### Pre-condicoes
- Dashboard carregado
- Livros disponiveis para inspecao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Corregedor acessa lista de livros | - |
| 2 | - | Exibe livros por competencia |
| 3 | Corregedor filtra por criterio | - |
| 4 | - | Aplica filtro |
| 5 | Corregedor seleciona livro | - |
| 6 | - | Abre visualizador flipbook |

### Interface de Listagem de Livros

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Livros da Serventia                                                     │
├─────────────────────────────────────────────────────────────────────────┤
│ Filtros: [Todas Competencias ▼] [Todos os Anos ▼] [Todos Status ▼]     │
│          Buscar: [_____________________] [Buscar]                       │
│                                                                         │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │                         TABELIONATO DE NOTAS                        ││
│ │─────────────────────────────────────────────────────────────────────││
│ │ Livro      │ Tipo       │ Ano  │ Folhas    │ Status    │ Acao      ││
│ │────────────│────────────│──────│───────────│───────────│───────────││
│ │ NOTAS-45   │ ESCRITURAS │ 2025 │ 256/300   │ ABERTO    │ [Abrir]   ││
│ │ NOTAS-44   │ ESCRITURAS │ 2024 │ 300/300   │ ENCERRADO │ [Abrir]   ││
│ │ NOTAS-43   │ ESCRITURAS │ 2023 │ 300/300   │ ENCERRADO │ [Abrir]   ││
│ │ NOTAS-42   │ PROCURACOES│ 2025 │ 180/300   │ ABERTO    │ [Abrir]   ││
│ │ NOTAS-41   │ PROCURACOES│ 2024 │ 300/300   │ ENCERRADO │ [Abrir]   ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │                         REGISTRO CIVIL                              ││
│ │─────────────────────────────────────────────────────────────────────││
│ │ Livro      │ Tipo       │ Ano  │ Folhas    │ Status    │ Acao      ││
│ │────────────│────────────│──────│───────────│───────────│───────────││
│ │ CIVIL-12   │ NASCIMENTO │ 2025 │ 145/200   │ ABERTO    │ [Abrir]   ││
│ │ CIVIL-11   │ NASCIMENTO │ 2024 │ 200/200   │ ENCERRADO │ [Abrir]   ││
│ │ CIVIL-08   │ CASAMENTO  │ 2025 │ 89/200    │ ABERTO    │ [Abrir]   ││
│ │ CIVIL-05   │ OBITO      │ 2025 │ 67/200    │ ABERTO    │ [Abrir]   ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ Total: 12 livros | Mostrando: 1-10 | Pagina: [1] 2                     │
└─────────────────────────────────────────────────────────────────────────┘
```

### Informacoes do Livro

| Info | Descricao |
|------|-----------|
| Identificador | Codigo unico (COMP-NUM) |
| Tipo | Categoria do livro |
| Ano | Ano de abertura |
| Folhas | Usadas/Total |
| Status | ABERTO/ENCERRADO |

### Fluxos Alternativos

**FA01 - Busca por Ato**
- **Condicao:** Corregedor busca ato especifico
- **Acao:** Sistema localiza e abre no flipbook

### Pos-condicoes
- Livro selecionado
- Flipbook carregado

### Regras de Negocio Aplicaveis
- RN-080.3: Navegacao completa pelos livros

---

## UC04 - Registrar Presenca

### Descricao
Sistema registra automaticamente o acesso e navegacao do corregedor.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Corregedor acessando portal

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Registra horario de acesso |
| 2 | - | Registra IP e user-agent |
| 3 | - | Registra paginas visitadas |
| 4 | - | Registra livros consultados |
| 5 | - | Registra tempo de sessao |
| 6 | - | Gera relatorio de acesso |

### Log de Presenca

```json
{
  "correicao_id": "uuid",
  "link_id": "uuid",
  "sessao": {
    "inicio": "2025-11-30T08:00:00Z",
    "fim": "2025-11-30T12:30:00Z",
    "duracao_minutos": 270
  },
  "acesso": {
    "ip": "201.x.x.x",
    "user_agent": "Mozilla/5.0...",
    "localizacao": "Sao Paulo, SP"
  },
  "navegacao": [
    {
      "timestamp": "2025-11-30T08:00:00Z",
      "acao": "ACESSO_PORTAL",
      "detalhes": null
    },
    {
      "timestamp": "2025-11-30T08:05:00Z",
      "acao": "VISUALIZOU_LIVRO",
      "detalhes": {"livro_id": "uuid", "identificador": "NOTAS-45"}
    },
    {
      "timestamp": "2025-11-30T08:10:00Z",
      "acao": "NAVEGOU_FOLHA",
      "detalhes": {"livro_id": "uuid", "folha": 123}
    },
    {
      "timestamp": "2025-11-30T08:15:00Z",
      "acao": "ADICIONOU_ANOTACAO",
      "detalhes": {"anotacao_id": "uuid", "folha": 123}
    }
  ],
  "resumo": {
    "livros_inspecionados": 8,
    "folhas_visualizadas": 456,
    "anotacoes_criadas": 12,
    "tempo_medio_por_livro": "33 min"
  }
}
```

### Pos-condicoes
- Todas as acoes registradas
- Log disponivel para relatorio

### Regras de Negocio Aplicaveis
- RN-080.4: Registro completo de auditoria

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-080.1 | RF081 | CN01-CN12 |
| UC02 | RN-080.2 | UC01 | CN13-CN22 |
| UC03 | RN-080.3 | UC02 | CN23-CN32 |
| UC04 | RN-080.4 | UC01 | CN33-CN40 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
