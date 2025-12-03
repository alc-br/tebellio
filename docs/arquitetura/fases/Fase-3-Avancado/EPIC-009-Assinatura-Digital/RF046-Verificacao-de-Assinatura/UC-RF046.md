# Casos de Uso - RF046

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF046 - Verificacao de Assinatura
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Verificar Assinatura Individual | Sistema valida assinatura de documento |
| UC02 | Verificar Cadeia de Certificados | Sistema valida hierarquia ICP-Brasil |
| UC03 | Verificar Revogacao | Sistema consulta status do certificado |
| UC04 | Gerar Relatorio de Verificacao | Sistema emite laudo de validacao |
| UC05 | Verificacao em Lote | Sistema valida multiplas assinaturas |

---

## UC01 - Verificar Assinatura Individual

### Descricao
Sistema valida a integridade e autenticidade de uma assinatura digital.

### Atores
- Usuario Autenticado
- Sistema (automatico)

### Pre-condicoes
- Documento assinado digitalmente disponivel
- Conexao com servicos de validacao (OCSP/CRL)

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario seleciona documento | - |
| 2 | - | Extrai assinaturas do documento |
| 3 | - | Lista assinaturas encontradas |
| 4 | Usuario solicita verificacao | - |
| 5 | - | Valida integridade (hash) |
| 6 | - | Valida certificado do signatario |
| 7 | - | Verifica cadeia de confianca |
| 8 | - | Consulta status de revogacao |
| 9 | - | Valida carimbo de tempo (se houver) |
| 10 | - | Exibe resultado da verificacao |

### Processo de Verificacao

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Fluxo de Verificacao de Assinatura Digital                              │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  [Documento Assinado]                                                   │
│         │                                                               │
│         v                                                               │
│  ┌─────────────────┐                                                   │
│  │ 1. Extrair      │                                                   │
│  │    Assinatura   │                                                   │
│  └────────┬────────┘                                                   │
│           │                                                             │
│           v                                                             │
│  ┌─────────────────┐     ┌─────────────────┐                          │
│  │ 2. Verificar    │ --> │ Hash Original   │                          │
│  │    Integridade  │     │ vs Hash Atual   │                          │
│  └────────┬────────┘     └─────────────────┘                          │
│           │ OK                                                          │
│           v                                                             │
│  ┌─────────────────┐     ┌─────────────────┐                          │
│  │ 3. Validar      │ --> │ Decodifica com  │                          │
│  │    Assinatura   │     │ Chave Publica   │                          │
│  └────────┬────────┘     └─────────────────┘                          │
│           │ OK                                                          │
│           v                                                             │
│  ┌─────────────────┐     ┌─────────────────┐                          │
│  │ 4. Verificar    │ --> │ Raiz ICP-Brasil │                          │
│  │    Cadeia       │     │ Confiavel?      │                          │
│  └────────┬────────┘     └─────────────────┘                          │
│           │ OK                                                          │
│           v                                                             │
│  ┌─────────────────┐     ┌─────────────────┐                          │
│  │ 5. Consultar    │ --> │ OCSP / CRL      │                          │
│  │    Revogacao    │     │ Nao Revogado?   │                          │
│  └────────┬────────┘     └─────────────────┘                          │
│           │ OK                                                          │
│           v                                                             │
│  ┌─────────────────┐     ┌─────────────────┐                          │
│  │ 6. Validar      │ --> │ Timestamp       │                          │
│  │    Timestamp    │     │ RFC 3161 Valido │                          │
│  └────────┬────────┘     └─────────────────┘                          │
│           │ OK                                                          │
│           v                                                             │
│  [Assinatura Valida]                                                   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Interface de Verificacao

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Verificacao de Assinatura Digital                                       │
├─────────────────────────────────────────────────────────────────────────┤
│ Documento: Escritura_12345.pdf                                          │
│ Tamanho: 2.5 MB | Paginas: 5                                           │
│                                                                         │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ Assinaturas Encontradas: 2                                          ││
│ │─────────────────────────────────────────────────────────────────────││
│ │                                                                     ││
│ │ ✓ Assinatura #1 - VALIDA                                           ││
│ │   ┌───────────────────────────────────────────────────────────────┐││
│ │   │ Signatario: JOAO DA SILVA                                     │││
│ │   │ CPF: ***.456.789-**                                           │││
│ │   │ Certificado: e-CPF A3 (ICP-Brasil)                            │││
│ │   │ Emissor: AC VALID RFB v5                                      │││
│ │   │ Valido de: 01/01/2024 ate 01/01/2027                         │││
│ │   │                                                               │││
│ │   │ Data da Assinatura: 30/11/2025 10:45:32                       │││
│ │   │ Timestamp: Sim (AC Certisign Tempo)                           │││
│ │   │                                                               │││
│ │   │ ✓ Integridade: OK (documento nao alterado)                    │││
│ │   │ ✓ Cadeia: OK (ICP-Brasil raiz confiavel)                      │││
│ │   │ ✓ Revogacao: OK (OCSP consultado)                             │││
│ │   │ ✓ Timestamp: OK (RFC 3161 valido)                             │││
│ │   └───────────────────────────────────────────────────────────────┘││
│ │                                                                     ││
│ │ ✓ Assinatura #2 - VALIDA                                           ││
│ │   ┌───────────────────────────────────────────────────────────────┐││
│ │   │ Signatario: MARIA SANTOS (Tabeliao)                           │││
│ │   │ CPF: ***.789.123-**                                           │││
│ │   │ ...                                                           │││
│ │   └───────────────────────────────────────────────────────────────┘││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ [Verificar Novamente]  [Gerar Relatorio]  [Fechar]                     │
└─────────────────────────────────────────────────────────────────────────┘
```

### Status de Verificacao

| Status | Icone | Significado |
|--------|-------|-------------|
| VALIDA | ✓ | Assinatura integra e confiavel |
| INVALIDA | ✗ | Documento alterado ou assinatura invalida |
| EXPIRADA | ⚠ | Certificado expirou apos assinatura |
| REVOGADA | ⊘ | Certificado foi revogado |
| PARCIAL | ◐ | Algumas verificacoes falharam |
| DESCONHECIDA | ? | Nao foi possivel verificar |

### Fluxos Alternativos

**FA01 - Verificacao Offline**
- **Condicao:** Sem conexao para OCSP/CRL
- **Acao:** Sistema usa CRL em cache ou marca como pendente

**FA02 - Multiplas Assinaturas**
- **Condicao:** Documento com co-assinaturas
- **Acao:** Sistema valida cada uma individualmente

### Excecoes

**EX01 - Documento Alterado**
- **Condicao:** Hash nao confere
- **Acao:** Sistema marca como INVALIDA

**EX02 - Certificado Revogado**
- **Condicao:** OCSP retorna revogado
- **Acao:** Sistema marca como REVOGADA

### Pos-condicoes
- Status de verificacao registrado
- Log de auditoria atualizado

### Regras de Negocio Aplicaveis
- RN-046.1: Verificacao completa obrigatoria

---

## UC02 - Verificar Cadeia de Certificados

### Descricao
Sistema valida toda a hierarquia de certificados ate a raiz ICP-Brasil.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Certificado do signatario disponivel
- Certificados intermediarios acessiveis

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Extrai certificado do signatario |
| 2 | - | Identifica certificado emissor |
| 3 | - | Busca certificados intermediarios |
| 4 | - | Valida cada nivel da cadeia |
| 5 | - | Verifica raiz ICP-Brasil |
| 6 | - | Confirma cadeia completa |

### Hierarquia ICP-Brasil

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Cadeia de Certificados ICP-Brasil                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│              ┌─────────────────────────────────────┐                   │
│              │ AC Raiz ICP-Brasil                  │                   │
│              │ (Root CA - Auto-assinado)           │                   │
│              │ Validade: 30 anos                   │                   │
│              └────────────────┬────────────────────┘                   │
│                               │                                         │
│           ┌───────────────────┼───────────────────┐                    │
│           │                   │                   │                    │
│           v                   v                   v                    │
│  ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐          │
│  │ AC 1o Nivel     │ │ AC 1o Nivel     │ │ AC 1o Nivel     │          │
│  │ (Serpro, CEF,   │ │ (RFB)           │ │ (Presidencia)   │          │
│  │  Certisign...)  │ │                 │ │                 │          │
│  └────────┬────────┘ └────────┬────────┘ └─────────────────┘          │
│           │                   │                                         │
│           v                   v                                         │
│  ┌─────────────────┐ ┌─────────────────┐                               │
│  │ AC 2o Nivel     │ │ AC 2o Nivel     │                               │
│  │ (AC Final)      │ │ (AC Final)      │                               │
│  │ Emite para      │ │ Emite para      │                               │
│  │ usuario final   │ │ usuario final   │                               │
│  └────────┬────────┘ └────────┬────────┘                               │
│           │                   │                                         │
│           v                   v                                         │
│  ┌─────────────────┐ ┌─────────────────┐                               │
│  │ Certificado     │ │ Certificado     │                               │
│  │ Usuario Final   │ │ Usuario Final   │                               │
│  │ (e-CPF, e-CNPJ) │ │ (e-CPF, e-CNPJ) │                               │
│  └─────────────────┘ └─────────────────┘                               │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Validacoes por Nivel

| Nivel | Validacao | Criterio |
|-------|-----------|----------|
| Raiz | Confianca | Esta no trust store |
| AC 1o Nivel | Assinatura | Assinado pela raiz |
| AC 2o Nivel | Assinatura | Assinado por AC 1o nivel |
| Usuario | Assinatura | Assinado por AC 2o nivel |
| Todos | Validade | Dentro do periodo |
| Todos | Revogacao | Nao revogado |
| Todos | Restricoes | KeyUsage correto |

### Interface de Visualizacao da Cadeia

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Cadeia de Certificados                                                  │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ ✓ AC Raiz Brasileira v5                                                │
│ │  Emissor: Auto-assinado                                              │
│ │  Valido: 02/03/2018 - 02/03/2038                                     │
│ │  Thumbprint: 1A2B3C...                                               │
│ │                                                                       │
│ └─✓ AC Secretaria da Receita Federal do Brasil v4                      │
│    │  Emissor: AC Raiz Brasileira v5                                   │
│    │  Valido: 15/06/2019 - 21/06/2029                                  │
│    │  Thumbprint: 4D5E6F...                                            │
│    │                                                                    │
│    └─✓ AC VALID RFB v5                                                 │
│       │  Emissor: AC Secretaria da Receita Federal do Brasil v4       │
│       │  Valido: 10/01/2023 - 10/01/2029                               │
│       │  Thumbprint: 7G8H9I...                                         │
│       │                                                                 │
│       └─✓ JOAO DA SILVA:12345678901                                    │
│            Emissor: AC VALID RFB v5                                    │
│            Valido: 01/01/2024 - 01/01/2027                             │
│            Tipo: e-CPF A3                                              │
│            Status: Valido (OCSP: OK)                                   │
│                                                                         │
│ Resultado: Cadeia VALIDA e CONFIAVEL                                   │
└─────────────────────────────────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Certificado Intermediario Ausente**
- **Condicao:** AIA (Authority Info Access) disponivel
- **Acao:** Sistema baixa certificado faltante

### Excecoes

**EX01 - Cadeia Incompleta**
- **Condicao:** Certificado intermediario nao encontrado
- **Acao:** Sistema marca cadeia como invalida

**EX02 - Raiz Desconhecida**
- **Condicao:** Raiz nao esta no trust store
- **Acao:** Sistema rejeita como nao confiavel

### Pos-condicoes
- Cadeia validada
- Status registrado

### Regras de Negocio Aplicaveis
- RN-046.2: Validacao de cadeia ICP-Brasil

---

## UC03 - Verificar Revogacao

### Descricao
Sistema consulta status de revogacao do certificado via OCSP ou CRL.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Certificado identificado
- Endpoints OCSP/CRL disponiveis

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Extrai URLs de revogacao do certificado |
| 2 | - | Tenta consulta OCSP (preferencial) |
| 3 | - | Se OCSP falhar, consulta CRL |
| 4 | - | Valida resposta |
| 5 | - | Retorna status de revogacao |

### Metodos de Verificacao

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Verificacao de Revogacao                                                │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ OCSP (Online Certificate Status Protocol)                       │   │
│  │─────────────────────────────────────────────────────────────────│   │
│  │ Vantagens:                                                      │   │
│  │ • Resposta em tempo real                                        │   │
│  │ • Menos bandwidth                                               │   │
│  │ • Status especifico do certificado                              │   │
│  │                                                                  │   │
│  │ [Cliente] ──── Request ────> [OCSP Responder]                   │   │
│  │           <─── Response ────                                    │   │
│  │           (good/revoked/unknown)                                │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ CRL (Certificate Revocation List)                                │   │
│  │─────────────────────────────────────────────────────────────────│   │
│  │ Vantagens:                                                      │   │
│  │ • Pode ser cacheada                                             │   │
│  │ • Funciona offline (com cache)                                  │   │
│  │ • Padrao amplamente suportado                                   │   │
│  │                                                                  │   │
│  │ [Cliente] ──── Download ────> [CRL Distribution Point]         │   │
│  │           <─── CRL File ────                                    │   │
│  │           (lista de serial numbers revogados)                   │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estados de Revogacao

| Status | OCSP | CRL | Significado |
|--------|------|-----|-------------|
| Good | good | Nao listado | Certificado valido |
| Revoked | revoked | Listado | Certificado revogado |
| Unknown | unknown | - | Status desconhecido |
| Expired | - | - | CRL expirada |

### Motivos de Revogacao

| Codigo | Motivo | Impacto |
|--------|--------|---------|
| keyCompromise | Chave comprometida | Critico |
| cACompromise | CA comprometida | Critico |
| affiliationChanged | Dados alterados | Medio |
| superseded | Substituido | Baixo |
| cessationOfOperation | Fim das operacoes | Medio |
| certificateHold | Suspensao temporaria | Medio |

### Fluxos Alternativos

**FA01 - OCSP Stapling**
- **Condicao:** Resposta OCSP anexada ao certificado
- **Acao:** Sistema usa resposta stapled

**FA02 - CRL Cacheada**
- **Condicao:** CRL em cache ainda valida
- **Acao:** Sistema usa CRL local

### Excecoes

**EX01 - OCSP Timeout**
- **Condicao:** Responder nao responde
- **Acao:** Sistema tenta CRL

**EX02 - Servicos Indisponiveis**
- **Condicao:** OCSP e CRL falharam
- **Acao:** Sistema retorna status "desconhecido"

### Pos-condicoes
- Status de revogacao determinado
- Cache atualizado

### Regras de Negocio Aplicaveis
- RN-046.3: Consulta de revogacao obrigatoria

---

## UC04 - Gerar Relatorio de Verificacao

### Descricao
Sistema emite laudo formal de validacao da assinatura digital.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Verificacao concluida
- Permissao para gerar relatorio

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario solicita relatorio | - |
| 2 | - | Coleta dados da verificacao |
| 3 | - | Formata relatorio |
| 4 | - | Gera PDF com laudo |
| 5 | - | Assina relatorio (opcional) |
| 6 | - | Disponibiliza para download |

### Modelo de Relatorio

```
┌─────────────────────────────────────────────────────────────────────────┐
│                 LAUDO DE VERIFICACAO DE ASSINATURA DIGITAL              │
│                                                                         │
│ ═══════════════════════════════════════════════════════════════════════│
│                                                                         │
│ IDENTIFICACAO DO DOCUMENTO                                              │
│ ───────────────────────────────────────────────────────────────────────│
│ Nome do Arquivo: Escritura_12345.pdf                                   │
│ Hash SHA-256: 7f8a9b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4...   │
│ Tamanho: 2.567.890 bytes                                                │
│ Data da Verificacao: 30/11/2025 10:45:32 BRT                           │
│                                                                         │
│ RESULTADO DA VERIFICACAO                                                │
│ ───────────────────────────────────────────────────────────────────────│
│                                                                         │
│ Status Geral: ✓ ASSINATURA VALIDA                                      │
│                                                                         │
│ ASSINATURA #1                                                           │
│ ───────────────────────────────────────────────────────────────────────│
│ Signatario: JOAO DA SILVA                                              │
│ CPF: ***.456.789-**                                                    │
│ Tipo de Certificado: e-CPF A3                                          │
│ Autoridade Certificadora: AC VALID RFB v5                              │
│ Numero de Serie: 1A2B3C4D5E6F                                          │
│ Validade do Certificado: 01/01/2024 a 01/01/2027                       │
│                                                                         │
│ Data/Hora da Assinatura: 30/11/2025 10:30:15 BRT                       │
│ Carimbo de Tempo: Sim (AC Certisign Tempo)                             │
│                                                                         │
│ Verificacoes Realizadas:                                                │
│ ✓ Integridade do documento (hash confere)                              │
│ ✓ Assinatura criptografica valida                                      │
│ ✓ Cadeia de certificados confiavel (ICP-Brasil)                        │
│ ✓ Certificado nao revogado (OCSP consultado)                           │
│ ✓ Carimbo de tempo valido (RFC 3161)                                   │
│                                                                         │
│ OBSERVACOES                                                             │
│ ───────────────────────────────────────────────────────────────────────│
│ Este laudo atesta que na data e hora indicadas, o documento foi        │
│ verificado e a(s) assinatura(s) digital(is) foram consideradas         │
│ VALIDAS conforme as normas da ICP-Brasil.                              │
│                                                                         │
│ ═══════════════════════════════════════════════════════════════════════│
│ Verificacao realizada por: Sistema GED Notarial v3.0                   │
│ ID da Verificacao: VER-2025-11-30-ABC123                               │
│ ═══════════════════════════════════════════════════════════════════════│
└─────────────────────────────────────────────────────────────────────────┘
```

### Formatos de Exportacao

| Formato | Uso | Assinado |
|---------|-----|----------|
| PDF | Laudo formal | Opcional |
| XML | Integracao sistemas | Nao |
| JSON | API/Sistemas | Nao |
| HTML | Visualizacao web | Nao |

### Fluxos Alternativos

**FA01 - Relatorio Assinado**
- **Condicao:** Usuario solicita laudo assinado
- **Acao:** Sistema assina PDF do laudo

### Excecoes

**EX01 - Verificacao Incompleta**
- **Condicao:** Algumas verificacoes falharam
- **Acao:** Sistema inclui ressalvas no laudo

### Pos-condicoes
- Relatorio gerado
- Log de geracao registrado

### Regras de Negocio Aplicaveis
- RN-046.4: Formato padrao de laudo

---

## UC05 - Verificacao em Lote

### Descricao
Sistema valida assinaturas de multiplos documentos simultaneamente.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Multiplos documentos selecionados
- Todos com assinaturas digitais

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario seleciona documentos | - |
| 2 | Usuario solicita verificacao em lote | - |
| 3 | - | Processa documentos em paralelo |
| 4 | - | Exibe progresso |
| 5 | - | Consolida resultados |
| 6 | - | Apresenta resumo |
| 7 | Usuario exporta relatorio | - |

### Interface de Verificacao em Lote

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Verificacao em Lote                                                     │
├─────────────────────────────────────────────────────────────────────────┤
│ Documentos: 150 | Verificados: 150 | Tempo: 00:02:35                   │
│                                                                         │
│ Progresso:                                                              │
│ ████████████████████████████████████████████████████████████████ 100%  │
│                                                                         │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ Resumo                                                              ││
│ │─────────────────────────────────────────────────────────────────────││
│ │ ✓ Validas:          142 (94.7%)                                    ││
│ │ ⚠ Com Ressalvas:    5   (3.3%)                                     ││
│ │ ✗ Invalidas:        3   (2.0%)                                     ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ Detalhes das Falhas:                                                    │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ Documento           │ Problema                   │ Acao Sugerida   ││
│ │─────────────────────│────────────────────────────│─────────────────││
│ │ Escritura_456.pdf   │ Documento alterado         │ Reassinar       ││
│ │ Procuracao_789.pdf  │ Certificado revogado       │ Nova assinatura ││
│ │ Certidao_012.pdf    │ Timestamp invalido         │ Verificar TSA   ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ [Exportar Detalhado]  [Exportar Resumo]  [Fechar]                      │
└─────────────────────────────────────────────────────────────────────────┘
```

### Performance de Verificacao

| Metrica | Valor |
|---------|-------|
| Docs por segundo | ~10-20 |
| Paralelismo | 4-8 threads |
| Timeout por doc | 30s |
| Cache OCSP | 5 min |

### Fluxos Alternativos

**FA01 - Exportar Somente Falhas**
- **Condicao:** Usuario quer apenas problemas
- **Acao:** Sistema filtra relatorio

### Excecoes

**EX01 - Limite de Documentos**
- **Condicao:** > 500 documentos
- **Acao:** Sistema processa em batches

### Pos-condicoes
- Todos documentos verificados
- Relatorio consolidado disponivel

### Regras de Negocio Aplicaveis
- RN-046.5: Verificacao paralela otimizada

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-046.1 | RF043 | CN01-CN15 |
| UC02 | RN-046.2 | UC01 | CN16-CN25 |
| UC03 | RN-046.3 | UC02 | CN26-CN35 |
| UC04 | RN-046.4 | UC01, UC02, UC03 | CN36-CN45 |
| UC05 | RN-046.5 | UC01 | CN46-CN55 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
