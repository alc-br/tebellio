# Casos de Uso - RF042

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF042 - Criptografia em Transito
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Estabelecer Conexao TLS | Sistema inicia comunicacao segura |
| UC02 | Validar Certificado SSL | Sistema verifica certificado do servidor |
| UC03 | Configurar Politica TLS | Admin define versoes e cifras permitidas |
| UC04 | Monitorar Conexoes Seguras | Sistema monitora seguranca das conexoes |

---

## UC01 - Estabelecer Conexao TLS

### Descricao
Sistema estabelece comunicacao segura via TLS entre cliente e servidor.

### Atores
- Cliente (navegador/aplicacao)
- Servidor (API/Web)

### Pre-condicoes
- Certificado SSL valido instalado
- TLS habilitado no servidor

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Cliente inicia conexao HTTPS | - |
| 2 | - | Servidor apresenta certificado |
| 3 | Cliente valida certificado | - |
| 4 | - | Negociam versao TLS |
| 5 | - | Negociam cipher suite |
| 6 | - | Realizam key exchange |
| 7 | - | Estabelecem sessao segura |
| 8 | - | Comunicacao encriptada inicia |

### Handshake TLS 1.3

```
┌──────────────┐                          ┌──────────────┐
│   Cliente    │                          │   Servidor   │
└──────┬───────┘                          └──────┬───────┘
       │                                         │
       │────── ClientHello ─────────────────────>│
       │       (TLS version, cipher suites,      │
       │        key share)                       │
       │                                         │
       │<───── ServerHello ──────────────────────│
       │       (chosen cipher, key share,        │
       │        certificate, verify)             │
       │                                         │
       │────── Finished ────────────────────────>│
       │       (encrypted)                       │
       │                                         │
       │<───── Finished ─────────────────────────│
       │       (encrypted)                       │
       │                                         │
       │<═════ Application Data ════════════════>│
       │       (encrypted)                       │
```

### Versoes TLS Suportadas

| Versao | Status | Uso |
|--------|--------|-----|
| TLS 1.3 | Recomendado | Padrao |
| TLS 1.2 | Permitido | Legado |
| TLS 1.1 | Bloqueado | Inseguro |
| TLS 1.0 | Bloqueado | Inseguro |
| SSL 3.0 | Bloqueado | Inseguro |

### Cipher Suites Permitidas

| Cipher Suite | Seguranca |
|--------------|-----------|
| TLS_AES_256_GCM_SHA384 | Alta |
| TLS_CHACHA20_POLY1305_SHA256 | Alta |
| TLS_AES_128_GCM_SHA256 | Alta |
| ECDHE-RSA-AES256-GCM-SHA384 | Alta (TLS 1.2) |

### Fluxos Alternativos

**FA01 - Fallback TLS 1.2**
- **Condicao:** Cliente nao suporta TLS 1.3
- **Acao:** Sistema aceita TLS 1.2

### Excecoes

**EX01 - Versao TLS Insegura**
- **Condicao:** Cliente oferece apenas TLS 1.1 ou inferior
- **Acao:** Sistema rejeita conexao

**EX02 - Cipher Fraca**
- **Condicao:** Nenhuma cipher segura em comum
- **Acao:** Sistema rejeita conexao

### Pos-condicoes
- Conexao TLS estabelecida
- Comunicacao criptografada

### Regras de Negocio Aplicaveis
- RN-042.1: TLS 1.2+ obrigatorio

---

## UC02 - Validar Certificado SSL

### Descricao
Sistema valida certificado SSL apresentado pelo servidor.

### Atores
- Cliente (navegador/aplicacao)

### Pre-condicoes
- Servidor apresentou certificado

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Recebe certificado do servidor |
| 2 | - | Verifica cadeia de certificados |
| 3 | - | Valida assinatura da CA |
| 4 | - | Verifica data de validade |
| 5 | - | Verifica se nao esta revogado |
| 6 | - | Verifica nome do dominio |
| 7 | - | Aceita ou rejeita certificado |

### Validacoes do Certificado

| Validacao | Descricao | Falha |
|-----------|-----------|-------|
| Cadeia | CA raiz confiavel | Rejeita |
| Validade | Nao expirado | Rejeita |
| Revogacao | Nao em CRL/OCSP | Rejeita |
| Dominio | CN ou SAN confere | Rejeita |
| Algoritmo | RSA 2048+ ou ECDSA | Alerta |

### Verificacao de Revogacao

```
┌─────────────────────────────────────────────────────────────┐
│ Verificacao de Revogacao                                    │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  [Certificado] ──────────────────────────────────────────  │
│        │                                                    │
│        ├───────> [CRL Check]                               │
│        │         Certificate Revocation List               │
│        │                                                    │
│        └───────> [OCSP Check]                              │
│                  Online Certificate Status Protocol         │
│                                                             │
│  Resultado: Valido / Revogado / Desconhecido               │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Certificate Authorities Confiaveis

| CA | Tipo |
|----|------|
| ICP-Brasil (raiz) | Governamental |
| Let's Encrypt | Gratuita |
| DigiCert | Comercial |
| GlobalSign | Comercial |
| Comodo | Comercial |

### Fluxos Alternativos

**FA01 - OCSP Stapling**
- **Condicao:** Servidor envia OCSP response
- **Acao:** Cliente usa response anexada

### Excecoes

**EX01 - Certificado Expirado**
- **Condicao:** Data atual > validade
- **Acao:** Conexao rejeitada

**EX02 - CA Nao Confiavel**
- **Condicao:** CA raiz desconhecida
- **Acao:** Conexao rejeitada

### Pos-condicoes
- Certificado validado
- Conexao segura estabelecida

### Regras de Negocio Aplicaveis
- RN-042.2: Validacao de certificados

---

## UC03 - Configurar Politica TLS

### Descricao
Administrador define politica de seguranca para conexoes TLS.

### Atores
- Administrador de Seguranca

### Pre-condicoes
- Acesso as configuracoes de seguranca

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Admin acessa "Seguranca > TLS" | - |
| 2 | - | Exibe configuracao atual |
| 3 | Admin seleciona versoes permitidas | - |
| 4 | Admin seleciona cipher suites | - |
| 5 | Admin configura HSTS | - |
| 6 | Admin salva | - |
| 7 | - | Valida e aplica configuracao |
| 8 | - | Reinicia servicos se necessario |

### Interface de Configuracao

```
┌─────────────────────────────────────────────────────────────┐
│ Politica de Seguranca TLS                                   │
├─────────────────────────────────────────────────────────────┤
│ Versoes TLS Permitidas:                                     │
│ [x] TLS 1.3 (Recomendado)                                  │
│ [x] TLS 1.2                                                 │
│ [ ] TLS 1.1 (Inseguro - Nao recomendado)                   │
│ [ ] TLS 1.0 (Inseguro - Nao recomendado)                   │
│                                                             │
│ Cipher Suites (TLS 1.3):                                   │
│ [x] TLS_AES_256_GCM_SHA384                                 │
│ [x] TLS_CHACHA20_POLY1305_SHA256                           │
│ [x] TLS_AES_128_GCM_SHA256                                 │
│                                                             │
│ Cipher Suites (TLS 1.2):                                   │
│ [x] ECDHE-RSA-AES256-GCM-SHA384                            │
│ [x] ECDHE-RSA-AES128-GCM-SHA256                            │
│ [ ] DHE-RSA-AES256-GCM-SHA384                              │
│                                                             │
│ HSTS (HTTP Strict Transport Security):                     │
│ [x] Habilitado                                             │
│ Max-Age: [31536000] segundos (1 ano)                       │
│ [x] Incluir Subdominios                                    │
│ [x] Preload                                                 │
│                                                             │
│ [Testar Configuracao]                      [Salvar]        │
└─────────────────────────────────────────────────────────────┘
```

### Headers de Seguranca

| Header | Valor | Proposito |
|--------|-------|-----------|
| Strict-Transport-Security | max-age=31536000; includeSubDomains | Forca HTTPS |
| X-Content-Type-Options | nosniff | Previne MIME sniffing |
| X-Frame-Options | DENY | Previne clickjacking |
| X-XSS-Protection | 1; mode=block | Filtro XSS |
| Content-Security-Policy | ... | Politica de conteudo |

### Teste de Configuracao

```
┌─────────────────────────────────────────────────────────────┐
│ Resultado do Teste TLS                                      │
├─────────────────────────────────────────────────────────────┤
│ Dominio: ged.cartorio.com.br                               │
│                                                             │
│ ✓ TLS 1.3 suportado                                        │
│ ✓ TLS 1.2 suportado                                        │
│ ✓ TLS 1.1 bloqueado                                        │
│ ✓ Cipher suites seguras                                    │
│ ✓ Certificado valido (expira em 89 dias)                   │
│ ✓ HSTS habilitado                                          │
│ ✓ OCSP Stapling ativo                                      │
│                                                             │
│ Nota SSL Labs: A+                                          │
└─────────────────────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Perfil Pre-definido**
- **Condicao:** Admin quer config rapida
- **Acao:** Sistema oferece perfis (Moderno, Intermediario)

### Excecoes

**EX01 - Configuracao Insegura**
- **Condicao:** Admin tenta habilitar TLS 1.0
- **Acao:** Sistema alerta e requer confirmacao

### Pos-condicoes
- Politica TLS aplicada
- Servicos reiniciados

### Regras de Negocio Aplicaveis
- RN-042.3: Politica TLS configuravel

---

## UC04 - Monitorar Conexoes Seguras

### Descricao
Sistema monitora seguranca das conexoes em tempo real.

### Atores
- Sistema (automatico)
- Administrador (consulta)

### Pre-condicoes
- TLS configurado
- Monitoramento habilitado

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Monitora conexoes TLS |
| 2 | - | Coleta metricas de seguranca |
| 3 | - | Detecta anomalias |
| 4 | - | Gera alertas se necessario |
| 5 | Admin acessa dashboard | - |
| 6 | - | Exibe metricas e alertas |

### Dashboard de Monitoramento

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Monitor de Seguranca TLS                                                │
├─────────────────────────────────────────────────────────────────────────┤
│ Conexoes Ativas: 1.234        │  TLS 1.3: 89%  │  TLS 1.2: 11%         │
├─────────────────────────────────────────────────────────────────────────┤
│ Ultimas 24h:                                                            │
│ • Conexoes totais: 45.678                                              │
│ • Conexoes rejeitadas: 23 (0.05%)                                      │
│ • Tentativas TLS 1.0/1.1: 12                                           │
│ • Cipher fraca rejeitada: 8                                            │
│                                                                         │
│ Alertas Recentes:                                                       │
│ ⚠ 14:30 - Cliente tentou TLS 1.0 (IP: 201.x.x.x)                      │
│ ⚠ 10:15 - Certificado expira em 30 dias                               │
│                                                                         │
│ Grafico de Versoes TLS (7 dias):                                       │
│ ┌───────────────────────────────────────────────────────────────────┐  │
│ │ TLS 1.3 ████████████████████████████████████████ 89%              │  │
│ │ TLS 1.2 ████████ 11%                                              │  │
│ └───────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────┘
```

### Metricas Coletadas

| Metrica | Descricao |
|---------|-----------|
| tls_version_used | Distribuicao de versoes |
| cipher_suite_used | Ciphers mais utilizadas |
| handshake_time | Tempo de handshake |
| rejected_connections | Conexoes rejeitadas |
| certificate_expiry | Dias ate expiracao |

### Alertas Configurados

| Alerta | Condicao | Severidade |
|--------|----------|------------|
| TLS Legado | TLS < 1.2 detectado | WARNING |
| Cipher Fraca | Cipher nao aprovada | WARNING |
| Cert Expirando | < 30 dias | WARNING |
| Cert Expirado | = 0 dias | CRITICAL |
| Muitas Rejeicoes | > 1% rejeitadas | WARNING |

### Fluxos Alternativos

**FA01 - Exportar Relatorio**
- **Condicao:** Compliance requer evidencias
- **Acao:** Sistema gera relatorio PDF

### Excecoes

**EX01 - Ataque Detectado**
- **Condicao:** Muitas tentativas suspeitas
- **Acao:** Sistema bloqueia IP e alerta

### Pos-condicoes
- Metricas coletadas
- Alertas enviados se aplicavel

### Regras de Negocio Aplicaveis
- RN-042.4: Monitoramento de seguranca

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-042.1 | - | CN01-CN12 |
| UC02 | RN-042.2 | UC01 | CN13-CN22 |
| UC03 | RN-042.3 | - | CN23-CN32 |
| UC04 | RN-042.4 | UC01 | CN33-CN42 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
