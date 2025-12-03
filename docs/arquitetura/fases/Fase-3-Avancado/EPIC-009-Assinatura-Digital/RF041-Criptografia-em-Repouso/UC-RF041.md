# Casos de Uso - RF041

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF041 - Criptografia em Repouso
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Criptografar Documento | Sistema encripta arquivo no armazenamento |
| UC02 | Descriptografar para Acesso | Sistema decripta para leitura autorizada |
| UC03 | Gerenciar Chaves de Criptografia | Admin gerencia chaves KMS |
| UC04 | Rotacionar Chaves | Sistema atualiza chaves periodicamente |

---

## UC01 - Criptografar Documento

### Descricao
Sistema criptografa automaticamente documentos antes de armazenar.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Documento pronto para armazenamento
- Chaves KMS configuradas

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Recebe documento para armazenar |
| 2 | - | Gera chave de dados (DEK) |
| 3 | - | Criptografa documento com DEK |
| 4 | - | Criptografa DEK com chave mestra (KEK) |
| 5 | - | Armazena documento cifrado |
| 6 | - | Armazena DEK cifrada junto |
| 7 | - | Registra metadados de criptografia |

### Arquitetura de Envelope Encryption

```
┌─────────────────────────────────────────────────────────────┐
│ Envelope Encryption                                         │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  [Documento] ──────────────────────────────────────────────│
│       │                                                     │
│       v                                                     │
│  ┌─────────────────┐                                       │
│  │ Gera DEK        │ ← Data Encryption Key (unica/doc)     │
│  │ (AES-256)       │                                       │
│  └────────┬────────┘                                       │
│           │                                                 │
│           v                                                 │
│  ┌─────────────────┐    ┌─────────────────┐                │
│  │ Criptografa Doc │    │ Criptografa DEK │                │
│  │ com DEK         │    │ com KEK (KMS)   │                │
│  └────────┬────────┘    └────────┬────────┘                │
│           │                      │                          │
│           v                      v                          │
│  ┌────────────────────────────────────────┐                │
│  │ [Doc Cifrado] + [DEK Cifrada]          │                │
│  │           Armazenado                    │                │
│  └────────────────────────────────────────┘                │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Algoritmos Utilizados

| Componente | Algoritmo | Tamanho |
|------------|-----------|---------|
| Criptografia de Dados | AES-256-GCM | 256 bits |
| Criptografia de Chave | RSA-OAEP | 2048+ bits |
| Hash de Integridade | SHA-256 | 256 bits |
| IV/Nonce | Random | 96 bits (GCM) |

### Metadados de Criptografia

```json
{
  "documento_id": "uuid",
  "encryption": {
    "algorithm": "AES-256-GCM",
    "key_id": "kms://key/uuid",
    "iv": "base64...",
    "tag": "base64...",
    "encrypted_dek": "base64...",
    "encrypted_at": "2025-11-30T14:00:00Z"
  }
}
```

### Fluxos Alternativos

**FA01 - Criptografia por Tenant**
- **Condicao:** Multi-tenant com chaves separadas
- **Acao:** Sistema usa KEK especifica do tenant

### Excecoes

**EX01 - KMS Indisponivel**
- **Condicao:** Servico de chaves offline
- **Acao:** Sistema enfileira e retenta

### Pos-condicoes
- Documento criptografado armazenado
- DEK cifrada armazenada
- Metadados registrados

### Regras de Negocio Aplicaveis
- RN-041.1: Criptografia AES-256 obrigatoria

---

## UC02 - Descriptografar para Acesso

### Descricao
Sistema descriptografa documento quando usuario autorizado solicita acesso.

### Atores
- Usuario Autenticado
- Sistema (automatico)

### Pre-condicoes
- Usuario com permissao de acesso
- Documento criptografado
- KMS disponivel

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario solicita documento | - |
| 2 | - | Verifica permissao |
| 3 | - | Busca documento cifrado |
| 4 | - | Busca DEK cifrada |
| 5 | - | Envia DEK ao KMS para decriptar |
| 6 | - | Recebe DEK em texto plano |
| 7 | - | Decripta documento com DEK |
| 8 | - | Entrega documento ao usuario |
| 9 | - | Descarta DEK da memoria |

### Processo de Decriptacao

```
┌─────────────────────────────────────────────────────────────┐
│ Decriptacao                                                 │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  [Usuario Autorizado]                                       │
│         │                                                   │
│         v                                                   │
│  ┌─────────────────┐                                       │
│  │ Verifica        │                                       │
│  │ Permissao       │                                       │
│  └────────┬────────┘                                       │
│           │ OK                                              │
│           v                                                 │
│  ┌─────────────────┐    ┌─────────────────┐                │
│  │ Busca Doc       │    │ Decripta DEK    │                │
│  │ Cifrado         │    │ via KMS         │                │
│  └────────┬────────┘    └────────┬────────┘                │
│           │                      │                          │
│           v                      v                          │
│  ┌────────────────────────────────────────┐                │
│  │ Decripta Documento com DEK             │                │
│  └────────────────────────────────────────┘                │
│                      │                                      │
│                      v                                      │
│              [Documento Legivel]                            │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Seguranca em Memoria

| Pratica | Descricao |
|---------|-----------|
| Zero DEK | Limpa DEK da memoria apos uso |
| No Cache | Nao cacheia documento decriptado |
| Short-lived | Token de acesso com TTL curto |
| Audit | Registra cada decriptacao |

### Fluxos Alternativos

**FA01 - Cache Temporario**
- **Condicao:** Multiplos acessos rapidos
- **Acao:** Sistema cacheia por tempo limitado (30s)

### Excecoes

**EX01 - Chave Revogada**
- **Condicao:** KEK foi revogada
- **Acao:** Sistema bloqueia acesso, alerta admin

**EX02 - Corrupcao de Tag**
- **Condicao:** Tag de autenticacao falha
- **Acao:** Sistema rejeita e alerta (possivel tamper)

### Pos-condicoes
- Documento decriptado entregue
- DEK removida da memoria
- Acesso auditado

### Regras de Negocio Aplicaveis
- RN-041.2: Decriptacao sob demanda

---

## UC03 - Gerenciar Chaves de Criptografia

### Descricao
Administrador gerencia chaves mestras no KMS.

### Atores
- Administrador de Seguranca

### Pre-condicoes
- Acesso ao KMS
- Permissao de gestao de chaves

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Admin acessa "Seguranca > Chaves" | - |
| 2 | - | Lista chaves existentes |
| 3 | Admin cria/visualiza chave | - |
| 4 | - | Exibe detalhes (sem valor) |
| 5 | Admin configura politicas | - |
| 6 | Admin salva | - |

### Interface de Gestao de Chaves

```
┌─────────────────────────────────────────────────────────────┐
│ Gestao de Chaves de Criptografia                            │
├─────────────────────────────────────────────────────────────┤
│ [+ Nova Chave]                                             │
│                                                             │
│ ┌─────────────────────────────────────────────────────────┐│
│ │ ID         │ Alias      │ Status  │ Rotacao │ Criacao  ││
│ │────────────│────────────│─────────│─────────│──────────││
│ │ kms-001    │ master-key │ Ativa   │ Anual   │ 01/2024  ││
│ │ kms-002    │ tenant-abc │ Ativa   │ Anual   │ 06/2024  ││
│ │ kms-000    │ legacy     │ Inativa │ -       │ 2020     ││
│ └─────────────────────────────────────────────────────────┘│
│                                                             │
│ Provedores KMS:                                            │
│ [AWS KMS] [Azure Key Vault] [HashiCorp Vault]              │
└─────────────────────────────────────────────────────────────┘
```

### Provedores KMS Suportados

| Provedor | Tipo | HSM |
|----------|------|-----|
| AWS KMS | Cloud | Sim (CloudHSM) |
| Azure Key Vault | Cloud | Sim |
| HashiCorp Vault | On-prem/Cloud | Opcional |
| Google Cloud KMS | Cloud | Sim |

### Politicas de Chave

| Politica | Descricao |
|----------|-----------|
| Rotacao | Frequencia de rotacao automatica |
| Acesso | Quem pode usar a chave |
| Auditoria | Log de todas operacoes |
| Backup | Exportacao segura (wrap) |

### Fluxos Alternativos

**FA01 - Importar Chave Externa**
- **Condicao:** Migracao de sistema
- **Acao:** Sistema importa chave wrapped

### Excecoes

**EX01 - Chave em Uso**
- **Condicao:** Tentativa de deletar chave ativa
- **Acao:** Sistema bloqueia operacao

### Pos-condicoes
- Chaves gerenciadas
- Politicas aplicadas

### Regras de Negocio Aplicaveis
- RN-041.3: Gestao centralizada de chaves

---

## UC04 - Rotacionar Chaves

### Descricao
Sistema atualiza chaves de criptografia periodicamente.

### Atores
- Sistema (job automatico)
- Administrador (rotacao manual)

### Pre-condicoes
- Politica de rotacao definida
- Chave proxima de expirar ou solicitacao manual

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Detecta necessidade de rotacao |
| 2 | - | Gera nova versao da chave (KEK v2) |
| 3 | - | Mantem KEK v1 para leitura |
| 4 | - | Novos documentos usam KEK v2 |
| 5 | - | Re-encripta DEKs existentes (gradual) |
| 6 | - | Marca KEK v1 como deprecated |
| 7 | - | Desativa KEK v1 apos migracao |

### Processo de Rotacao

```
┌─────────────────────────────────────────────────────────────┐
│ Rotacao de Chaves                                           │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Tempo T0                    Tempo T1                       │
│  ┌─────────────┐            ┌─────────────┐                │
│  │ KEK v1      │            │ KEK v1      │ (leitura)      │
│  │ (Ativa)     │     →      │ KEK v2      │ (escrita)      │
│  └─────────────┘            └─────────────┘                │
│                                                             │
│  Tempo T2 (migracao)         Tempo T3                       │
│  ┌─────────────┐            ┌─────────────┐                │
│  │ KEK v1      │ (DEKs      │ KEK v1      │ (desativada)   │
│  │ KEK v2      │  migradas) │ KEK v2      │ (unica ativa)  │
│  └─────────────┘            └─────────────┘                │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Migracao de DEKs

| Estrategia | Descricao |
|------------|-----------|
| Lazy | Re-encripta ao acessar documento |
| Background | Job re-encripta em lotes |
| Immediate | Re-encripta todos imediatamente |

### Cronograma de Rotacao

| Tipo de Chave | Frequencia | Trigger |
|---------------|------------|---------|
| KEK Master | Anual | Automatico + manual |
| KEK Tenant | Anual | Automatico |
| DEK | Nunca (por doc) | - |

### Fluxos Alternativos

**FA01 - Rotacao de Emergencia**
- **Condicao:** Suspeita de comprometimento
- **Acao:** Sistema forca rotacao imediata

### Excecoes

**EX01 - Migracao Falhou**
- **Condicao:** Erro ao re-encriptar DEK
- **Acao:** Sistema mantem KEK antiga ativa

### Pos-condicoes
- Nova chave ativa
- Chave antiga deprecated/desativada
- DEKs migradas (eventual)

### Regras de Negocio Aplicaveis
- RN-041.4: Rotacao periodica obrigatoria

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-041.1 | RF011 | CN01-CN12 |
| UC02 | RN-041.2 | UC01 | CN13-CN25 |
| UC03 | RN-041.3 | - | CN26-CN35 |
| UC04 | RN-041.4 | UC03 | CN36-CN45 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
