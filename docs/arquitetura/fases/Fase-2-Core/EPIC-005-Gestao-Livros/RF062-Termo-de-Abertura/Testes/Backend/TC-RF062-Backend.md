# Casos de Teste Backend - RF062

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF062 - Termo de Abertura
**CN Relacionado:** CN-RF062-Backend
**MT Relacionado:** MT-RF062-Backend
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Geracao de Termo | 8 | TC-BE-01 a TC-BE-08 |
| Assinatura Digital | 10 | TC-BE-09 a TC-BE-18 |
| Validacao e Download | 6 | TC-BE-19 a TC-BE-24 |
| Seguranca e Isolamento | 5 | TC-BE-25 a TC-BE-29 |
| **TOTAL** | **29** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 29 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de Geracao de Termo (UC01)

### TC-BE-01 - Gerar termo automaticamente ao criar livro

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-01 |
| **Cenario** | CN-BE-01 |
| **Massa** | MT-TENANT-01, MT-USER-01, MT-MODELO-TERMO-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- API rodando
- Tenant MT-TENANT-01 ativo
- Usuario MT-USER-01 autenticado
- Modelo MT-MODELO-TERMO-01 configurado para competencia NOTAS

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Obter token | MT-USER-01 | Token valido |
| 2 | POST /api/livros | MT-LIVRO-CREATE-01 | HTTP 201 Created |
| 3 | Verificar resposta | - | campo "termo" presente |
| 4 | Verificar termo | - | status = "PENDENTE_ASSINATURA" |
| 5 | Verificar PDF | - | PDF gerado no storage |

#### Request

```http
POST /api/livros
Authorization: Bearer {token}
Content-Type: application/json

{
  "numero": 100,
  "competencia": "NOTAS",
  "tipo": "ESCRITURAS",
  "total_folhas": 500,
  "serie": "SEDE"
}
```

#### Response Esperado

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "id": "uuid-livro",
  "tenant_id": "uuid-tenant-01",
  "numero": 100,
  "competencia": "NOTAS",
  "tipo": "ESCRITURAS",
  "termo": {
    "id": "uuid-termo",
    "status": "PENDENTE_ASSINATURA",
    "pdf_url": "/api/livros/uuid-livro/termo/download",
    "created_at": "2025-12-01T10:00:00Z"
  }
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 retornado
- [ ] Livro criado com sucesso
- [ ] Termo gerado automaticamente
- [ ] PDF existe no storage
- [ ] Status do termo correto
- [ ] Tempo de resposta < 5s

---

### TC-BE-02 - Verificar substituicao de variaveis no termo

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-02 |
| **Cenario** | CN-BE-02 |
| **Massa** | MT-LIVRO-01, MT-MODELO-TERMO-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Livro MT-LIVRO-01 criado com termo

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | GET /api/livros/{id}/termo/download | - | HTTP 200, PDF |
| 2 | Extrair texto do PDF | - | Texto extraido |
| 3 | Verificar {{NUMERO_LIVRO}} | - | Substituido por "100" |
| 4 | Verificar {{TIPO_LIVRO}} | - | Substituido por "ESCRITURAS" |
| 5 | Verificar {{CARTORIO_NOME}} | - | Nome do tenant presente |
| 6 | Verificar {{DATA_ABERTURA}} | - | Data por extenso |

#### Criterios de Aprovacao
- [ ] Todas as variaveis substituidas
- [ ] Nenhuma variavel {{}} no texto final
- [ ] Dados corretos do livro e tenant
- [ ] Formatacao adequada
- [ ] PDF legivel

---

### TC-BE-03 - Gerar termo sem modelo configurado

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-03 |
| **Cenario** | CN-BE-13 |
| **Massa** | MT-USER-02, MT-COMPETENCIA-SEM-MODELO |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Competencia sem modelo de termo configurado

#### Request

```http
POST /api/livros
Authorization: Bearer {token-tenant-sem-modelo}
Content-Type: application/json

{
  "numero": 1,
  "competencia": "PROTESTOS",
  "tipo": "PROTESTOS",
  "total_folhas": 200
}
```

#### Response Esperado

```http
HTTP/1.1 201 Created

{
  "id": "uuid-livro",
  "numero": 1,
  "termo": null,
  "warnings": [
    "Modelo de termo nao configurado para esta competencia"
  ]
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 retornado
- [ ] Livro criado normalmente
- [ ] Campo termo = null
- [ ] Warning presente na resposta
- [ ] Nenhum erro lancado

---

### TC-BE-04 - Buscar termo de um livro

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-04 |
| **Cenario** | CN-BE-03 |
| **Massa** | MT-LIVRO-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/livros/{id-livro-01}/termo
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "id": "uuid-termo",
  "livro_id": "uuid-livro-01",
  "status": "PENDENTE_ASSINATURA",
  "pdf_url": "/api/livros/uuid-livro-01/termo/download",
  "created_at": "2025-12-01T10:00:00Z",
  "assinatura": null
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Metadados do termo corretos
- [ ] URL de download valida
- [ ] Status reflete estado atual

---

## Testes de Assinatura Digital (UC04)

### TC-BE-09 - Assinar termo com certificado A1 valido

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-09 |
| **Cenario** | CN-BE-04 |
| **Massa** | MT-LIVRO-01, MT-CERT-A1-VALIDO, MT-USER-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Termo pendente de assinatura
- Certificado A1 valido (arquivo PFX)
- Usuario com permissao de assinatura

#### Request

```http
POST /api/livros/{id}/termo/assinar
Authorization: Bearer {token}
Content-Type: multipart/form-data

{
  "certificado": <arquivo-pfx>,
  "pin": "senha123",
  "tipo_certificado": "A1"
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "status": "ASSINADO",
  "assinatura": {
    "signatario": "Joao da Silva",
    "certificado_serial": "ABC123456",
    "data_assinatura": "2025-12-01T10:30:00Z",
    "validade_certificado": "2026-12-01"
  }
}
```

#### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Enviar requisicao de assinatura | HTTP 200 |
| 2 | Verificar status do termo | "ASSINADO" |
| 3 | Verificar PDF assinado | Assinatura digital presente |
| 4 | Verificar log de auditoria | Registro criado |
| 5 | Validar assinatura | Assinatura valida |

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Termo marcado como assinado
- [ ] PDF contem assinatura digital
- [ ] Metadados da assinatura gravados
- [ ] Log de auditoria registrado
- [ ] Assinatura ICP-Brasil valida

---

### TC-BE-10 - Tentar assinar termo ja assinado

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-10 |
| **Cenario** | CN-BE-14 |
| **Massa** | MT-LIVRO-ASSINADO-01, MT-CERT-A1-VALIDO |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Termo ja assinado

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "bad_request",
  "message": "Termo ja foi assinado",
  "details": {
    "assinado_em": "2025-12-01T10:00:00Z",
    "assinado_por": "Joao da Silva"
  }
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Mensagem de erro clara
- [ ] Assinatura original preservada
- [ ] Nenhuma modificacao no PDF

---

### TC-BE-11 - Assinar com certificado expirado

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-11 |
| **Cenario** | CN-BE-15 |
| **Massa** | MT-LIVRO-01, MT-CERT-EXPIRADO |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "invalid_certificate",
  "message": "Certificado digital expirado",
  "details": {
    "validade": "2023-12-01",
    "dias_expirado": 365
  }
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Certificado rejeitado
- [ ] Termo permanece pendente
- [ ] Log de tentativa registrado

---

### TC-BE-12 - Assinar com certificado revogado

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-12 |
| **Cenario** | CN-BE-16 |
| **Massa** | MT-LIVRO-01, MT-CERT-REVOGADO |
| **Prioridade** | Critica |
| **Automatizavel** | Parcial (requer mock CRL/OCSP) |
| **Status** | Pendente |

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "revoked_certificate",
  "message": "Certificado revogado pela AC",
  "details": {
    "serial": "ABC123",
    "revogado_em": "2024-06-01"
  }
}
```

#### Criterios de Aprovacao
- [ ] Verificacao CRL/OCSP realizada
- [ ] Certificado revogado detectado
- [ ] Assinatura bloqueada
- [ ] Log de seguranca registrado

---

### TC-BE-13 - Assinar sem permissao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-13 |
| **Cenario** | CN-BE-17 |
| **Massa** | MT-LIVRO-01, MT-USER-OPERADOR (sem role ASSINAR_TERMO) |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Response Esperado

```http
HTTP/1.1 403 Forbidden

{
  "error": "forbidden",
  "message": "Usuario sem permissao para assinar termos"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 403 retornado
- [ ] Permissoes validadas
- [ ] Termo permanece pendente

---

### TC-BE-14 - PIN do certificado incorreto

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-14 |
| **Cenario** | CN-BE-18 |
| **Massa** | MT-LIVRO-01, MT-CERT-A1-VALIDO, PIN incorreto |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/livros/{id}/termo/assinar

{
  "certificado": <pfx>,
  "pin": "senha_errada"
}
```

#### Response Esperado

```http
HTTP/1.1 401 Unauthorized

{
  "error": "invalid_pin",
  "message": "PIN do certificado incorreto",
  "tentativas_restantes": 2
}
```

#### Criterios de Aprovacao
- [ ] HTTP 401 retornado
- [ ] Contador de tentativas incrementado
- [ ] Apos 3 tentativas, bloqueio temporario

---

### TC-BE-15 - Validar assinatura digital

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-15 |
| **Cenario** | CN-BE-06 |
| **Massa** | MT-LIVRO-ASSINADO-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/livros/{id}/termo/validar-assinatura
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "valida": true,
  "certificado": {
    "titular": "Joao da Silva",
    "cpf": "123.456.789-00",
    "validade": "2026-12-01",
    "emissor": "AC Certisign",
    "serial": "ABC123456"
  },
  "verificacoes": {
    "cadeia_certificacao": "OK",
    "revogacao": "NAO_REVOGADO",
    "integridade_documento": "OK",
    "hash_valido": true
  }
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Assinatura validada com sucesso
- [ ] Cadeia de certificacao valida
- [ ] Verificacao CRL/OCSP OK
- [ ] Integridade do documento confirmada

---

### TC-BE-16 - Validar assinatura de documento adulterado

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-16 |
| **Cenario** | CN-BE-22 |
| **Massa** | MT-LIVRO-ADULTERADO-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Parcial |
| **Status** | Pendente |

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "valida": false,
  "motivo": "DOCUMENTO_MODIFICADO",
  "message": "Documento foi modificado apos a assinatura",
  "verificacoes": {
    "integridade_documento": "FALHOU",
    "hash_valido": false
  }
}
```

#### Criterios de Aprovacao
- [ ] Adulteracao detectada
- [ ] Assinatura invalida
- [ ] Hash nao confere
- [ ] Alerta de seguranca registrado

---

### TC-BE-17 - Assinar multiplos termos em lote

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-17 |
| **Cenario** | CN-BE-09 |
| **Massa** | MT-LOTE-TERMOS-01 (5 termos), MT-CERT-A1-VALIDO |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/termos/assinar-lote
Authorization: Bearer {token}

{
  "termos_ids": ["uuid-1", "uuid-2", "uuid-3", "uuid-4", "uuid-5"],
  "certificado": <pfx>,
  "pin": "senha123"
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "total": 5,
  "sucesso": 5,
  "falhas": 0,
  "resultados": [
    {"termo_id": "uuid-1", "status": "ASSINADO"},
    {"termo_id": "uuid-2", "status": "ASSINADO"},
    ...
  ]
}
```

#### Criterios de Aprovacao
- [ ] Todos os termos assinados
- [ ] Resposta com status individual
- [ ] Log de auditoria para cada um
- [ ] Tempo total < 30s para 5 termos

---

### TC-BE-18 - Listar termos pendentes de assinatura

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-18 |
| **Cenario** | CN-BE-08 |
| **Massa** | MT-LOTE-TERMOS-PENDENTES (10 termos) |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/termos?status=PENDENTE_ASSINATURA&page=1&pageSize=20
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "items": [
    {
      "id": "uuid-termo-1",
      "livro_id": "uuid-livro-1",
      "numero_livro": 100,
      "created_at": "2025-12-01T10:00:00Z",
      "status": "PENDENTE_ASSINATURA"
    },
    ...
  ],
  "totalCount": 10,
  "page": 1,
  "pageSize": 20
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Apenas termos pendentes listados
- [ ] Isolamento por tenant aplicado
- [ ] Paginacao funcional

---

## Testes de Download e Validacao (UC03, UC05)

### TC-BE-19 - Download de termo assinado

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-19 |
| **Cenario** | CN-BE-07 |
| **Massa** | MT-LIVRO-ASSINADO-01 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/livros/{id}/termo/download
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/pdf
Content-Disposition: attachment; filename="termo-livro-100.pdf"

<binary PDF data>
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Content-Type correto
- [ ] PDF valido
- [ ] Assinatura digital preservada
- [ ] Log de download registrado

---

### TC-BE-20 - Gerar termo com QR Code

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-20 |
| **Cenario** | CN-BE-10 |
| **Massa** | MT-LIVRO-ASSINADO-01 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/livros/{id}/termo?incluir_qrcode=true
Authorization: Bearer {token}
```

#### Criterios de Aprovacao
- [ ] PDF contem QR Code
- [ ] QR Code escaneavelCode aponta para URL de validacao
- [ ] URL contem hash do documento
- [ ] QR Code escaneavel

---

### TC-BE-21 - Buscar historico de assinaturas

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-21 |
| **Cenario** | CN-BE-11 |
| **Massa** | MT-LIVRO-COM-HISTORICO |
| **Prioridade** | Baixa |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/livros/{id}/termo/historico
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "eventos": [
    {
      "tipo": "TERMO_GERADO",
      "data": "2025-12-01T10:00:00Z",
      "usuario": "Admin"
    },
    {
      "tipo": "TERMO_ASSINADO",
      "data": "2025-12-01T10:30:00Z",
      "usuario": "Joao Silva",
      "certificado": "ABC123"
    },
    {
      "tipo": "TERMO_BAIXADO",
      "data": "2025-12-01T11:00:00Z",
      "usuario": "Admin"
    }
  ]
}
```

#### Criterios de Aprovacao
- [ ] Historico completo retornado
- [ ] Eventos em ordem cronologica
- [ ] Cada evento com timestamp e usuario

---

### TC-BE-22 - Tentar acessar termo de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-22 |
| **Cenario** | CN-BE-19 |
| **Massa** | MT-USER-01 (Tenant A), MT-LIVRO-TENANT-B |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/livros/{id-livro-tenant-b}/termo
Authorization: Bearer {token-tenant-a}
```

#### Response Esperado

```http
HTTP/1.1 404 Not Found

{
  "error": "not_found",
  "message": "Recurso nao encontrado"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 404 retornado
- [ ] Nenhum dado do Tenant B exposto
- [ ] Log de seguranca CRITICO registrado
- [ ] Isolamento multi-tenant funcional

---

### TC-BE-23 - Gerar termo com variaveis faltantes

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-23 |
| **Cenario** | CN-BE-23 |
| **Massa** | MT-LIVRO-SEM-SERIE, MT-MODELO-COM-SERIE |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Livro sem campo "serie"
- Modelo contem variavel {{SERIE}}

#### Criterios de Aprovacao
- [ ] Termo gerado normalmente
- [ ] Variavel substituida por "[NAO INFORMADO]"
- [ ] Warning registrado no log
- [ ] Nenhum erro lancado

---

### TC-BE-24 - Gerar termo com caracteres especiais

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-24 |
| **Cenario** | CN-BE-26 |
| **Massa** | MT-TENANT-COM-ACENTOS |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Tenant com nome: "1º Ofício de Taubaté"

#### Criterios de Aprovacao
- [ ] PDF gerado corretamente
- [ ] Acentos e cedilha preservados
- [ ] Encoding UTF-8 correto
- [ ] Caracteres especiais legíveis

---

## Testes de Seguranca (UC01-UC05)

### TC-BE-25 - Prevenir SQL Injection no modelo

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-25 |
| **Cenario** | CN-BE-31 |
| **Massa** | MT-MODELO-COM-SQL-INJECTION |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Modelo com payload SQL: "{{NUMERO}}'; DROP TABLE livros;--"

#### Criterios de Aprovacao
- [ ] Payload tratado como string literal
- [ ] Query parametrizada protege
- [ ] Nenhum comando SQL executado
- [ ] Tabelas intactas

---

### TC-BE-26 - Prevenir XSS no template

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-26 |
| **Cenario** | CN-BE-32 |
| **Massa** | MT-MODELO-COM-XSS |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Template com: "<script>alert('XSS')</script>"

#### Criterios de Aprovacao
- [ ] Script escapado/sanitizado
- [ ] PDF gerado sem executar codigo
- [ ] Caracteres < > convertidos
- [ ] Nenhum JavaScript no PDF

---

### TC-BE-27 - Log de auditoria de assinaturas

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-27 |
| **Cenario** | CN-BE-33 |
| **Massa** | MT-LIVRO-ASSINADO-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Assinar termo | Assinatura OK |
| 2 | Consultar audit_logs | Log encontrado |
| 3 | Verificar campos | Todos preenchidos |

#### Query de Verificacao

```sql
SELECT * FROM audit_logs
WHERE acao = 'TERMO_ASSINADO'
AND livro_id = 'uuid-livro-01'
ORDER BY created_at DESC
LIMIT 1;
```

#### Campos Esperados

| Campo | Valor Esperado |
|-------|----------------|
| acao | TERMO_ASSINADO |
| user_id | uuid-user |
| tenant_id | uuid-tenant |
| livro_id | uuid-livro |
| termo_id | uuid-termo |
| certificado_serial | ABC123 |
| ip_address | IP valido |
| timestamp | Data/hora atual |

#### Criterios de Aprovacao
- [ ] Log registrado
- [ ] Todos os campos obrigatorios preenchidos
- [ ] Timestamp correto
- [ ] Dados do certificado presentes

---

### TC-BE-28 - Proteger storage de PDFs

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-28 |
| **Cenario** | CN-BE-35 |
| **Massa** | MT-LIVRO-ASSINADO-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Parcial |
| **Status** | Pendente |

#### Pre-condicoes
- PDF armazenado em storage privado

#### Criterios de Aprovacao
- [ ] Acesso direto bloqueado
- [ ] Apenas via API autenticada
- [ ] Signed URLs com expiracao (se S3)
- [ ] Permissoes de filesystem restritivas

---

### TC-BE-29 - Validar integridade do PDF

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-29 |
| **Cenario** | CN-BE-34 |
| **Massa** | MT-LIVRO-ASSINADO-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Buscar PDF assinado | PDF obtido |
| 2 | Calcular hash SHA-256 | Hash calculado |
| 3 | Comparar com hash armazenado | Hashes conferem |
| 4 | Verificar assinatura digital | Assinatura valida |

#### Criterios de Aprovacao
- [ ] Hash SHA-256 armazenado no DB
- [ ] Hash calculado = hash armazenado
- [ ] Assinatura digital preserva integridade
- [ ] Qualquer modificacao invalida o hash

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC | Prioridade |
|---------------|---------|-------|-----|-----------|
| TC-BE-01 | CN-BE-01 | MT-TENANT-01, MT-USER-01 | UC01 | Critica |
| TC-BE-02 | CN-BE-02 | MT-LIVRO-01 | UC01 | Critica |
| TC-BE-03 | CN-BE-13 | MT-USER-02 | UC01 | Alta |
| TC-BE-04 | CN-BE-03 | MT-LIVRO-01 | UC03 | Alta |
| TC-BE-09 | CN-BE-04 | MT-LIVRO-01, MT-CERT-A1 | UC04 | Critica |
| TC-BE-10 | CN-BE-14 | MT-LIVRO-ASSINADO | UC04 | Alta |
| TC-BE-11 | CN-BE-15 | MT-CERT-EXPIRADO | UC04 | Critica |
| TC-BE-12 | CN-BE-16 | MT-CERT-REVOGADO | UC04 | Critica |
| TC-BE-13 | CN-BE-17 | MT-USER-OPERADOR | UC04 | Alta |
| TC-BE-14 | CN-BE-18 | MT-LIVRO-01 | UC04 | Alta |
| TC-BE-15 | CN-BE-06 | MT-LIVRO-ASSINADO | UC04 | Alta |
| TC-BE-16 | CN-BE-22 | MT-LIVRO-ADULTERADO | UC04 | Critica |
| TC-BE-17 | CN-BE-09 | MT-LOTE-TERMOS | UC04 | Media |
| TC-BE-18 | CN-BE-08 | MT-LOTE-TERMOS | UC04 | Media |
| TC-BE-19 | CN-BE-07 | MT-LIVRO-ASSINADO | UC05 | Media |
| TC-BE-20 | CN-BE-10 | MT-LIVRO-ASSINADO | UC05 | Media |
| TC-BE-21 | CN-BE-11 | MT-LIVRO-COM-HISTORICO | UC04 | Baixa |
| TC-BE-22 | CN-BE-19 | MT-USER-01, MT-LIVRO-B | UC03 | Critica |
| TC-BE-23 | CN-BE-23 | MT-LIVRO-SEM-SERIE | UC01 | Media |
| TC-BE-24 | CN-BE-26 | MT-TENANT-ACENTOS | UC01 | Media |
| TC-BE-25 | CN-BE-31 | MT-MODELO-SQL | UC02 | Critica |
| TC-BE-26 | CN-BE-32 | MT-MODELO-XSS | UC02 | Alta |
| TC-BE-27 | CN-BE-33 | MT-LIVRO-ASSINADO | UC04 | Alta |
| TC-BE-28 | CN-BE-35 | MT-LIVRO-ASSINADO | UC05 | Alta |
| TC-BE-29 | CN-BE-34 | MT-LIVRO-ASSINADO | UC04 | Critica |

---

## Resultados de Execucao

### Execucao: [DATA]

| Caso de Teste | Status | Tempo | Observacao |
|---------------|--------|-------|------------|
| TC-BE-01 | - | - | - |
| TC-BE-02 | - | - | - |
| TC-BE-03 | - | - | - |
| TC-BE-04 | - | - | - |
| TC-BE-09 | - | - | - |
| TC-BE-10 | - | - | - |
| TC-BE-11 | - | - | - |
| TC-BE-12 | - | - | - |
| TC-BE-13 | - | - | - |
| TC-BE-14 | - | - | - |
| TC-BE-15 | - | - | - |
| TC-BE-16 | - | - | - |
| TC-BE-17 | - | - | - |
| TC-BE-18 | - | - | - |
| TC-BE-19 | - | - | - |
| TC-BE-20 | - | - | - |
| TC-BE-21 | - | - | - |
| TC-BE-22 | - | - | - |
| TC-BE-23 | - | - | - |
| TC-BE-24 | - | - | - |
| TC-BE-25 | - | - | - |
| TC-BE-26 | - | - | - |
| TC-BE-27 | - | - | - |
| TC-BE-28 | - | - | - |
| TC-BE-29 | - | - | - |

**Resumo:**
- Total: 29
- Passou: 0
- Falhou: 0
- Bloqueado: 0

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
