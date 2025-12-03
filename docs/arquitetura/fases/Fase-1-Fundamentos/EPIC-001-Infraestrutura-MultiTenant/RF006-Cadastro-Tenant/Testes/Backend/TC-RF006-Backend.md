# Casos de Teste Backend - RF006

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF006 - Cadastro de Tenant
**CN Relacionado:** CN-RF006-Backend
**MT Relacionado:** MT-RF006-Backend
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Listagem e Filtros | 5 | TC-BE-01 a TC-BE-05 |
| Criacao de Tenant | 10 | TC-BE-06 a TC-BE-15 |
| Visualizacao | 3 | TC-BE-16 a TC-BE-18 |
| Edicao | 5 | TC-BE-19 a TC-BE-23 |
| Ativacao | 4 | TC-BE-24 a TC-BE-27 |
| Validacoes | 8 | TC-BE-28 a TC-BE-35 |
| Seguranca | 3 | TC-BE-36 a TC-BE-38 |
| **TOTAL** | **38** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 38 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de Listagem e Filtros (UC01)

### TC-BE-01 - Listar todos os tenants com paginacao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-01 |
| **Cenario** | CN-BE-01 |
| **Massa** | MT-TENANTS-ALL |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- API rodando
- Super Admin autenticado (MT-SUPERADMIN-01)
- Tenants cadastrados (MT-TENANTS-ALL)

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Obter token | MT-SUPERADMIN-01 | Token Super Admin |
| 2 | GET /admin/tenants | page=1, pageSize=20 | HTTP 200 OK |
| 3 | Verificar array | - | items presente e populado |
| 4 | Verificar paginacao | - | totalCount, page, pageSize |
| 5 | Verificar CNPJ | - | Formatado XX.XXX.XXX/XXXX-XX |

#### Request

```http
GET /admin/tenants?page=1&pageSize=20
Authorization: Bearer {super-admin-token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "items": [
    {
      "id": "uuid-tenant-1",
      "cns": "CNS123",
      "razao_social": "Cartorio do 1o Oficio de Notas",
      "cnpj": "12.345.678/0001-01",
      "plano": "PROFESSIONAL",
      "status": "ACTIVE",
      "created_at": "2024-01-01T00:00:00Z"
    },
    // ... mais tenants
  ],
  "totalCount": 50,
  "page": 1,
  "pageSize": 20,
  "totalPages": 3
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Array de tenants presente
- [ ] CNPJ formatado corretamente
- [ ] Paginacao funcionando
- [ ] Tempo de resposta < 500ms

---

### TC-BE-02 - Filtrar tenants por status

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-02 |
| **Cenario** | CN-BE-02 |
| **Massa** | MT-TENANTS-ALL |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /admin/tenants?status=ACTIVE
Authorization: Bearer {super-admin-token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "items": [
    // Apenas tenants com status=ACTIVE
  ],
  "totalCount": 30
}
```

#### Criterios de Aprovacao
- [ ] Apenas tenants ACTIVE retornados
- [ ] Nenhum tenant PENDING ou SUSPENDED na lista

---

### TC-BE-03 - Buscar tenant por CNS

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-03 |
| **Cenario** | CN-BE-04 |
| **Massa** | MT-TENANT-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /admin/tenants?search=CNS123
Authorization: Bearer {super-admin-token}
```

#### Criterios de Aprovacao
- [ ] Tenant com CNS="CNS123" retornado
- [ ] Busca case-insensitive funciona

---

### TC-BE-04 - Buscar tenant por CNPJ formatado

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-04 |
| **Cenario** | CN-BE-05 |
| **Massa** | MT-TENANT-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /admin/tenants?search=12.345.678/0001-01
Authorization: Bearer {super-admin-token}
```

#### Criterios de Aprovacao
- [ ] Tenant encontrado
- [ ] Busca funciona com ou sem formatacao

---

### TC-BE-05 - Filtrar por plano Enterprise

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-05 |
| **Cenario** | CN-BE-03 |
| **Massa** | MT-TENANTS-ALL |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /admin/tenants?plano=ENTERPRISE
Authorization: Bearer {super-admin-token}
```

#### Criterios de Aprovacao
- [ ] Apenas tenants ENTERPRISE retornados

---

## Testes de Criacao de Tenant (UC02)

### TC-BE-06 - Criar tenant completo com plano Professional

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-06 |
| **Cenario** | CN-BE-06 |
| **Massa** | MT-TENANT-NEW-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Super Admin autenticado
- CNS e CNPJ nao existem no sistema

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Obter token | MT-SUPERADMIN-01 | Token |
| 2 | POST /admin/tenants | MT-TENANT-NEW-01 | HTTP 201 Created |
| 3 | Verificar response | - | Tenant criado com UUID |
| 4 | Verificar status | - | status=PENDING |
| 5 | Verificar limites | - | max_storage=500GB, max_users=20 |
| 6 | Verificar email | - | Email enviado (mock) |

#### Request

```http
POST /admin/tenants
Authorization: Bearer {super-admin-token}
Content-Type: application/json

{
  "cnpj": "98.765.432/0001-99",
  "razao_social": "Cartorio do 2o Oficio de Notas",
  "nome_fantasia": "2o Oficio Notas",
  "cns": "CNS456",
  "email": "admin@2oficio.com.br",
  "telefone": "(11) 98765-4321",
  "endereco": {
    "cep": "01310-100",
    "logradouro": "Av Paulista",
    "numero": "1000",
    "complemento": "Sala 100",
    "bairro": "Bela Vista",
    "cidade": "Sao Paulo",
    "uf": "SP"
  },
  "plano": "PROFESSIONAL",
  "observacoes": "Tenant criado para testes"
}
```

#### Response Esperado

```http
HTTP/1.1 201 Created
Location: /admin/tenants/uuid-novo-tenant
Content-Type: application/json

{
  "id": "uuid-novo-tenant",
  "cns": "CNS456",
  "razao_social": "Cartorio do 2o Oficio de Notas",
  "cnpj": "98.765.432/0001-99",
  "email": "admin@2oficio.com.br",
  "plano": "PROFESSIONAL",
  "status": "PENDING",
  "max_storage_gb": 500,
  "max_users": 20,
  "created_at": "2025-12-01T10:00:00Z",
  "activation_token_sent": true
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 Created retornado
- [ ] UUID gerado automaticamente
- [ ] status=PENDING
- [ ] Limites do plano Professional aplicados
- [ ] Location header presente
- [ ] Email de ativacao enviado

---

### TC-BE-07 - Criar tenant com plano Basic

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-07 |
| **Cenario** | CN-BE-07 |
| **Massa** | MT-TENANT-NEW-02 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /admin/tenants
{
  "cnpj": "11.222.333/0001-44",
  "razao_social": "Cartorio Basico",
  "cns": "CNS789",
  "email": "admin@basico.com.br",
  "plano": "BASIC",
  // ... demais campos
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 Created
- [ ] max_storage_gb = 100
- [ ] max_users = 5

---

### TC-BE-08 - Criar tenant com plano Enterprise

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-08 |
| **Cenario** | CN-BE-09 |
| **Massa** | MT-TENANT-NEW-03 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /admin/tenants
{
  "plano": "ENTERPRISE",
  // ... demais campos
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 Created
- [ ] max_storage_gb = NULL (ilimitado)
- [ ] max_users = NULL (ilimitado)

---

### TC-BE-09 - Validar CNPJ com algoritmo da Receita Federal

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-09 |
| **Cenario** | CN-BE-16 |
| **Massa** | MT-INVALID-CNPJ-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /admin/tenants
{
  "cnpj": "12.345.678/0001-00",  // Digito verificador errado
  // ... demais campos
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "validation_error",
  "message": "CNPJ invalido",
  "field": "cnpj",
  "details": "Digito verificador incorreto"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 Bad Request
- [ ] Mensagem clara de CNPJ invalido
- [ ] Algoritmo oficial da Receita validado

---

### TC-BE-10 - Rejeitar CNS duplicado

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-10 |
| **Cenario** | CN-BE-17 |
| **Massa** | MT-TENANT-01 (existente) |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Tenant com CNS="CNS123" ja existe

#### Request

```http
POST /admin/tenants
{
  "cns": "CNS123",  // Duplicado
  "cnpj": "99.888.777/0001-66",  // Diferente
  // ... demais campos
}
```

#### Response Esperado

```http
HTTP/1.1 409 Conflict

{
  "error": "duplicate_error",
  "message": "CNS ja cadastrado na plataforma",
  "field": "cns",
  "existing_tenant_id": "uuid-tenant-existente"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 409 Conflict
- [ ] Mensagem clara de duplicacao
- [ ] Tenant NAO criado

---

### TC-BE-11 - Rejeitar CNPJ duplicado

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-11 |
| **Cenario** | CN-BE-18 |
| **Massa** | MT-TENANT-01 (existente) |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /admin/tenants
{
  "cns": "CNS999",  // Diferente
  "cnpj": "12.345.678/0001-01",  // Duplicado
  // ... demais campos
}
```

#### Response Esperado

```http
HTTP/1.1 409 Conflict

{
  "error": "duplicate_error",
  "message": "CNPJ ja cadastrado na plataforma",
  "field": "cnpj"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 409 Conflict
- [ ] CNPJ duplicado rejeitado

---

### TC-BE-12 - Validar formato de email

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-12 |
| **Cenario** | CN-BE-19 |
| **Massa** | MT-INVALID-EMAIL-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /admin/tenants
{
  "email": "email-invalido",
  // ... demais campos
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "validation_error",
  "message": "Email invalido",
  "field": "email"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 Bad Request
- [ ] Email invalido rejeitado

---

### TC-BE-13 - Validar campos obrigatorios

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-13 |
| **Cenario** | CN-BE-20 |
| **Massa** | MT-INCOMPLETE-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /admin/tenants
{
  "cnpj": "12.345.678/0001-01",
  "cns": "CNS123"
  // razao_social AUSENTE
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "validation_error",
  "message": "Campos obrigatorios ausentes",
  "fields": [
    {
      "field": "razao_social",
      "message": "Campo obrigatorio"
    },
    {
      "field": "email",
      "message": "Campo obrigatorio"
    }
  ]
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 Bad Request
- [ ] Array de erros retornado
- [ ] Todos os campos faltantes identificados

---

### TC-BE-14 - Buscar endereco via CEP

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-14 |
| **Cenario** | CN-BE-10 |
| **Massa** | MT-CEP-VALID |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /admin/cep/01310-100
Authorization: Bearer {super-admin-token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "cep": "01310-100",
  "logradouro": "Avenida Paulista",
  "complemento": "",
  "bairro": "Bela Vista",
  "cidade": "Sao Paulo",
  "uf": "SP"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 OK
- [ ] Dados do ViaCEP retornados
- [ ] Campos mapeados corretamente

---

### TC-BE-15 - Falha no envio de email (criar mesmo assim)

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-15 |
| **Cenario** | CN-BE-24 |
| **Massa** | MT-TENANT-NEW-04 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Servico de email mockado para falhar

#### Criterios de Aprovacao
- [ ] HTTP 201 Created (tenant criado)
- [ ] Flag email_pending=true
- [ ] Log de erro registrado
- [ ] Alerta enviado ao Super Admin (verificar logs)

---

## Testes de Visualizacao (UC03)

### TC-BE-16 - Visualizar detalhes de tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-16 |
| **Cenario** | CN-BE-11 |
| **Massa** | MT-TENANT-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /admin/tenants/{tenant-id}
Authorization: Bearer {super-admin-token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "id": "uuid-tenant-1",
  "cns": "CNS123",
  "razao_social": "Cartorio do 1o Oficio",
  "nome_fantasia": "1o Oficio",
  "cnpj": "12.345.678/0001-01",
  "email": "admin@1oficio.com.br",
  "telefone": "(11) 1234-5678",
  "endereco": {
    "cep": "01310-100",
    "logradouro": "Av Paulista",
    "numero": "1000",
    "complemento": "Sala 100",
    "bairro": "Bela Vista",
    "cidade": "Sao Paulo",
    "uf": "SP"
  },
  "plano": "PROFESSIONAL",
  "status": "ACTIVE",
  "max_storage_gb": 500,
  "max_users": 20,
  "storage_used_gb": 250.5,
  "users_count": 12,
  "storage_percentage": 50.1,
  "created_at": "2024-01-01T00:00:00Z",
  "created_by": "uuid-super-admin",
  "updated_at": "2024-06-01T10:00:00Z",
  "updated_by": "uuid-super-admin",
  "observacoes": "Tenant principal"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 OK
- [ ] Todos os campos retornados
- [ ] Uso atual calculado corretamente
- [ ] Campos de auditoria presentes

---

### TC-BE-17 - Tenant inexistente retorna 404

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-17 |
| **Cenario** | CN-BE-25 |
| **Massa** | N/A |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /admin/tenants/550e8400-aaaa-bbbb-cccc-dddddddddddd
```

#### Response Esperado

```http
HTTP/1.1 404 Not Found

{
  "error": "not_found",
  "message": "Tenant nao encontrado"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 404 Not Found

---

### TC-BE-18 - ID invalido retorna 400

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-18 |
| **Cenario** | CN-BE-26 |
| **Massa** | N/A |
| **Prioridade** | Baixa |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /admin/tenants/abc123
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "validation_error",
  "message": "ID invalido"
}
```

---

## Testes de Edicao (UC04)

### TC-BE-19 - Atualizar dados cadastrais

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-19 |
| **Cenario** | CN-BE-13 |
| **Massa** | MT-TENANT-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PUT /admin/tenants/{tenant-id}
Authorization: Bearer {super-admin-token}

{
  "razao_social": "Cartorio do 1o Oficio - Atualizado",
  "telefone": "(11) 9999-8888",
  "observacoes": "Dados atualizados em 2025"
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "id": "uuid-tenant-1",
  "razao_social": "Cartorio do 1o Oficio - Atualizado",
  "telefone": "(11) 9999-8888",
  "updated_at": "2025-12-01T15:00:00Z",
  "updated_by": "uuid-super-admin"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 OK
- [ ] Dados atualizados
- [ ] updated_at atualizado
- [ ] Log de auditoria criado

---

### TC-BE-20 - Upgrade de plano (Basic para Professional)

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-20 |
| **Cenario** | CN-BE-14 |
| **Massa** | MT-TENANT-BASIC |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Tenant com plano=BASIC (max 5 usuarios)

#### Request

```http
PUT /admin/tenants/{tenant-id}
{
  "plano": "PROFESSIONAL"
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "plano": "PROFESSIONAL",
  "max_storage_gb": 500,
  "max_users": 20
}
```

#### Criterios de Aprovacao
- [ ] Novos limites aplicados imediatamente
- [ ] Upgrade permitido

---

### TC-BE-21 - Bloquear edicao de CNPJ

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-21 |
| **Cenario** | CN-BE-27 |
| **Massa** | MT-TENANT-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PUT /admin/tenants/{tenant-id}
{
  "cnpj": "99.999.999/0001-99"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "validation_error",
  "message": "Campo CNPJ nao pode ser alterado",
  "field": "cnpj"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 Bad Request
- [ ] CNPJ NAO atualizado

---

### TC-BE-22 - Bloquear edicao de CNS

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-22 |
| **Cenario** | CN-BE-28 |
| **Massa** | MT-TENANT-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PUT /admin/tenants/{tenant-id}
{
  "cns": "CNS999"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "validation_error",
  "message": "Campo CNS nao pode ser alterado",
  "field": "cns"
}
```

---

### TC-BE-23 - Bloquear downgrade com uso acima do limite

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-23 |
| **Cenario** | CN-BE-29 |
| **Massa** | MT-TENANT-PROFESSIONAL |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Tenant PROFESSIONAL com 15 usuarios ativos

#### Request

```http
PUT /admin/tenants/{tenant-id}
{
  "plano": "BASIC"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "validation_error",
  "message": "Uso atual (15 usuarios) excede limite do plano BASIC (5 usuarios)",
  "suggestion": "Remova 10 usuarios antes do downgrade"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 Bad Request
- [ ] Downgrade bloqueado
- [ ] Mensagem clara com sugestao

---

## Testes de Ativacao (UC05)

### TC-BE-24 - Ativar tenant com token valido

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-24 |
| **Cenario** | CN-BE-15 |
| **Massa** | MT-TENANT-PENDING |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Tenant com status=PENDING
- Token valido gerado ha menos de 48h

#### Request

```http
POST /tenants/activate/{activation-token}
Content-Type: application/json

{
  "password": "Admin@123456",
  "password_confirmation": "Admin@123456",
  "accept_terms": true
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "message": "Conta ativada com sucesso",
  "tenant": {
    "id": "uuid-tenant",
    "status": "ACTIVE"
  },
  "user": {
    "id": "uuid-new-admin",
    "email": "admin@tenant.com.br",
    "role": "Admin"
  }
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 OK
- [ ] Tenant status = ACTIVE
- [ ] Usuario Admin criado
- [ ] Senha hasheada com bcrypt
- [ ] Token invalidado

---

### TC-BE-25 - Rejeitar token expirado

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-25 |
| **Cenario** | CN-BE-31 |
| **Massa** | MT-TOKEN-EXPIRED |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Token gerado ha mais de 48 horas

#### Request

```http
POST /tenants/activate/{expired-token}
{
  "password": "Admin@123456",
  "password_confirmation": "Admin@123456",
  "accept_terms": true
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "token_expired",
  "message": "Link expirado. Solicite reenvio ao suporte."
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 Bad Request
- [ ] Ativacao rejeitada

---

### TC-BE-26 - Rejeitar ativacao de tenant ja ativo

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-26 |
| **Cenario** | CN-BE-32 |
| **Massa** | MT-TENANT-ACTIVE |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "already_active",
  "message": "Conta ja ativada. Faca login."
}
```

---

### TC-BE-27 - Validar forca da senha na ativacao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-27 |
| **Cenario** | CN-BE-33 |
| **Massa** | MT-TENANT-PENDING |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /tenants/activate/{token}
{
  "password": "123456",
  "password_confirmation": "123456",
  "accept_terms": true
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "weak_password",
  "message": "Senha deve conter no minimo 8 caracteres, 1 maiuscula, 1 numero e 1 caractere especial",
  "requirements_met": {
    "min_length": false,
    "uppercase": false,
    "number": true,
    "special_char": false
  }
}
```

---

## Testes de Validacoes Adicionais

### TC-BE-28 - CNPJ aceito sem formatacao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-28 |
| **Cenario** | CN-BE-39 |
| **Massa** | MT-TENANT-NEW-05 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /admin/tenants
{
  "cnpj": "98765432000199",  // Sem formatacao
  // ...
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 Created
- [ ] CNPJ validado
- [ ] Response retorna CNPJ formatado

---

### TC-BE-29 - Razao social no limite (200 caracteres)

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-29 |
| **Cenario** | CN-BE-35 |
| **Massa** | MT-TENANT-NEW-06 |
| **Prioridade** | Baixa |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /admin/tenants
{
  "razao_social": "A".repeat(200),  // Exatamente 200 caracteres
  // ...
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 Created
- [ ] Texto completo armazenado

---

### TC-BE-30 - Razao social acima do limite (201 caracteres)

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-30 |
| **Cenario** | CN-BE-36 |
| **Massa** | MT-INVALID-LONG |
| **Prioridade** | Baixa |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /admin/tenants
{
  "razao_social": "A".repeat(201),
  // ...
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "validation_error",
  "message": "Razao social deve conter no maximo 200 caracteres",
  "field": "razao_social"
}
```

---

### TC-BE-31 - Reenviar email de ativacao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-31 |
| **Cenario** | CN-BE-10 |
| **Massa** | MT-TENANT-PENDING |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /admin/tenants/{tenant-id}/resend-activation
Authorization: Bearer {super-admin-token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "message": "Email reenviado com sucesso",
  "email": "admin@tenant.com.br",
  "new_token_generated": true
}
```

#### Criterios de Aprovacao
- [ ] Novo token gerado
- [ ] Token anterior invalidado
- [ ] Email enviado

---

### TC-BE-32 - Bloquear reenvio para tenant ativo

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-32 |
| **Cenario** | CN-BE-34 |
| **Massa** | MT-TENANT-ACTIVE |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "already_active",
  "message": "Tenant ja foi ativado"
}
```

---

## Testes de Seguranca

### TC-BE-36 - Bloquear criacao sem autenticacao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-36 |
| **Cenario** | CN-BE-42 |
| **Massa** | N/A |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /admin/tenants
// SEM header Authorization
{
  "cnpj": "12.345.678/0001-01",
  // ...
}
```

#### Response Esperado

```http
HTTP/1.1 401 Unauthorized

{
  "error": "unauthorized",
  "message": "Autenticacao necessaria"
}
```

---

### TC-BE-37 - Bloquear criacao sem permissao Super Admin

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-37 |
| **Cenario** | CN-BE-43 |
| **Massa** | MT-USER-NORMAL |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Usuario comum autenticado (nao Super Admin)

#### Response Esperado

```http
HTTP/1.1 403 Forbidden

{
  "error": "forbidden",
  "message": "Acesso negado. Apenas Super Admin."
}
```

---

### TC-BE-38 - SQL Injection protegido

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-38 |
| **Cenario** | CN-BE-44 |
| **Massa** | MT-SQL-INJECTION |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /admin/tenants
{
  "cns": "CNS'; DROP TABLE tenants;--",
  // ...
}
```

#### Criterios de Aprovacao
- [ ] Query parametrizada previne injection
- [ ] Banco de dados intacto
- [ ] Tenant rejeitado ou criado com CNS literal

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC |
|---------------|---------|-------|-----|
| TC-BE-01 a TC-BE-05 | CN-BE-01 a CN-BE-05 | MT-TENANTS-ALL | UC01 |
| TC-BE-06 a TC-BE-15 | CN-BE-06 a CN-BE-24 | MT-TENANT-NEW-* | UC02 |
| TC-BE-16 a TC-BE-18 | CN-BE-11, CN-BE-25, CN-BE-26 | MT-TENANT-01 | UC03 |
| TC-BE-19 a TC-BE-23 | CN-BE-13, CN-BE-14, CN-BE-27 a CN-BE-29 | MT-TENANT-* | UC04 |
| TC-BE-24 a TC-BE-27 | CN-BE-15, CN-BE-31 a CN-BE-33 | MT-TENANT-PENDING | UC05 |
| TC-BE-31, TC-BE-32 | CN-BE-10, CN-BE-34 | MT-TENANT-PENDING | UC06 |
| TC-BE-36 a TC-BE-38 | CN-BE-42 a CN-BE-44 | - | Seguranca |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
