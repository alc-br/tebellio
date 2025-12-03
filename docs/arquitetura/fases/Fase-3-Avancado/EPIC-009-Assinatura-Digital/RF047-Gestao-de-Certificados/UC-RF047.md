# Casos de Uso - RF047

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF047 - Gestao de Certificados
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Cadastrar Certificado | Usuario registra novo certificado no sistema |
| UC02 | Configurar Certificado Padrao | Usuario define certificado preferencial |
| UC03 | Renovar Certificado | Sistema gerencia renovacao de certificados |
| UC04 | Monitorar Validade | Sistema alerta sobre expiracao |
| UC05 | Revogar/Remover Certificado | Usuario remove certificado do sistema |

---

## UC01 - Cadastrar Certificado

### Descricao
Usuario registra um novo certificado digital ICP-Brasil no sistema.

### Atores
- Usuario Autenticado (Escrevente/Tabeliao)
- Administrador

### Pre-condicoes
- Usuario autenticado
- Certificado digital valido (A1/A3/A4)
- Token/SmartCard conectado (para A3)

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario acessa "Meus Certificados" | - |
| 2 | Usuario solicita adicionar certificado | - |
| 3 | - | Detecta certificados disponiveis |
| 4 | Usuario seleciona certificado | - |
| 5 | - | Solicita PIN do certificado |
| 6 | Usuario informa PIN | - |
| 7 | - | Valida certificado ICP-Brasil |
| 8 | - | Extrai informacoes do certificado |
| 9 | - | Registra certificado no sistema |
| 10 | - | Confirma cadastro |

### Tipos de Certificado Suportados

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Tipos de Certificado ICP-Brasil                                         │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ A1 - Certificado em Software                                    │   │
│  │────────────────────────────────────────────────────────────────│   │
│  │ Armazenamento: Arquivo .PFX/.P12                               │   │
│  │ Validade: 1 ano                                                 │   │
│  │ Seguranca: Media (senha de arquivo)                            │   │
│  │ Uso: Automacao, sistemas                                        │   │
│  │ Cadastro: Upload do arquivo + senha                            │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ A3 - Certificado em Hardware (Token/SmartCard)                  │   │
│  │────────────────────────────────────────────────────────────────│   │
│  │ Armazenamento: Token USB ou SmartCard                          │   │
│  │ Validade: 3 anos                                                │   │
│  │ Seguranca: Alta (PIN + hardware)                               │   │
│  │ Uso: Assinaturas manuais, atos notariais                       │   │
│  │ Cadastro: Conexao do dispositivo + PIN                         │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ A4 - Certificado em HSM                                         │   │
│  │────────────────────────────────────────────────────────────────│   │
│  │ Armazenamento: HSM (Hardware Security Module)                  │   │
│  │ Validade: 3-6 anos                                              │   │
│  │ Seguranca: Muito Alta (FIPS 140-2 Level 3+)                    │   │
│  │ Uso: Alta volumetria, servidores                               │   │
│  │ Cadastro: Configuracao de conexao com HSM                      │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Interface de Cadastro

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Adicionar Certificado Digital                                           │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ Origem do Certificado:                                                  │
│ [*] Token/SmartCard conectado                                          │
│ [ ] Arquivo .PFX/.P12                                                   │
│ [ ] HSM (configuracao avancada)                                         │
│                                                                         │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ Certificados Detectados                                             ││
│ │─────────────────────────────────────────────────────────────────────││
│ │ [*] JOAO DA SILVA                                                   ││
│ │     CPF: ***.456.789-**                                             ││
│ │     Tipo: e-CPF A3                                                  ││
│ │     Emissor: AC VALID RFB v5                                        ││
│ │     Validade: 01/01/2024 - 01/01/2027                               ││
│ │     Dispositivo: SafeNet eToken 5110                                ││
│ │                                                                     ││
│ │ [ ] CARTORIO SANTOS LTDA                                            ││
│ │     CNPJ: **.567.890/0001-**                                        ││
│ │     Tipo: e-CNPJ A3                                                 ││
│ │     ...                                                             ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ PIN do Certificado:                                                     │
│ ┌─────────────────────┐                                                │
│ │ ●●●●●●●●            │                                                │
│ └─────────────────────┘                                                │
│                                                                         │
│ [x] Definir como certificado padrao                                    │
│ [x] Lembrar PIN nesta sessao                                           │
│                                                                         │
│                                    [Cancelar]  [Adicionar Certificado] │
└─────────────────────────────────────────────────────────────────────────┘
```

### Informacoes Extraidas

| Campo | Origem | Obrigatorio |
|-------|--------|-------------|
| Nome do Titular | Subject CN | Sim |
| CPF/CNPJ | Subject OU | Sim |
| Email | Subject E | Nao |
| Tipo (A1/A3/A4) | Key Usage | Sim |
| Emissor (CA) | Issuer | Sim |
| Numero de Serie | Serial | Sim |
| Data de Validade | Not After | Sim |
| Thumbprint | SHA-1/SHA-256 | Sim |

### Fluxos Alternativos

**FA01 - Certificado A1 (Arquivo)**
- **Condicao:** Usuario seleciona arquivo
- **Acao:** Sistema solicita upload + senha

**FA02 - HSM Remoto**
- **Condicao:** Certificado em HSM
- **Acao:** Sistema solicita configuracao de conexao

### Excecoes

**EX01 - PIN Incorreto**
- **Condicao:** PIN invalido (max 3 tentativas)
- **Acao:** Sistema bloqueia apos 3 erros

**EX02 - Certificado Ja Cadastrado**
- **Condicao:** Thumbprint ja existe
- **Acao:** Sistema alerta duplicidade

**EX03 - Certificado Expirado**
- **Condicao:** Data atual > validade
- **Acao:** Sistema rejeita cadastro

**EX04 - Certificado Nao ICP-Brasil**
- **Condicao:** Cadeia nao e ICP-Brasil
- **Acao:** Sistema rejeita

### Pos-condicoes
- Certificado registrado
- Disponivel para assinaturas
- Auditoria registrada

### Regras de Negocio Aplicaveis
- RN-047.1: Somente certificados ICP-Brasil validos

---

## UC02 - Configurar Certificado Padrao

### Descricao
Usuario define qual certificado sera usado como padrao para assinaturas.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Usuario possui certificados cadastrados
- Pelo menos um certificado valido

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario acessa "Meus Certificados" | - |
| 2 | - | Lista certificados cadastrados |
| 3 | Usuario seleciona certificado | - |
| 4 | Usuario marca como padrao | - |
| 5 | - | Valida certificado ainda valido |
| 6 | - | Atualiza preferencia |
| 7 | - | Confirma alteracao |

### Interface de Gestao

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Meus Certificados Digitais                                              │
├─────────────────────────────────────────────────────────────────────────┤
│ [+ Adicionar Certificado]                                              │
│                                                                         │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ JOAO DA SILVA (e-CPF A3)                              [★ PADRAO]   ││
│ │─────────────────────────────────────────────────────────────────────││
│ │ CPF: ***.456.789-**                                                 ││
│ │ Emissor: AC VALID RFB v5                                            ││
│ │ Validade: 01/01/2024 - 01/01/2027 (784 dias restantes)             ││
│ │ Dispositivo: SafeNet eToken 5110                                    ││
│ │ Status: ✓ Valido                                                    ││
│ │                                                                     ││
│ │ [Usar para Assinar]  [Definir Padrao]  [Remover]                    ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ JOAO DA SILVA (e-CPF A1)                                           ││
│ │─────────────────────────────────────────────────────────────────────││
│ │ CPF: ***.456.789-**                                                 ││
│ │ Emissor: AC Certisign RFB G5                                        ││
│ │ Validade: 15/06/2025 - 15/06/2026 (198 dias restantes)             ││
│ │ Arquivo: certificado_joao.pfx                                       ││
│ │ Status: ✓ Valido                                                    ││
│ │                                                                     ││
│ │ [Usar para Assinar]  [Definir Padrao]  [Remover]                    ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ CARTORIO SANTOS LTDA (e-CNPJ A3)                                   ││
│ │─────────────────────────────────────────────────────────────────────││
│ │ CNPJ: **.567.890/0001-**                                            ││
│ │ Validade: 01/03/2024 - 01/03/2027                                   ││
│ │ Status: ⚠ Expira em 90 dias                                        ││
│ │                                                                     ││
│ │ [Usar para Assinar]  [Definir Padrao]  [Remover]  [Renovar]         ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Preferencias de Certificado

| Contexto | Certificado Usado |
|----------|-------------------|
| Assinatura manual | Certificado padrao do usuario |
| Assinatura em lote | Selecionado no inicio do lote |
| Assinatura automatica (A1) | Configurado para automacao |
| Encerramento de livro | Certificado do tabeliao titular |

### Fluxos Alternativos

**FA01 - Certificado por Competencia**
- **Condicao:** Diferentes certificados por tipo de ato
- **Acao:** Sistema permite configuracao granular

### Excecoes

**EX01 - Certificado Expirado**
- **Condicao:** Certificado selecionado expirou
- **Acao:** Sistema impede definir como padrao

### Pos-condicoes
- Certificado padrao atualizado
- Preferencia salva no perfil

### Regras de Negocio Aplicaveis
- RN-047.2: Certificado padrao por usuario

---

## UC03 - Renovar Certificado

### Descricao
Sistema gerencia o processo de renovacao de certificados proximos do vencimento.

### Atores
- Usuario Autenticado
- Sistema (alertas)

### Pre-condicoes
- Certificado proximo de expirar
- Usuario com permissao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Detecta certificado expirando |
| 2 | - | Notifica usuario |
| 3 | Usuario acessa renovacao | - |
| 4 | - | Exibe instrucoes de renovacao |
| 5 | Usuario adquire novo certificado | - |
| 6 | Usuario cadastra novo certificado | - |
| 7 | - | Vincula novo ao antigo |
| 8 | - | Migra configuracoes |
| 9 | - | Marca antigo como substituido |

### Cronograma de Alertas

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Alertas de Expiracao de Certificado                                     │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Dias ate                                                               │
│  Expiracao     Alerta                                                   │
│  ─────────────────────────────────────────────────────────────────────  │
│                                                                         │
│  90 dias  ──>  📧 Email informativo                                    │
│                "Seu certificado expira em 90 dias"                     │
│                                                                         │
│  60 dias  ──>  📧 Email + 🔔 Notificacao no sistema                    │
│                "Providencie a renovacao do seu certificado"            │
│                                                                         │
│  30 dias  ──>  📧 Email + 🔔 Notificacao + ⚠ Banner no sistema        │
│                "URGENTE: Certificado expira em 30 dias"                │
│                                                                         │
│  15 dias  ──>  📧 Email + 🔔 Notificacao diaria + ⚠ Popup             │
│                "CRITICO: Renove seu certificado imediatamente"         │
│                                                                         │
│  7 dias   ──>  📧 Email diario + Bloqueio de novas assinaturas        │
│                "Certificado expirando - Assinaturas bloqueadas"        │
│                                                                         │
│  0 dias   ──>  Certificado marcado como EXPIRADO                       │
│                Nao pode mais ser usado                                  │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Interface de Renovacao

```
┌─────────────────────────────────────────────────────────────────────────┐
│ ⚠ Renovacao de Certificado                                             │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ Certificado: JOAO DA SILVA (e-CPF A3)                                  │
│ Expira em: 15/02/2026 (77 dias)                                        │
│                                                                         │
│ Status: ⚠ RENOVACAO RECOMENDADA                                        │
│                                                                         │
│ Passos para Renovacao:                                                  │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ 1. [x] Solicitar novo certificado junto a Autoridade Certificadora ││
│ │        (AC VALID RFB v5 ou outra AC credenciada)                    ││
│ │                                                                     ││
│ │ 2. [ ] Aguardar emissao do novo certificado                         ││
│ │        (prazo tipico: 1-5 dias uteis)                               ││
│ │                                                                     ││
│ │ 3. [ ] Cadastrar novo certificado no sistema                        ││
│ │        [+ Adicionar Novo Certificado]                               ││
│ │                                                                     ││
│ │ 4. [ ] Sistema migrara configuracoes automaticamente                ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ Autoridades Certificadoras para Renovacao:                              │
│ • AC VALID - www.valid.com.br                                          │
│ • Certisign - www.certisign.com.br                                     │
│ • Serasa Experian - serasa.certificadodigital.com.br                   │
│                                                                         │
│ [Ja Tenho Novo Certificado]  [Lembrar Depois]  [Fechar]                │
└─────────────────────────────────────────────────────────────────────────┘
```

### Migracao de Configuracoes

| Configuracao | Acao |
|--------------|------|
| Certificado padrao | Transferir para novo |
| Historico de assinaturas | Vincular ao novo |
| Permissoes | Manter as mesmas |
| Preferencias | Copiar para novo |

### Fluxos Alternativos

**FA01 - Renovacao Antecipada**
- **Condicao:** Usuario renova antes dos 90 dias
- **Acao:** Sistema aceita e migra

### Excecoes

**EX01 - Certificado Ja Expirado**
- **Condicao:** Tentativa de renovar apos expiracao
- **Acao:** Sistema trata como novo certificado

### Pos-condicoes
- Novo certificado cadastrado
- Configuracoes migradas
- Antigo marcado como substituido

### Regras de Negocio Aplicaveis
- RN-047.3: Alertas de expiracao em 90/60/30/15/7 dias

---

## UC04 - Monitorar Validade

### Descricao
Sistema monitora continuamente a validade dos certificados cadastrados.

### Atores
- Sistema (job automatico)
- Administrador (consulta)

### Pre-condicoes
- Certificados cadastrados no sistema
- Job de monitoramento ativo

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Job executa diariamente |
| 2 | - | Verifica validade de cada certificado |
| 3 | - | Consulta status de revogacao (OCSP) |
| 4 | - | Atualiza status no sistema |
| 5 | - | Envia alertas se necessario |
| 6 | Admin acessa dashboard | - |
| 7 | - | Exibe visao consolidada |

### Dashboard de Monitoramento

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Monitoramento de Certificados                            [Atualizar]   │
├─────────────────────────────────────────────────────────────────────────┤
│ Ultima verificacao: 30/11/2025 06:00                                   │
│                                                                         │
│ ┌──────────────────────────────────────────────────────────────────┐   │
│ │ Resumo                                                            │   │
│ │────────────────────────────────────────────────────────────────── │   │
│ │ Total Certificados:     45                                        │   │
│ │ ✓ Validos:              38 (84%)                                  │   │
│ │ ⚠ Expirando (<90 dias): 5  (11%)                                  │   │
│ │ ✗ Expirados:            2  (5%)                                   │   │
│ │ ⊘ Revogados:            0  (0%)                                   │   │
│ └──────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│ Certificados com Atencao Necessaria:                                    │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ Usuario          │ Certificado      │ Status    │ Dias  │ Acao    ││
│ │──────────────────│──────────────────│───────────│───────│─────────││
│ │ Maria Santos     │ e-CPF A3         │ ⚠ Expir.  │ 15    │ [Alert] ││
│ │ Pedro Lima       │ e-CPF A3         │ ⚠ Expir.  │ 28    │ [Alert] ││
│ │ Ana Costa        │ e-CPF A1         │ ⚠ Expir.  │ 45    │ [Lembr] ││
│ │ Carlos Souza     │ e-CPF A3         │ ✗ Expir.  │ -10   │ [Bloq.] ││
│ │ Lucia Ferreira   │ e-CNPJ A3        │ ✗ Expir.  │ -30   │ [Bloq.] ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ Grafico de Expiracao (proximos 90 dias):                               │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ Dez/25 │████████ 3                                                 ││
│ │ Jan/26 │████████████ 4                                             ││
│ │ Fev/26 │████████████████ 5                                         ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Verificacoes Realizadas

| Verificacao | Frequencia | Acao em Falha |
|-------------|------------|---------------|
| Validade (expiracao) | Diaria | Alerta/Bloqueio |
| Revogacao (OCSP) | Semanal | Bloqueio imediato |
| Cadeia de certificados | Mensal | Alerta |
| Algoritmo (força) | Mensal | Alerta |

### Fluxos Alternativos

**FA01 - Verificacao Manual**
- **Condicao:** Admin solicita verificacao imediata
- **Acao:** Sistema executa verificacao on-demand

### Excecoes

**EX01 - OCSP Indisponivel**
- **Condicao:** Servico de revogacao offline
- **Acao:** Sistema usa ultimo status conhecido

### Pos-condicoes
- Status atualizado
- Alertas enviados
- Dashboard atualizado

### Regras de Negocio Aplicaveis
- RN-047.4: Monitoramento continuo de certificados

---

## UC05 - Revogar/Remover Certificado

### Descricao
Usuario remove um certificado do sistema ou registra sua revogacao.

### Atores
- Usuario Autenticado
- Administrador

### Pre-condicoes
- Certificado cadastrado
- Permissao para remocao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario acessa certificado | - |
| 2 | Usuario solicita remocao | - |
| 3 | - | Verifica se e certificado padrao |
| 4 | - | Verifica assinaturas pendentes |
| 5 | - | Solicita confirmacao |
| 6 | Usuario confirma remocao | - |
| 7 | - | Remove certificado |
| 8 | - | Registra auditoria |
| 9 | - | Atualiza certificado padrao (se necessario) |

### Interface de Remocao

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Remover Certificado                                                     │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ ⚠ Voce esta prestes a remover o seguinte certificado:                  │
│                                                                         │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ JOAO DA SILVA (e-CPF A3)                                            ││
│ │ CPF: ***.456.789-**                                                 ││
│ │ Emissor: AC VALID RFB v5                                            ││
│ │ Validade: 01/01/2024 - 01/01/2027                                   ││
│ │                                                                     ││
│ │ Status atual: ✓ Valido                                              ││
│ │ E certificado padrao: Sim                                           ││
│ │ Assinaturas realizadas: 1.234                                       ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ Motivo da Remocao:                                                      │
│ [*] Certificado substituido por novo                                   │
│ [ ] Certificado perdido/roubado (comunicar revogacao a AC)             │
│ [ ] Nao uso mais este certificado                                       │
│ [ ] Outro: _______________________                                      │
│                                                                         │
│ ⚠ Atencao:                                                             │
│ • Assinaturas ja realizadas permanecerao validas                       │
│ • Este certificado nao podera mais ser usado para novas assinaturas    │
│ • Se foi perdido/roubado, comunique imediatamente a AC para revogacao  │
│                                                                         │
│ Digite "REMOVER" para confirmar: [__________]                          │
│                                                                         │
│                                      [Cancelar]  [Confirmar Remocao]   │
└─────────────────────────────────────────────────────────────────────────┘
```

### Tipos de Remocao

| Tipo | Descricao | Reversivel |
|------|-----------|------------|
| Remocao simples | Certificado removido do sistema | Sim (recadastro) |
| Revogacao | Certificado revogado na AC | Nao |
| Substituicao | Vinculado a novo certificado | Parcial |

### Validacoes Pre-Remocao

| Validacao | Acao |
|-----------|------|
| E certificado padrao | Solicita selecao de novo padrao |
| Lotes pendentes | Alerta e solicita confirmacao |
| Unico certificado | Avisa que ficara sem certificado |

### Fluxos Alternativos

**FA01 - Revogacao por Perda**
- **Condicao:** Certificado perdido/roubado
- **Acao:** Sistema orienta contato com AC

**FA02 - Substituicao Direta**
- **Condicao:** Novo certificado ja cadastrado
- **Acao:** Sistema vincula e migra automaticamente

### Excecoes

**EX01 - Assinatura em Andamento**
- **Condicao:** Certificado em uso em lote
- **Acao:** Sistema bloqueia remocao

### Pos-condicoes
- Certificado removido/marcado
- Auditoria registrada
- Novo padrao definido (se aplicavel)

### Regras de Negocio Aplicaveis
- RN-047.5: Registro de remocao com motivo

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-047.1 | RF043 | CN01-CN15 |
| UC02 | RN-047.2 | UC01 | CN16-CN25 |
| UC03 | RN-047.3 | UC01 | CN26-CN35 |
| UC04 | RN-047.4 | UC01 | CN36-CN45 |
| UC05 | RN-047.5 | UC01 | CN46-CN55 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
