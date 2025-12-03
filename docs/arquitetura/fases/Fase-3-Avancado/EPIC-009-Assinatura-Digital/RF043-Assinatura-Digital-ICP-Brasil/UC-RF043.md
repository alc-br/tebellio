# Casos de Uso - RF043

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF043 - Assinatura Digital ICP-Brasil
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Assinar Documento com Certificado | Usuario assina documento digitalmente |
| UC02 | Selecionar Certificado | Usuario escolhe certificado para assinatura |
| UC03 | Validar Assinatura ICP-Brasil | Sistema verifica assinatura digital |
| UC04 | Carimbo de Tempo | Sistema adiciona timestamp certificado |
| UC05 | Co-assinatura de Documento | Multiplos signatarios assinam |

---

## UC01 - Assinar Documento com Certificado

### Descricao
Usuario assina documento digitalmente com certificado ICP-Brasil.

### Atores
- Tabeliao/Escrevente

### Pre-condicoes
- Documento pronto para assinatura
- Certificado ICP-Brasil valido
- Token/Smart Card conectado

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario acessa documento | - |
| 2 | Clica em "Assinar Digitalmente" | - |
| 3 | - | Detecta certificados disponiveis |
| 4 | Usuario seleciona certificado | - |
| 5 | Usuario insere PIN do token | - |
| 6 | - | Calcula hash do documento |
| 7 | - | Envia hash para assinatura |
| 8 | Token assina o hash | - |
| 9 | - | Recebe assinatura |
| 10 | - | Embute assinatura no documento |
| 11 | - | Adiciona carimbo de tempo |
| 12 | - | Confirma assinatura |

### Processo de Assinatura Digital

```
┌─────────────────────────────────────────────────────────────┐
│ Assinatura Digital ICP-Brasil                               │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  [Documento PDF]                                            │
│        │                                                    │
│        v                                                    │
│  ┌─────────────────┐                                       │
│  │ Calcula Hash    │ SHA-256                               │
│  │ do Documento    │                                       │
│  └────────┬────────┘                                       │
│           │                                                 │
│           v                                                 │
│  ┌─────────────────┐    ┌─────────────────┐                │
│  │ Envia Hash para │───>│ Token/SmartCard │                │
│  │ Assinatura      │    │ (Chave Privada) │                │
│  └─────────────────┘    └────────┬────────┘                │
│                                  │                          │
│                                  v                          │
│                         [Assinatura Digital]                │
│                                  │                          │
│                                  v                          │
│  ┌─────────────────────────────────────────┐               │
│  │ PDF + Assinatura + Carimbo de Tempo     │               │
│  └─────────────────────────────────────────┘               │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Interface de Assinatura

```
┌─────────────────────────────────────────────────────────────┐
│ Assinar Documento Digitalmente                              │
├─────────────────────────────────────────────────────────────┤
│ Documento: Termo de Abertura - Livro A-001                 │
│                                                             │
│ ┌─────────────────────────────────────────────────────────┐│
│ │                                                         ││
│ │              [PREVIEW DO DOCUMENTO]                     ││
│ │                                                         ││
│ └─────────────────────────────────────────────────────────┘│
│                                                             │
│ Certificado Selecionado:                                   │
│ ┌─────────────────────────────────────────────────────────┐│
│ │ 👤 JOAO DA SILVA SANTOS                                 ││
│ │ 📋 CPF: 123.456.789-00                                  ││
│ │ 🏢 Cartorio XYZ                                         ││
│ │ 📅 Valido ate: 15/06/2026                              ││
│ │ 🔐 Certificado A3 - Token SafeNet                      ││
│ └─────────────────────────────────────────────────────────┘│
│                                                             │
│ PIN do Token: [********]                                   │
│                                                             │
│ [x] Adicionar carimbo de tempo                             │
│ [ ] Adicionar razao da assinatura                          │
│                                                             │
│ [Cancelar]                              [Assinar]          │
└─────────────────────────────────────────────────────────────┘
```

### Tipos de Certificado Suportados

| Tipo | Midia | Uso |
|------|-------|-----|
| A1 | Software | Assinaturas simples |
| A3 | Token USB | Assinaturas oficiais |
| A3 | Smart Card | Assinaturas oficiais |
| A4 | HSM | Servidor/Automacao |

### Padroes de Assinatura

| Padrao | Descricao | Uso |
|--------|-----------|-----|
| CAdES | CMS Advanced Electronic Signatures | Arquivos binarios |
| PAdES | PDF Advanced Electronic Signatures | PDFs |
| XAdES | XML Advanced Electronic Signatures | XMLs |

### Fluxos Alternativos

**FA01 - Assinatura em Nuvem**
- **Condicao:** Certificado em HSM cloud
- **Acao:** Sistema conecta ao PSC

**FA02 - Assinatura com Razao**
- **Condicao:** Usuario quer adicionar motivo
- **Acao:** Sistema inclui razao na assinatura

### Excecoes

**EX01 - PIN Incorreto**
- **Condicao:** Usuario errou PIN
- **Acao:** Sistema permite nova tentativa (max 3)

**EX02 - Certificado Expirado**
- **Condicao:** Data atual > validade
- **Acao:** Sistema bloqueia assinatura

### Pos-condicoes
- Documento assinado digitalmente
- Carimbo de tempo aplicado
- Log de assinatura registrado

### Regras de Negocio Aplicaveis
- RN-043.1: Assinatura ICP-Brasil obrigatoria

---

## UC02 - Selecionar Certificado

### Descricao
Usuario escolhe qual certificado usar para assinatura.

### Atores
- Tabeliao/Escrevente

### Pre-condicoes
- Certificados disponiveis
- Driver/middleware instalado

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario inicia assinatura | - |
| 2 | - | Detecta tokens/smartcards |
| 3 | - | Lista certificados validos |
| 4 | - | Exibe informacoes de cada um |
| 5 | Usuario seleciona certificado | - |
| 6 | - | Valida certificado |
| 7 | - | Prossegue para assinatura |

### Deteccao de Certificados

```
┌─────────────────────────────────────────────────────────────┐
│ Selecionar Certificado                                      │
├─────────────────────────────────────────────────────────────┤
│ Certificados Detectados:                                    │
│                                                             │
│ ┌─────────────────────────────────────────────────────────┐│
│ │ (●) Token SafeNet - Slot 1                              ││
│ │     👤 JOAO DA SILVA SANTOS                             ││
│ │     🏛️ AC: VALID Certificadora                          ││
│ │     📅 Valido: 15/06/2024 - 15/06/2026                 ││
│ │     ✓ Certificado A3 - ICP-Brasil                       ││
│ └─────────────────────────────────────────────────────────┘│
│                                                             │
│ ┌─────────────────────────────────────────────────────────┐│
│ │ ( ) Repositorio Windows                                 ││
│ │     👤 JOAO SILVA (e-CPF)                               ││
│ │     🏛️ AC: SERASA ACP                                   ││
│ │     📅 Valido: 01/01/2024 - 01/01/2025                 ││
│ │     ⚠ Certificado A1 - Uso pessoal                     ││
│ └─────────────────────────────────────────────────────────┘│
│                                                             │
│ [Atualizar Lista]                          [Selecionar]    │
└─────────────────────────────────────────────────────────────┘
```

### Providers Suportados

| Provider | Tipo | Descricao |
|----------|------|-----------|
| PKCS#11 | Token/SmartCard | Padrao industria |
| CryptoAPI | Windows | Certificados locais |
| Keychain | macOS | Certificados Mac |
| PSC | Cloud | Prestadores ICP-Brasil |

### Validacoes do Certificado

| Validacao | Descricao |
|-----------|-----------|
| Validade | Dentro do periodo |
| Cadeia | CA ICP-Brasil |
| Revogacao | Nao revogado |
| Uso | Permite assinatura |
| Titular | Compativel com usuario |

### Fluxos Alternativos

**FA01 - Certificado Nao Detectado**
- **Condicao:** Token nao conectado
- **Acao:** Sistema orienta usuario

**FA02 - Multiplos Certificados**
- **Condicao:** Varios certificados validos
- **Acao:** Sistema permite escolha

### Excecoes

**EX01 - Driver Nao Instalado**
- **Condicao:** Middleware ausente
- **Acao:** Sistema fornece link de download

### Pos-condicoes
- Certificado selecionado
- Pronto para assinatura

### Regras de Negocio Aplicaveis
- RN-043.2: Selecao de certificado

---

## UC03 - Validar Assinatura ICP-Brasil

### Descricao
Sistema verifica validade de assinatura digital ICP-Brasil.

### Atores
- Sistema (automatico)
- Usuario (consulta)

### Pre-condicoes
- Documento assinado digitalmente

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario solicita validacao | - |
| 2 | - | Extrai assinatura do documento |
| 3 | - | Extrai certificado do signatario |
| 4 | - | Verifica cadeia ICP-Brasil |
| 5 | - | Verifica revogacao (CRL/OCSP) |
| 6 | - | Recalcula hash do documento |
| 7 | - | Verifica assinatura com chave publica |
| 8 | - | Verifica carimbo de tempo |
| 9 | - | Exibe resultado da validacao |

### Resultado da Validacao

```
┌─────────────────────────────────────────────────────────────┐
│ Validacao de Assinatura Digital                             │
├─────────────────────────────────────────────────────────────┤
│ Documento: Termo_Abertura_A001.pdf                         │
│ Status: ✓ ASSINATURA VALIDA                                │
│                                                             │
│ Detalhes da Assinatura:                                    │
│ ┌─────────────────────────────────────────────────────────┐│
│ │ Signatario: JOAO DA SILVA SANTOS                        ││
│ │ CPF: 123.456.789-00                                     ││
│ │ Certificado: A3 - ICP-Brasil                            ││
│ │ AC Emissora: AC VALID                                   ││
│ │ AC Raiz: AC Raiz ICP-Brasil                             ││
│ │                                                         ││
│ │ Data da Assinatura: 15/01/2024 14:30:00                ││
│ │ Carimbo de Tempo: ✓ Validado (TSA: VALID TSA)          ││
│ │                                                         ││
│ │ Verificacoes:                                           ││
│ │ ✓ Integridade do documento                             ││
│ │ ✓ Assinatura matematicamente valida                    ││
│ │ ✓ Certificado dentro da validade                       ││
│ │ ✓ Certificado nao revogado                             ││
│ │ ✓ Cadeia ICP-Brasil valida                             ││
│ │ ✓ Carimbo de tempo valido                              ││
│ └─────────────────────────────────────────────────────────┘│
│                                                             │
│ [Exportar Relatorio]                              [Fechar] │
└─────────────────────────────────────────────────────────────┘
```

### Validacoes Realizadas

| Validacao | Descricao | Resultado |
|-----------|-----------|-----------|
| Integridade | Hash confere | Valido/Invalido |
| Matematica | Assinatura confere | Valido/Invalido |
| Certificado | Dentro da validade | Valido/Expirado |
| Revogacao | Nao em CRL/OCSP | Valido/Revogado |
| Cadeia | Raiz ICP-Brasil | Valido/Invalido |
| Timestamp | Carimbo valido | Valido/Invalido |

### Fluxos Alternativos

**FA01 - Assinatura Antiga**
- **Condicao:** Certificado expirou apos assinatura
- **Acao:** Sistema valida com timestamp

### Excecoes

**EX01 - Documento Alterado**
- **Condicao:** Hash nao confere
- **Acao:** Sistema indica adulteracao

**EX02 - Certificado Revogado**
- **Condicao:** Na CRL apos assinatura
- **Acao:** Sistema indica problema

### Pos-condicoes
- Validacao concluida
- Resultado exibido/armazenado

### Regras de Negocio Aplicaveis
- RN-043.3: Validacao de assinatura

---

## UC04 - Carimbo de Tempo

### Descricao
Sistema adiciona carimbo de tempo certificado a assinatura.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Documento sendo assinado
- TSA (Time Stamp Authority) configurada

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Calcula hash da assinatura |
| 2 | - | Envia requisicao a TSA |
| 3 | TSA retorna timestamp assinado | - |
| 4 | - | Valida resposta da TSA |
| 5 | - | Embute timestamp na assinatura |

### Processo de Carimbo de Tempo

```
┌─────────────────────────────────────────────────────────────┐
│ Carimbo de Tempo (RFC 3161)                                 │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  [Assinatura] ──────────────────────────────────────────   │
│       │                                                     │
│       v                                                     │
│  ┌─────────────────┐                                       │
│  │ Hash SHA-256    │                                       │
│  └────────┬────────┘                                       │
│           │                                                 │
│           v                                                 │
│  ┌─────────────────┐         ┌─────────────────┐          │
│  │ TimeStampReq    │────────>│ TSA ICP-Brasil  │          │
│  │ (hash)          │         │                 │          │
│  └─────────────────┘         └────────┬────────┘          │
│                                       │                    │
│                                       v                    │
│                              [TimeStampResp]               │
│                              (timestamp assinado)          │
│                                       │                    │
│                                       v                    │
│  ┌────────────────────────────────────────────────┐       │
│  │ Assinatura + Carimbo de Tempo                  │       │
│  └────────────────────────────────────────────────┘       │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### TSAs ICP-Brasil Homologadas

| TSA | Entidade |
|-----|----------|
| TSA VALID | VALID Certificadora |
| TSA SERASA | Serasa Experian |
| TSA CERTISIGN | Certisign |
| TSA SOLUTI | Soluti |

### Fluxos Alternativos

**FA01 - TSA Indisponivel**
- **Condicao:** Primeira TSA offline
- **Acao:** Sistema tenta TSA secundaria

### Excecoes

**EX01 - Todas TSAs Offline**
- **Condicao:** Nenhuma TSA disponivel
- **Acao:** Sistema permite assinar sem timestamp (com aviso)

### Pos-condicoes
- Carimbo de tempo adicionado
- Prova de existencia garantida

### Regras de Negocio Aplicaveis
- RN-043.4: Carimbo de tempo obrigatorio

---

## UC05 - Co-assinatura de Documento

### Descricao
Multiplos signatarios assinam o mesmo documento.

### Atores
- Multiplos Tabelia/Escreventes

### Pre-condicoes
- Documento requer multiplas assinaturas
- Todos signatarios com certificado valido

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Primeiro signatario assina | - |
| 2 | - | Adiciona primeira assinatura |
| 3 | - | Disponibiliza para proximo |
| 4 | Segundo signatario acessa | - |
| 5 | - | Exibe assinatura existente |
| 6 | Segundo signatario assina | - |
| 7 | - | Adiciona segunda assinatura |
| 8 | - | Repete para demais signatarios |
| 9 | - | Finaliza documento |

### Tipos de Co-assinatura

| Tipo | Descricao |
|------|-----------|
| Paralela | Todos assinam independentemente |
| Serial | Ordem especifica de assinaturas |
| Contra-assinatura | Assinatura sobre assinatura |

### Documento com Multiplas Assinaturas

```
┌─────────────────────────────────────────────────────────────┐
│ Assinaturas do Documento                                    │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│ Assinatura 1 de 3:                                         │
│ ✓ JOAO DA SILVA - Tabeliao                                 │
│   Assinado em: 15/01/2024 14:30                            │
│   Certificado: A3 ICP-Brasil (AC VALID)                    │
│                                                             │
│ Assinatura 2 de 3:                                         │
│ ✓ MARIA SANTOS - Escrevente                                │
│   Assinado em: 15/01/2024 14:35                            │
│   Certificado: A3 ICP-Brasil (AC SERASA)                   │
│                                                             │
│ Assinatura 3 de 3:                                         │
│ ⏳ PEDRO OLIVEIRA - Substituto                              │
│   Aguardando assinatura                                    │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Assinatura Remota**
- **Condicao:** Signatario em outro local
- **Acao:** Sistema envia link para assinatura

### Excecoes

**EX01 - Signatario Indisponivel**
- **Condicao:** Signatario nao pode assinar
- **Acao:** Sistema permite substituto autorizado

### Pos-condicoes
- Todas assinaturas coletadas
- Documento finalizado

### Regras de Negocio Aplicaveis
- RN-043.5: Co-assinatura permitida

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-043.1 | RF047 | CN01-CN18 |
| UC02 | RN-043.2 | UC01 | CN19-CN28 |
| UC03 | RN-043.3 | UC01 | CN29-CN42 |
| UC04 | RN-043.4 | UC01 | CN43-CN52 |
| UC05 | RN-043.5 | UC01 | CN53-CN65 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
