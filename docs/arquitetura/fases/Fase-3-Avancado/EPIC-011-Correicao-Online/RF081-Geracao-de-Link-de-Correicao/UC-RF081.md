# Casos de Uso - RF081

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF081 - Geracao de Link de Correicao
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Gerar Link de Correicao | Tabeliao gera link temporario |
| UC02 | Configurar Parametros do Link | Tabeliao define restricoes |
| UC03 | Revogar Link | Tabeliao cancela link antes da expiracao |
| UC04 | Listar Links Gerados | Tabeliao consulta historico de links |

---

## UC01 - Gerar Link de Correicao

### Descricao
Tabeliao gera link temporario seguro para acesso do Juiz Corregedor.

### Atores
- Tabeliao/Administrador

### Pre-condicoes
- Usuario com permissao de gerar links
- Serventia cadastrada corretamente

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Tabeliao acessa "Correicao > Gerar Link" | - |
| 2 | - | Exibe formulario de configuracao |
| 3 | Tabeliao define periodo de validade | - |
| 4 | Tabeliao seleciona livros (opcional) | - |
| 5 | Tabeliao confirma geracao | - |
| 6 | - | Gera token seguro |
| 7 | - | Cria link com token |
| 8 | - | Exibe link para copia |
| 9 | - | Registra no audit log |

### Interface de Geracao

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Gerar Link de Correicao                                                 │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ Dados da Correicao:                                                     │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ Serventia: 1º Tabelionato de Notas de Sao Paulo                     ││
│ │ CNS: 12345-6                                                         ││
│ │ Tabeliao Responsavel: Dr. Joao da Silva Santos                      ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ Configuracao do Link:                                                   │
│                                                                         │
│ Validade: [72 horas ▼]                                                 │
│           Inicio: [30/11/2025] [08:00]                                 │
│           Termino: 02/12/2025 08:00 (calculado)                        │
│                                                                         │
│ Escopo de Acesso:                                                       │
│ [*] Todos os livros da serventia                                       │
│ [ ] Livros especificos:                                                │
│     [ ] NOTAS  [ ] CIVIL  [ ] RTD  [ ] PROTESTO  [ ] IMOVEIS          │
│                                                                         │
│ Restricoes Adicionais:                                                  │
│ [ ] Restringir por IP: [_______________________]                       │
│ [x] Permitir download de documentos                                    │
│ [x] Permitir anotacoes                                                 │
│ [ ] Modo somente leitura (sem anotacoes)                               │
│                                                                         │
│ Observacao (interna):                                                   │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ Correicao ordinaria anual - Juiz Dr. Fulano                         ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│                                          [Cancelar]  [Gerar Link]      │
└─────────────────────────────────────────────────────────────────────────┘
```

### Link Gerado

```
┌─────────────────────────────────────────────────────────────────────────┐
│ ✓ Link de Correicao Gerado                                             │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ Link de Acesso:                                                         │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ https://ged.cartorio.com.br/correicao/TkJKSjI4c2RmOGpzZGY4anNk     ││
│ └─────────────────────────────────────────────────────────────────────┘│
│ [Copiar Link]  [Enviar por Email]  [Gerar QR Code]                     │
│                                                                         │
│ Validade: 30/11/2025 08:00 ate 02/12/2025 08:00                        │
│ Acessos permitidos: Ilimitados                                          │
│                                                                         │
│ ⚠ Este link permite acesso completo aos livros da serventia.          │
│   Compartilhe apenas com o Juiz Corregedor responsavel.                │
│                                                                         │
│                                                                [Fechar]│
└─────────────────────────────────────────────────────────────────────────┘
```

### Estrutura do Token

```json
{
  "link_id": "uuid",
  "token": "TkJKSjI4c2RmOGpzZGY4anNk",
  "token_hash": "sha256:...",
  "serventia_id": "uuid",
  "criado_por": "usuario_id",
  "criado_em": "2025-11-30T07:00:00Z",
  "validade": {
    "inicio": "2025-11-30T08:00:00Z",
    "fim": "2025-12-02T08:00:00Z"
  },
  "escopo": {
    "todos_livros": true,
    "competencias": null,
    "livros_especificos": null
  },
  "permissoes": {
    "download": true,
    "anotacoes": true,
    "somente_leitura": false
  },
  "restricoes": {
    "ip_whitelist": null
  },
  "status": "ATIVO"
}
```

### Fluxos Alternativos

**FA01 - Link com Escopo Restrito**
- **Condicao:** Correicao de competencia especifica
- **Acao:** Sistema limita acesso aos livros selecionados

### Excecoes

**EX01 - Link Ativo Existente**
- **Condicao:** Ja existe link valido
- **Acao:** Sistema alerta e oferece revogar anterior

### Pos-condicoes
- Link gerado e armazenado
- Audit log atualizado

### Regras de Negocio Aplicaveis
- RN-081.1: Links com validade maxima de 72 horas

---

## UC02 - Configurar Parametros do Link

### Descricao
Tabeliao define configuracoes de seguranca e escopo do link.

### Atores
- Tabeliao/Administrador

### Pre-condicoes
- Tela de geracao de link acessada

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Tabeliao seleciona periodo | - |
| 2 | Tabeliao define escopo | - |
| 3 | Tabeliao configura permissoes | - |
| 4 | Tabeliao adiciona restricoes | - |
| 5 | - | Valida configuracoes |

### Opcoes de Configuracao

| Parametro | Opcoes | Default |
|-----------|--------|---------|
| Validade | 24h, 48h, 72h | 72h |
| Escopo | Todos, Por competencia, Especificos | Todos |
| Download | Sim/Nao | Sim |
| Anotacoes | Sim/Nao | Sim |
| IP restrito | Lista de IPs | Nenhum |

### Pos-condicoes
- Configuracoes definidas

### Regras de Negocio Aplicaveis
- RN-081.2: Configuracao granular de acesso

---

## UC03 - Revogar Link

### Descricao
Tabeliao cancela link antes de sua expiracao natural.

### Atores
- Tabeliao/Administrador

### Pre-condicoes
- Link ativo existente

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Tabeliao acessa lista de links | - |
| 2 | Tabeliao seleciona link ativo | - |
| 3 | Tabeliao solicita revogacao | - |
| 4 | - | Exibe confirmacao |
| 5 | Tabeliao confirma | - |
| 6 | - | Revoga token |
| 7 | - | Registra revogacao |

### Interface de Revogacao

```
┌─────────────────────────────────────────────────────────────────────────┐
│ ⚠ Revogar Link de Correicao                                            │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ Voce esta prestes a revogar o seguinte link:                           │
│                                                                         │
│ Link: https://ged.cartorio.com.br/correicao/TkJKS...                   │
│ Criado em: 30/11/2025 08:00                                            │
│ Valido ate: 02/12/2025 08:00                                           │
│ Acessos realizados: 3                                                   │
│                                                                         │
│ ⚠ ATENCAO:                                                             │
│ • O link sera imediatamente invalidado                                 │
│ • Sessoes ativas serao encerradas                                      │
│ • Anotacoes ja feitas serao preservadas                                │
│                                                                         │
│ Motivo da revogacao (obrigatorio):                                     │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ Correicao finalizada antes do prazo                                 ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│                                      [Cancelar]  [Confirmar Revogacao] │
└─────────────────────────────────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Sessao Ativa**
- **Condicao:** Corregedor usando o link
- **Acao:** Sistema alerta e oferece notificacao

### Pos-condicoes
- Link revogado
- Sessoes encerradas

### Regras de Negocio Aplicaveis
- RN-081.3: Revogacao com registro de motivo

---

## UC04 - Listar Links Gerados

### Descricao
Tabeliao consulta historico de links de correicao.

### Atores
- Tabeliao/Administrador

### Pre-condicoes
- Acesso a gestao de links

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Tabeliao acessa "Correicao > Historico" | - |
| 2 | - | Lista todos os links |
| 3 | Tabeliao filtra por status/data | - |
| 4 | Tabeliao visualiza detalhes | - |

### Interface de Listagem

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Historico de Links de Correicao                         [+ Novo Link]  │
├─────────────────────────────────────────────────────────────────────────┤
│ Filtros: [Todos Status ▼] [2025 ▼] [Todas Competencias ▼]              │
│                                                                         │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ Link              │ Criado      │ Validade     │ Acessos │ Status   ││
│ │───────────────────│─────────────│──────────────│─────────│──────────││
│ │ TkJKS...          │ 30/11/2025  │ 72h          │ 3       │ ✓ Ativo  ││
│ │ YXNkZm...         │ 15/09/2025  │ 48h          │ 12      │ Expirado ││
│ │ cXdlcn...         │ 10/06/2025  │ 72h          │ 8       │ Revogado ││
│ │ enhjdn...         │ 01/03/2025  │ 72h          │ 15      │ Expirado ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ Clique em um link para ver detalhes e log de acessos                   │
│                                                                         │
│ Total: 4 links | Ativos: 1 | Expirados: 2 | Revogados: 1              │
└─────────────────────────────────────────────────────────────────────────┘
```

### Pos-condicoes
- Historico visualizado

### Regras de Negocio Aplicaveis
- RN-081.4: Historico de links com auditoria

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-081.1 | RF002 | CN01-CN12 |
| UC02 | RN-081.2 | UC01 | CN13-CN20 |
| UC03 | RN-081.3 | UC01 | CN21-CN28 |
| UC04 | RN-081.4 | UC01 | CN29-CN35 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
