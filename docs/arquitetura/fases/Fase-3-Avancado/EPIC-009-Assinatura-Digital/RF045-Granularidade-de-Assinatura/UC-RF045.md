# Casos de Uso - RF045

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF045 - Granularidade de Assinatura
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Assinar Pagina Individual | Usuario assina uma pagina especifica |
| UC02 | Assinar Documento Completo | Usuario assina documento inteiro |
| UC03 | Assinar Livro Completo | Usuario assina todas as paginas do livro |
| UC04 | Configurar Nivel de Assinatura | Admin define niveis permitidos |

---

## UC01 - Assinar Pagina Individual

### Descricao
Usuario aplica assinatura digital em uma pagina especifica de um documento ou livro.

### Atores
- Usuario Autenticado (Escrevente/Tabeliao)

### Pre-condicoes
- Usuario com permissao de assinatura
- Certificado digital valido
- Pagina selecionada para assinatura

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario navega ate pagina | - |
| 2 | Usuario solicita assinatura | - |
| 3 | - | Verifica se pagina pode ser assinada |
| 4 | - | Exibe preview da pagina |
| 5 | Usuario confirma assinatura | - |
| 6 | - | Solicita certificado/PIN |
| 7 | - | Aplica assinatura na pagina |
| 8 | - | Atualiza hash da pagina |
| 9 | - | Registra no audit trail |

### Niveis de Granularidade

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Hierarquia de Assinatura                                                │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ LIVRO (Nivel 1)                                                  │   │
│  │ Hash: SHA-256 de todos os documentos                            │   │
│  │ Assinatura: Encerramento/Abertura                               │   │
│  │                                                                  │   │
│  │  ┌──────────────────────────────────────────────────────────┐   │   │
│  │  │ DOCUMENTO (Nivel 2)                                       │   │   │
│  │  │ Hash: SHA-256 de todas as paginas                        │   │   │
│  │  │ Assinatura: Ato notarial completo                        │   │   │
│  │  │                                                           │   │   │
│  │  │  ┌─────────────────┐ ┌─────────────────┐ ┌────────────┐  │   │   │
│  │  │  │ PAGINA 1        │ │ PAGINA 2        │ │ PAGINA N   │  │   │   │
│  │  │  │ (Nivel 3)       │ │ (Nivel 3)       │ │ (Nivel 3)  │  │   │   │
│  │  │  │ Hash individual │ │ Hash individual │ │ Hash indiv │  │   │   │
│  │  │  │ Assinatura:     │ │ Assinatura:     │ │ Assinatura │  │   │   │
│  │  │  │ Folha especif.  │ │ Folha especif.  │ │ Folha esp. │  │   │   │
│  │  │  └─────────────────┘ └─────────────────┘ └────────────┘  │   │   │
│  │  │                                                           │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │                                                                  │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Interface de Assinatura de Pagina

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Assinatura de Pagina                                                    │
├─────────────────────────────────────────────────────────────────────────┤
│ Livro: NOTAS-45 | Documento: Escritura 12345 | Pagina: 3 de 5          │
│                                                                         │
│ ┌─────────────────────────────────────┐  ┌────────────────────────────┐│
│ │                                     │  │ Detalhes da Pagina         ││
│ │                                     │  │────────────────────────────││
│ │         [Preview da Pagina]         │  │ Folha: 123                 ││
│ │                                     │  │ Lado: Frente               ││
│ │                                     │  │ Hash: a1b2c3...            ││
│ │                                     │  │ Status: Nao assinada       ││
│ │                                     │  │                            ││
│ │                                     │  │ Assinatura:                ││
│ │                                     │  │ [*] Pagina individual      ││
│ │                                     │  │ [ ] Documento completo     ││
│ │                                     │  │                            ││
│ │                                     │  │ Certificado:               ││
│ │                                     │  │ [JOAO SILVA e-CPF ▼]       ││
│ └─────────────────────────────────────┘  │                            ││
│                                          │ [Assinar Esta Pagina]      ││
│                                          └────────────────────────────┘│
└─────────────────────────────────────────────────────────────────────────┘
```

### Metadados da Assinatura de Pagina

```json
{
  "assinatura_id": "uuid",
  "tipo": "PAGINA",
  "escopo": {
    "livro_id": "uuid",
    "documento_id": "uuid",
    "pagina_numero": 3,
    "folha_numero": 123,
    "lado": "FRENTE"
  },
  "hash_pagina": "sha256:...",
  "certificado": {
    "titular": "JOAO SILVA",
    "cpf": "***.***.***-**",
    "tipo": "e-CPF A3"
  },
  "timestamp": "2025-11-30T10:45:00Z",
  "posicao_visual": {
    "x": 450,
    "y": 750,
    "pagina": 3
  }
}
```

### Fluxos Alternativos

**FA01 - Assinatura Invisivel**
- **Condicao:** Assinatura sem marca visual
- **Acao:** Sistema aplica apenas assinatura criptografica

### Excecoes

**EX01 - Pagina Ja Assinada**
- **Condicao:** Pagina possui assinatura
- **Acao:** Sistema oferece co-assinatura

**EX02 - Pagina Bloqueada**
- **Condicao:** Pagina em WORM ou encerrada
- **Acao:** Sistema bloqueia assinatura

### Pos-condicoes
- Pagina assinada digitalmente
- Hash atualizado
- Audit trail registrado

### Regras de Negocio Aplicaveis
- RN-045.1: Assinatura em nivel de pagina

---

## UC02 - Assinar Documento Completo

### Descricao
Usuario aplica assinatura digital que abrange todas as paginas de um documento.

### Atores
- Usuario Autenticado (Escrevente/Tabeliao)

### Pre-condicoes
- Documento completo disponivel
- Todas as paginas do documento prontas
- Certificado digital valido

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario seleciona documento | - |
| 2 | - | Exibe resumo do documento |
| 3 | - | Lista todas as paginas |
| 4 | Usuario solicita assinatura | - |
| 5 | - | Calcula hash consolidado |
| 6 | - | Solicita PIN do certificado |
| 7 | - | Aplica assinatura no documento |
| 8 | - | Marca todas as paginas como assinadas |
| 9 | - | Registra no audit trail |

### Calculo de Hash Consolidado

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Hash de Documento (Merkle Tree Simplificado)                            │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│                    ┌─────────────────────────┐                         │
│                    │ Hash do Documento       │                         │
│                    │ SHA-256(H1 + H2 + ... + HN)                       │
│                    └───────────┬─────────────┘                         │
│                                │                                        │
│            ┌───────────────────┼───────────────────┐                   │
│            │                   │                   │                   │
│       ┌────┴────┐        ┌────┴────┐        ┌────┴────┐              │
│       │ H1      │        │ H2      │        │ HN      │              │
│       │ Pag 1   │        │ Pag 2   │        │ Pag N   │              │
│       └─────────┘        └─────────┘        └─────────┘              │
│                                                                         │
│  Resultado: Hash unico que representa todas as paginas                 │
│  Qualquer alteracao em qualquer pagina invalida a assinatura           │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Interface de Assinatura de Documento

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Assinatura de Documento                                                 │
├─────────────────────────────────────────────────────────────────────────┤
│ Documento: Escritura de Compra e Venda #12345                          │
│ Livro: NOTAS-45 | Folhas: 123-127 | Paginas: 5                         │
│                                                                         │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ Paginas do Documento                                                ││
│ │─────────────────────────────────────────────────────────────────────││
│ │ ┌───────┐ ┌───────┐ ┌───────┐ ┌───────┐ ┌───────┐                 ││
│ │ │  P1   │ │  P2   │ │  P3   │ │  P4   │ │  P5   │                 ││
│ │ │ F.123 │ │ F.123 │ │ F.124 │ │ F.124 │ │ F.125 │                 ││
│ │ │  ○    │ │  ○    │ │  ○    │ │  ○    │ │  ○    │                 ││
│ │ └───────┘ └───────┘ └───────┘ └───────┘ └───────┘                 ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ Hash Consolidado: 7f8a9b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b...       │
│                                                                         │
│ Tipo de Assinatura:                                                     │
│ [*] PAdES (recomendado para PDF)                                       │
│ [ ] CAdES                                                               │
│                                                                         │
│ Certificado: [JOAO SILVA - e-CPF A3 ▼]                                 │
│                                                                         │
│ [ ] Incluir carimbo de tempo (TSA)                                     │
│                                                                         │
│                              [Cancelar]  [Assinar Documento Completo]  │
└─────────────────────────────────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Paginas Individuais Ja Assinadas**
- **Condicao:** Algumas paginas tem assinatura individual
- **Acao:** Sistema adiciona assinatura de documento (nao substitui)

### Excecoes

**EX01 - Pagina Ausente**
- **Condicao:** Documento com pagina faltando
- **Acao:** Sistema bloqueia e alerta

**EX02 - Documento Muito Grande**
- **Condicao:** Documento excede limite (>100 pags)
- **Acao:** Sistema sugere assinatura em lote

### Pos-condicoes
- Documento assinado integralmente
- Todas as paginas marcadas
- Hash consolidado armazenado

### Regras de Negocio Aplicaveis
- RN-045.2: Assinatura em nivel de documento

---

## UC03 - Assinar Livro Completo

### Descricao
Usuario aplica assinatura digital que abrange todo o livro (termo de abertura/encerramento).

### Atores
- Tabeliao/Oficial

### Pre-condicoes
- Livro completo ou em encerramento
- Todas as folhas preenchidas/inutilizadas
- Permissao de encerramento de livro

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Tabeliao acessa gestao de livros | - |
| 2 | - | Lista livros para encerramento |
| 3 | Tabeliao seleciona livro | - |
| 4 | - | Exibe resumo do livro |
| 5 | - | Valida completude do livro |
| 6 | Tabeliao solicita assinatura | - |
| 7 | - | Gera termo de encerramento |
| 8 | - | Calcula hash de todas as folhas |
| 9 | - | Solicita certificado do tabeliao |
| 10 | - | Aplica assinatura no livro |
| 11 | - | Bloqueia livro para edicao |
| 12 | - | Registra encerramento |

### Estrutura do Livro Assinado

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Assinatura de Livro                                                     │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ LIVRO NOTAS-45                                                   │   │
│  │ Assinatura de Encerramento                                       │   │
│  │                                                                  │   │
│  │ ┌─────────────────────────────────────────────────────────────┐ │   │
│  │ │ Termo de Abertura (Assinado em 01/01/2025)                  │ │   │
│  │ │ Hash: abc123... | Assinatura: Tabeliao                      │ │   │
│  │ └─────────────────────────────────────────────────────────────┘ │   │
│  │                                                                  │   │
│  │ ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐         ┌─────┐       │   │
│  │ │ F.1 │ │ F.2 │ │ F.3 │ │ F.4 │ │ F.5 │  ...   │F.300│       │   │
│  │ │  ✓  │ │  ✓  │ │  ✓  │ │  ✓  │ │  ✓  │         │  ✓  │       │   │
│  │ └─────┘ └─────┘ └─────┘ └─────┘ └─────┘         └─────┘       │   │
│  │                                                                  │   │
│  │ ┌─────────────────────────────────────────────────────────────┐ │   │
│  │ │ Termo de Encerramento (Assinado em 30/11/2025)              │ │   │
│  │ │ Hash Consolidado: xyz789...                                 │ │   │
│  │ │ Assinatura: Tabeliao                                        │ │   │
│  │ │ Total Folhas: 300 | Atos: 1.245                            │ │   │
│  │ └─────────────────────────────────────────────────────────────┘ │   │
│  │                                                                  │   │
│  │ Status: ENCERRADO E ASSINADO (Imutavel)                         │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Interface de Encerramento

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Encerramento de Livro                                                   │
├─────────────────────────────────────────────────────────────────────────┤
│ Livro: NOTAS-45                                                         │
│ Competencia: TABELIONATO DE NOTAS                                       │
│                                                                         │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ Resumo do Livro                                                     ││
│ │─────────────────────────────────────────────────────────────────────││
│ │ Abertura:        01/01/2025                                         ││
│ │ Primeiro Ato:    Escritura #1 em 02/01/2025                         ││
│ │ Ultimo Ato:      Procuracao #1245 em 29/11/2025                     ││
│ │                                                                     ││
│ │ Total de Folhas: 300                                                ││
│ │ Folhas Usadas:   298                                                ││
│ │ Folhas Inutiliz: 2                                                  ││
│ │                                                                     ││
│ │ Total de Atos:   1.245                                              ││
│ │ Documentos:      1.245                                              ││
│ │ Paginas:         2.890                                              ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ ⚠ ATENCAO: Apos o encerramento, o livro sera PERMANENTEMENTE          │
│   bloqueado para qualquer edicao. Esta acao nao pode ser desfeita.    │
│                                                                         │
│ Hash Final do Livro: 9a8b7c6d5e4f3a2b1c0d9e8f7a6b5c4d3e2f1a0b...      │
│                                                                         │
│ Certificado: [MARIA SANTOS - Tabeliao Titular - e-CPF A3 ▼]           │
│                                                                         │
│ [x] Confirmo que revisei todo o conteudo do livro                      │
│ [x] Declaro que todas as folhas estao corretas                         │
│                                                                         │
│                              [Cancelar]  [Encerrar e Assinar Livro]    │
└─────────────────────────────────────────────────────────────────────────┘
```

### Validacoes Pre-Encerramento

| Validacao | Obrigatoria | Descricao |
|-----------|-------------|-----------|
| Folhas completas | Sim | Todas as folhas usadas ou inutilizadas |
| Sequencia correta | Sim | Numeracao sem gaps |
| Atos assinados | Sim | Todos os documentos assinados |
| Tabeliao titular | Sim | Somente tabeliao pode encerrar |
| Termo abertura | Sim | Livro deve ter termo de abertura |

### Fluxos Alternativos

**FA01 - Livro Parcialmente Usado**
- **Condicao:** Folhas em branco restantes
- **Acao:** Sistema requer inutilizacao das folhas

### Excecoes

**EX01 - Documentos Nao Assinados**
- **Condicao:** Atos sem assinatura digital
- **Acao:** Sistema lista pendencias

**EX02 - Certificado Invalido**
- **Condicao:** Certificado nao e do tabeliao titular
- **Acao:** Sistema bloqueia encerramento

### Pos-condicoes
- Livro assinado e encerrado
- Bloqueio permanente (WORM)
- Termo de encerramento gerado

### Regras de Negocio Aplicaveis
- RN-045.3: Assinatura em nivel de livro

---

## UC04 - Configurar Nivel de Assinatura

### Descricao
Administrador define quais niveis de granularidade de assinatura sao permitidos por competencia.

### Atores
- Administrador do Sistema

### Pre-condicoes
- Acesso administrativo
- Competencias cadastradas

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Admin acessa configuracoes | - |
| 2 | - | Exibe competencias |
| 3 | Admin seleciona competencia | - |
| 4 | - | Exibe niveis disponiveis |
| 5 | Admin define niveis permitidos | - |
| 6 | Admin define nivel obrigatorio | - |
| 7 | Admin salva configuracao | - |
| 8 | - | Valida e aplica regras |

### Interface de Configuracao

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Configuracao de Niveis de Assinatura                                    │
├─────────────────────────────────────────────────────────────────────────┤
│ Competencia: [TABELIONATO DE NOTAS ▼]                                  │
│                                                                         │
│ Niveis de Assinatura:                                                   │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ Nivel      │ Permitido │ Obrigatorio │ Descricao                    ││
│ │────────────│───────────│─────────────│──────────────────────────────││
│ │ Pagina     │ [x]       │ [ ]         │ Assinatura por folha        ││
│ │ Documento  │ [x]       │ [x]         │ Assinatura por ato notarial ││
│ │ Livro      │ [x]       │ [x]         │ Termo de encerramento       ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ Competencia: [REGISTRO CIVIL ▼]                                        │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ Nivel      │ Permitido │ Obrigatorio │ Descricao                    ││
│ │────────────│───────────│─────────────│──────────────────────────────││
│ │ Pagina     │ [ ]       │ [ ]         │ Nao aplicavel               ││
│ │ Documento  │ [x]       │ [x]         │ Certidao individual         ││
│ │ Livro      │ [x]       │ [x]         │ Livro de registros          ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ Regras de Hierarquia:                                                   │
│ [x] Assinatura de documento inclui paginas automaticamente             │
│ [x] Assinatura de livro inclui documentos automaticamente              │
│ [ ] Permitir assinaturas redundantes (pagina + documento)              │
│                                                                         │
│                                               [Cancelar]  [Salvar]     │
└─────────────────────────────────────────────────────────────────────────┘
```

### Configuracao por Competencia

| Competencia | Pagina | Documento | Livro |
|-------------|--------|-----------|-------|
| NOTAS | Opcional | Obrigatorio | Obrigatorio |
| CIVIL | Nao | Obrigatorio | Obrigatorio |
| RTD | Nao | Obrigatorio | Obrigatorio |
| PROTESTO | Nao | Obrigatorio | Opcional |
| IMOVEIS | Opcional | Obrigatorio | Obrigatorio |

### Fluxos Alternativos

**FA01 - Copiar Configuracao**
- **Condicao:** Mesma config para varias competencias
- **Acao:** Sistema permite copiar settings

### Excecoes

**EX01 - Conflito de Regras**
- **Condicao:** Configuracao inconsistente
- **Acao:** Sistema alerta e bloqueia

### Pos-condicoes
- Configuracao salva
- Regras aplicadas

### Regras de Negocio Aplicaveis
- RN-045.4: Configuracao por competencia

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-045.1 | RF043 | CN01-CN12 |
| UC02 | RN-045.2 | UC01 | CN13-CN24 |
| UC03 | RN-045.3 | UC02, RF064 | CN25-CN36 |
| UC04 | RN-045.4 | RF002 | CN37-CN45 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
