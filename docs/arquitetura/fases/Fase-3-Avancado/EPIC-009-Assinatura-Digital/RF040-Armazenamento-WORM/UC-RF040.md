# Casos de Uso - RF040

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF040 - Armazenamento WORM
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Armazenar Documento em WORM | Sistema persiste documento de forma imutavel |
| UC02 | Bloquear Alteracao de Documento | Sistema impede modificacao apos gravacao |
| UC03 | Configurar Politica de Retencao | Admin define tempo minimo de retencao |
| UC04 | Verificar Integridade WORM | Sistema valida que documento nao foi alterado |
| UC05 | Auditar Acessos WORM | Sistema registra todas operacoes |

---

## UC01 - Armazenar Documento em WORM

### Descricao
Sistema armazena documento de forma imutavel seguindo padrao WORM (Write Once Read Many).

### Atores
- Sistema (automatico)

### Pre-condicoes
- Documento finalizado (assinado ou confirmado)
- Storage WORM configurado

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Recebe documento para armazenamento |
| 2 | - | Calcula hash SHA-256 do conteudo |
| 3 | - | Gera timestamp de criacao |
| 4 | - | Aplica politica de retencao |
| 5 | - | Grava no storage WORM |
| 6 | - | Define flag de imutabilidade |
| 7 | - | Registra metadados WORM |
| 8 | - | Confirma gravacao |

### Arquitetura WORM

```
┌─────────────────────────────────────────────────────────────┐
│ Sistema GED                                                 │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  [Documento] → [Hash] → [Timestamp] → [WORM Storage]       │
│       │                                     │               │
│       v                                     v               │
│  Assinado/                          AWS S3 Object Lock      │
│  Confirmado                         Azure Immutable Blob    │
│                                     MinIO WORM              │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Providers WORM Suportados

| Provider | Tecnologia | Compliance |
|----------|------------|------------|
| AWS S3 | Object Lock (Governance/Compliance) | SEC 17a-4 |
| Azure Blob | Immutable Storage | WORM compliant |
| MinIO | Object Locking | S3 compatible |
| Dell EMC | Data Domain | Legal hold |

### Metadados WORM

```json
{
  "documento_id": "uuid",
  "hash_sha256": "abc123...",
  "storage_path": "worm://bucket/tenant/2025/11/doc.pdf",
  "created_at": "2025-11-30T14:00:00Z",
  "retention_until": "2055-11-30T14:00:00Z",
  "immutable": true,
  "compliance_mode": "GOVERNANCE",
  "legal_hold": false
}
```

### Fluxos Alternativos

**FA01 - Legal Hold**
- **Condicao:** Documento sob processo judicial
- **Acao:** Sistema aplica hold adicional

**FA02 - Replicacao**
- **Condicao:** Alta disponibilidade requerida
- **Acao:** Sistema replica para regiao secundaria

### Excecoes

**EX01 - Storage Indisponivel**
- **Condicao:** WORM storage offline
- **Acao:** Sistema enfileira e retenta

**EX02 - Hash Invalido**
- **Condicao:** Corrupcao durante transferencia
- **Acao:** Sistema recalcula e regrava

### Pos-condicoes
- Documento armazenado de forma imutavel
- Hash e timestamp registrados
- Politica de retencao aplicada

### Regras de Negocio Aplicaveis
- RN-040.1: Armazenamento imutavel obrigatorio

---

## UC02 - Bloquear Alteracao de Documento

### Descricao
Sistema impede qualquer modificacao em documento apos gravacao WORM.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Documento gravado em WORM
- Flag de imutabilidade ativo

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario tenta alterar documento | - |
| 2 | - | Verifica flag de imutabilidade |
| 3 | - | Detecta documento WORM |
| 4 | - | Bloqueia operacao |
| 5 | - | Retorna erro explicativo |
| 6 | - | Registra tentativa em auditoria |

### Operacoes Bloqueadas

| Operacao | Bloqueada | Permitida |
|----------|-----------|-----------|
| DELETE | Sim | Nunca |
| UPDATE conteudo | Sim | Nunca |
| UPDATE metadados basicos | Sim | Nunca |
| UPDATE tags/anotacoes | Nao | Sim (camada separada) |
| READ | Nao | Sempre |
| COPY | Nao | Sim |

### Mensagem de Bloqueio

```
┌─────────────────────────────────────────────────────────────┐
│ ⛔ Operacao Nao Permitida                                   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│ Este documento esta protegido por armazenamento WORM       │
│ e nao pode ser modificado ou excluido.                     │
│                                                             │
│ Detalhes:                                                   │
│ • Gravado em: 15/01/2024 14:30:00                         │
│ • Retencao ate: 15/01/2054                                 │
│ • Modo: COMPLIANCE                                         │
│                                                             │
│ Para adicionar anotacoes, use a funcao de comentarios.     │
│                                                             │
│ [OK]                                                        │
└─────────────────────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Anotacao em Camada Separada**
- **Condicao:** Usuario quer adicionar informacao
- **Acao:** Sistema permite anotacao em camada overlay

### Excecoes

**EX01 - Tentativa de Bypass**
- **Condicao:** Acesso direto ao storage
- **Acao:** Storage rejeita e alerta admin

### Pos-condicoes
- Operacao bloqueada
- Documento intacto
- Auditoria registrada

### Regras de Negocio Aplicaveis
- RN-040.2: Bloqueio de alteracao

---

## UC03 - Configurar Politica de Retencao

### Descricao
Administrador define tempo minimo de retencao para documentos.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario com permissao de configuracao
- Storage WORM disponivel

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Admin acessa "Config > Retencao WORM" | - |
| 2 | - | Exibe politicas existentes |
| 3 | Admin cria/edita politica | - |
| 4 | Admin define tipo de documento | - |
| 5 | Admin define periodo de retencao | - |
| 6 | Admin define modo (Governance/Compliance) | - |
| 7 | Admin salva | - |
| 8 | - | Valida e aplica politica |

### Interface de Configuracao

```
┌─────────────────────────────────────────────────────────────┐
│ Politicas de Retencao WORM                                  │
├─────────────────────────────────────────────────────────────┤
│ [+ Nova Politica]                                          │
│                                                             │
│ ┌─────────────────────────────────────────────────────────┐│
│ │ Tipo Documento      │ Retencao  │ Modo       │ Status  ││
│ │─────────────────────│───────────│────────────│─────────││
│ │ Certidao Nascimento │ 100 anos  │ Compliance │ Ativo   ││
│ │ Certidao Casamento  │ 100 anos  │ Compliance │ Ativo   ││
│ │ Escritura           │ 30 anos   │ Governance │ Ativo   ││
│ │ Procuracao          │ 10 anos   │ Governance │ Ativo   ││
│ │ Documento Auxiliar  │ 5 anos    │ Governance │ Ativo   ││
│ └─────────────────────────────────────────────────────────┘│
└─────────────────────────────────────────────────────────────┘
```

### Modos de Retencao

| Modo | Descricao | Permite Remocao |
|------|-----------|-----------------|
| GOVERNANCE | Protecao administrativa | Com permissao especial |
| COMPLIANCE | Protecao regulatoria | Nunca (ate expirar) |

### Periodos de Retencao por Lei

| Tipo Documento | Retencao Legal | Recomendado |
|----------------|----------------|-------------|
| Certidoes (RC) | Permanente | 100 anos |
| Escrituras | 30 anos | 50 anos |
| Procuracoes | 5 anos | 10 anos |
| Protocolos | 5 anos | 10 anos |

### Fluxos Alternativos

**FA01 - Herdar Politica**
- **Condicao:** Novo tipo herda de existente
- **Acao:** Sistema aplica politica pai

### Excecoes

**EX01 - Retencao Menor que Legal**
- **Condicao:** Admin define periodo < legal
- **Acao:** Sistema alerta e bloqueia

### Pos-condicoes
- Politica configurada
- Novos documentos seguirao politica

### Regras de Negocio Aplicaveis
- RN-040.3: Retencao configuravel

---

## UC04 - Verificar Integridade WORM

### Descricao
Sistema valida periodicamente que documentos WORM nao foram alterados.

### Atores
- Sistema (job automatico)
- Administrador (verificacao manual)

### Pre-condicoes
- Documentos em storage WORM
- Hashes originais registrados

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Inicia verificacao (job ou manual) |
| 2 | - | Seleciona lote de documentos |
| 3 | - | Para cada documento: |
| 4 | - | - Recalcula hash do arquivo |
| 5 | - | - Compara com hash registrado |
| 6 | - | - Verifica timestamp |
| 7 | - | Gera relatorio de integridade |
| 8 | - | Alerta se inconsistencia |

### Processo de Verificacao

```
┌─────────────────────────────────────────────────────────────┐
│ Verificacao de Integridade WORM                             │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│ [DOCUMENTO] → [LER ARQUIVO] → [CALCULAR HASH] → [COMPARAR] │
│                                                    │        │
│                                            ┌───────┴───────┐│
│                                            │               ││
│                                         [MATCH]      [MISMATCH]│
│                                            │               ││
│                                            v               v │
│                                          [OK]         [ALERTA]│
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Relatorio de Verificacao

```
┌─────────────────────────────────────────────────────────────┐
│ Relatorio de Integridade WORM - 30/11/2025                  │
├─────────────────────────────────────────────────────────────┤
│ Periodo: Novembro 2025                                      │
│ Documentos Verificados: 15.234                              │
│ Integros: 15.234 (100%)                                     │
│ Alertas: 0                                                  │
│                                                             │
│ Status: ✓ TODOS OS DOCUMENTOS INTEGROS                     │
│                                                             │
│ Detalhes:                                                   │
│ • Hash SHA-256: 15.234 verificados                         │
│ • Timestamps: 15.234 validos                               │
│ • Retencao: 0 expirados                                    │
│                                                             │
│ Proxima verificacao: 30/12/2025                            │
└─────────────────────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Verificacao Manual**
- **Condicao:** Admin quer verificar documento especifico
- **Acao:** Sistema verifica e exibe resultado

### Excecoes

**EX01 - Hash Nao Confere**
- **Condicao:** Corrupcao detectada
- **Acao:** Sistema bloqueia acesso, notifica admin, aciona backup

### Pos-condicoes
- Integridade verificada
- Relatorio gerado
- Alertas enviados (se necessario)

### Regras de Negocio Aplicaveis
- RN-040.4: Verificacao de integridade

---

## UC05 - Auditar Acessos WORM

### Descricao
Sistema registra todas operacoes realizadas em documentos WORM.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Documento em storage WORM
- Auditoria habilitada

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario/Sistema acessa documento | - |
| 2 | - | Captura operacao |
| 3 | - | Registra detalhes da acao |
| 4 | - | Grava em log imutavel |
| 5 | - | Disponibiliza para consulta |

### Eventos Auditados

| Evento | Descricao | Criticidade |
|--------|-----------|-------------|
| WORM_WRITE | Gravacao inicial | INFO |
| WORM_READ | Leitura do documento | INFO |
| WORM_VERIFY | Verificacao de integridade | INFO |
| WORM_BLOCK | Tentativa de alteracao bloqueada | WARNING |
| WORM_INTEGRITY_FAIL | Falha de integridade | CRITICAL |
| WORM_RETENTION_EXTEND | Extensao de retencao | INFO |
| WORM_LEGAL_HOLD | Aplicacao de hold legal | WARNING |

### Registro de Auditoria

```json
{
  "event_id": "uuid",
  "event_type": "WORM_READ",
  "timestamp": "2025-11-30T14:30:00Z",
  "documento_id": "uuid",
  "usuario_id": "uuid",
  "usuario_nome": "Maria Santos",
  "ip_origem": "192.168.1.100",
  "user_agent": "Mozilla/5.0...",
  "detalhes": {
    "acao": "download",
    "formato": "PDF",
    "motivo": "Emissao de certidao"
  },
  "hash_no_momento": "sha256:abc123..."
}
```

### Consulta de Auditoria

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Auditoria WORM - Documento #12345                                       │
├─────────────────────────────────────────────────────────────────────────┤
│ Filtros: [Todos os Eventos v]  Periodo: [Ultimo Mes v]  [Buscar]       │
├─────────────────────────────────────────────────────────────────────────┤
│ Data/Hora           │ Evento      │ Usuario       │ IP          │ Det  │
│─────────────────────│─────────────│───────────────│─────────────│──────│
│ 30/11/2025 14:30    │ READ        │ Maria Santos  │ 192.168.1.1 │ [>]  │
│ 29/11/2025 10:15    │ READ        │ Joao Silva    │ 192.168.1.2 │ [>]  │
│ 15/11/2025 09:00    │ VERIFY      │ Sistema       │ -           │ [>]  │
│ 15/01/2024 14:00    │ WRITE       │ Admin         │ 192.168.1.5 │ [>]  │
├─────────────────────────────────────────────────────────────────────────┤
│ Total: 4 eventos                                        [Exportar CSV] │
└─────────────────────────────────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Exportar Auditoria**
- **Condicao:** Admin precisa de relatorio
- **Acao:** Sistema exporta CSV/PDF

### Excecoes

**EX01 - Log Cheio**
- **Condicao:** Storage de auditoria cheio
- **Acao:** Sistema arquiva logs antigos

### Pos-condicoes
- Evento registrado
- Disponivel para consulta

### Regras de Negocio Aplicaveis
- RN-040.5: Auditoria obrigatoria

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-040.1 | RF011 | CN01-CN15 |
| UC02 | RN-040.2 | UC01 | CN16-CN25 |
| UC03 | RN-040.3 | - | CN26-CN35 |
| UC04 | RN-040.4 | UC01 | CN36-CN45 |
| UC05 | RN-040.5 | UC01 | CN46-CN55 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
