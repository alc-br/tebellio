# Casos de Teste Backend - RF007

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF007 - Suspensao de Tenant
**CN Relacionado:** CN-RF007-Backend
**MT Relacionado:** MT-RF007-Backend
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Suspensao | 8 | TC-BE-01 a TC-BE-08 |
| Reativacao | 5 | TC-BE-09 a TC-BE-13 |
| Bloqueio de Acesso | 6 | TC-BE-14 a TC-BE-19 |
| APIs durante Suspensao | 6 | TC-BE-20 a TC-BE-25 |
| Job de Arquivamento | 4 | TC-BE-26 a TC-BE-29 |
| **TOTAL** | **29** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 29 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de Suspensao (UC01)

### TC-BE-01 - Suspender tenant ativo com inadimplencia

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-01 |
| **Cenario** | CN-BE-01 |
| **Massa** | MT-TENANT-01, MT-SUPERADMIN-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- API rodando
- Super Admin autenticado
- Tenant MT-TENANT-01 com status ACTIVE
- 3 usuarios do tenant com sessoes ativas

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Autenticar Super Admin | MT-SUPERADMIN-01 | Token obtido |
| 2 | Suspender tenant | MT-TENANT-01 + payload | HTTP 200 |
| 3 | Verificar status | Query DB | status = SUSPENDED |
| 4 | Verificar campos de auditoria | Query DB | Campos preenchidos |
| 5 | Verificar sessoes | Redis/Cache | Sessoes invalidadas |
| 6 | Verificar email | Job queue | Email enfileirado |

#### Request

```http
POST /admin/tenants/550e8400-e29b-41d4-a716-446655440001/suspend
Authorization: Bearer {superadmin-token}
Content-Type: application/json

{
  "reason": "Inadimplencia",
  "notes": "Pagamento em atraso ha 90 dias. Notificado em 01/09/2025."
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": "550e8400-e29b-41d4-a716-446655440001",
  "status": "SUSPENDED",
  "suspended_at": "2025-12-01T14:30:00Z",
  "suspended_by": "550e8400-e29b-41d4-a716-446655440100",
  "suspension_reason": "Inadimplencia",
  "suspension_notes": "Pagamento em atraso ha 90 dias. Notificado em 01/09/2025.",
  "days_until_archival": 90,
  "message": "Tenant suspenso com sucesso"
}
```

#### Verificacao DB

```sql
SELECT
  id,
  status,
  suspended_at,
  suspended_by,
  suspension_reason,
  suspension_notes
FROM tenants
WHERE id = '550e8400-e29b-41d4-a716-446655440001';

-- Deve retornar:
-- status = 'SUSPENDED'
-- suspended_at = timestamp atual
-- suspended_by = uuid do super admin
-- suspension_reason = 'Inadimplencia'
```

#### Codigo de Teste (Jest + Supertest)

```javascript
describe('TC-BE-01 - Suspender tenant ativo', () => {
  let superAdminToken;
  let tenantId = '550e8400-e29b-41d4-a716-446655440001';

  beforeAll(async () => {
    // Autenticar Super Admin
    const authResponse = await request(app)
      .post('/auth/login')
      .send({
        email: 'superadmin@gednotarial.com.br',
        password: 'SuperAdmin@123'
      });

    superAdminToken = authResponse.body.access_token;

    // Garantir que tenant esta ativo
    await db.query(
      'UPDATE tenants SET status = $1 WHERE id = $2',
      ['ACTIVE', tenantId]
    );
  });

  it('deve suspender tenant com sucesso', async () => {
    const response = await request(app)
      .post(`/admin/tenants/${tenantId}/suspend`)
      .set('Authorization', `Bearer ${superAdminToken}`)
      .send({
        reason: 'Inadimplencia',
        notes: 'Pagamento em atraso ha 90 dias. Notificado em 01/09/2025.'
      });

    expect(response.status).toBe(200);
    expect(response.body.status).toBe('SUSPENDED');
    expect(response.body.suspension_reason).toBe('Inadimplencia');
    expect(response.body.suspended_at).toBeDefined();
    expect(response.body.days_until_archival).toBe(90);
  });

  it('deve atualizar status no banco de dados', async () => {
    const result = await db.query(
      'SELECT status, suspended_at, suspension_reason FROM tenants WHERE id = $1',
      [tenantId]
    );

    expect(result.rows[0].status).toBe('SUSPENDED');
    expect(result.rows[0].suspended_at).not.toBeNull();
    expect(result.rows[0].suspension_reason).toBe('Inadimplencia');
  });

  it('deve invalidar todas as sessoes ativas', async () => {
    // Verificar que tokens foram adicionados a blacklist
    const activeTokens = await redis.keys(`session:${tenantId}:*`);
    expect(activeTokens.length).toBe(0);
  });

  it('deve enfileirar email de notificacao', async () => {
    const jobs = await emailQueue.getJobs(['waiting', 'active']);
    const suspensionEmail = jobs.find(
      job => job.data.type === 'tenant_suspended' &&
             job.data.tenantId === tenantId
    );

    expect(suspensionEmail).toBeDefined();
    expect(suspensionEmail.data.to).toContain('@cartorio-teste.com.br');
  });

  it('deve registrar log de auditoria', async () => {
    const log = await db.query(
      `SELECT * FROM audit_logs
       WHERE event_type = 'TENANT_SUSPENDED'
       AND tenant_id = $1
       ORDER BY created_at DESC LIMIT 1`,
      [tenantId]
    );

    expect(log.rows.length).toBe(1);
    expect(log.rows[0].severity).toBe('ALTO');
    expect(log.rows[0].user_id).toBeDefined();
  });
});
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Status alterado para SUSPENDED no DB
- [ ] Campos de auditoria preenchidos (suspended_at, suspended_by)
- [ ] Todas as sessoes ativas invalidadas (3 sessoes)
- [ ] Email enfileirado com destinatario correto
- [ ] Log de auditoria criado com severity=ALTO
- [ ] Tempo de resposta < 1s

---

### TC-BE-02 - Tentar suspender sem motivo

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-02 |
| **Cenario** | CN-BE-11 |
| **Massa** | MT-TENANT-01, MT-SUPERADMIN-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /admin/tenants/550e8400-e29b-41d4-a716-446655440001/suspend
Authorization: Bearer {superadmin-token}
Content-Type: application/json

{
  "notes": "Apenas observacao sem motivo"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json

{
  "error": "validation_error",
  "message": "Campo reason e obrigatorio",
  "field": "reason"
}
```

#### Codigo de Teste

```javascript
describe('TC-BE-02 - Tentar suspender sem motivo', () => {
  it('deve rejeitar com 400 Bad Request', async () => {
    const response = await request(app)
      .post(`/admin/tenants/${tenantId}/suspend`)
      .set('Authorization', `Bearer ${superAdminToken}`)
      .send({
        notes: 'Apenas observacao sem motivo'
      });

    expect(response.status).toBe(400);
    expect(response.body.error).toBe('validation_error');
    expect(response.body.message).toContain('reason');
  });

  it('deve manter tenant com status ACTIVE', async () => {
    const result = await db.query(
      'SELECT status FROM tenants WHERE id = $1',
      [tenantId]
    );

    expect(result.rows[0].status).toBe('ACTIVE');
  });
});
```

---

### TC-BE-03 - Suspender com motivo "Outro" sem observacao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-03 |
| **Cenario** | CN-BE-12 |
| **Massa** | MT-TENANT-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /admin/tenants/{id}/suspend
Authorization: Bearer {superadmin-token}
Content-Type: application/json

{
  "reason": "Outro"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "validation_error",
  "message": "Observacao obrigatoria quando motivo e 'Outro'",
  "field": "notes"
}
```

#### Codigo de Teste

```javascript
describe('TC-BE-03 - Motivo Outro sem observacao', () => {
  it('deve rejeitar com validacao especifica', async () => {
    const response = await request(app)
      .post(`/admin/tenants/${tenantId}/suspend`)
      .set('Authorization', `Bearer ${superAdminToken}`)
      .send({
        reason: 'Outro'
      });

    expect(response.status).toBe(400);
    expect(response.body.message).toContain("Observacao obrigatoria");
  });
});
```

---

### TC-BE-04 - Tentar suspender tenant ja suspenso

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-04 |
| **Cenario** | CN-BE-13 |
| **Massa** | MT-TENANT-02 (suspenso) |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Tenant MT-TENANT-02 com status SUSPENDED

#### Request

```http
POST /admin/tenants/550e8400-e29b-41d4-a716-446655440002/suspend
Authorization: Bearer {superadmin-token}
Content-Type: application/json

{
  "reason": "Inadimplencia",
  "notes": "Teste"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "invalid_operation",
  "message": "Tenant ja esta suspenso",
  "current_status": "SUSPENDED",
  "suspended_since": "2025-10-15T10:00:00Z"
}
```

#### Codigo de Teste

```javascript
describe('TC-BE-04 - Suspender tenant ja suspenso', () => {
  const suspendedTenantId = '550e8400-e29b-41d4-a716-446655440002';

  beforeAll(async () => {
    // Garantir que tenant esta suspenso
    await db.query(
      `UPDATE tenants
       SET status = 'SUSPENDED',
           suspended_at = NOW() - INTERVAL '10 days'
       WHERE id = $1`,
      [suspendedTenantId]
    );
  });

  it('deve rejeitar operacao com 400', async () => {
    const response = await request(app)
      .post(`/admin/tenants/${suspendedTenantId}/suspend`)
      .set('Authorization', `Bearer ${superAdminToken}`)
      .send({
        reason: 'Inadimplencia',
        notes: 'Teste'
      });

    expect(response.status).toBe(400);
    expect(response.body.error).toBe('invalid_operation');
    expect(response.body.current_status).toBe('SUSPENDED');
  });
});
```

---

### TC-BE-05 - Suspender sem permissao de Super Admin

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-05 |
| **Cenario** | CN-BE-15 |
| **Massa** | MT-USER-COMMON-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /admin/tenants/{id}/suspend
Authorization: Bearer {regular-user-token}
Content-Type: application/json

{
  "reason": "Inadimplencia",
  "notes": "Teste"
}
```

#### Response Esperado

```http
HTTP/1.1 403 Forbidden

{
  "error": "forbidden",
  "message": "Acesso negado. Apenas Super Admin pode suspender tenants."
}
```

#### Codigo de Teste

```javascript
describe('TC-BE-05 - Suspender sem permissao', () => {
  let regularUserToken;

  beforeAll(async () => {
    const authResponse = await request(app)
      .post('/auth/login')
      .send({
        email: 'usuario@cartorio-teste.com.br',
        password: 'User@123'
      });

    regularUserToken = authResponse.body.access_token;
  });

  it('deve rejeitar com 403 Forbidden', async () => {
    const response = await request(app)
      .post(`/admin/tenants/${tenantId}/suspend`)
      .set('Authorization', `Bearer ${regularUserToken}`)
      .send({
        reason: 'Inadimplencia',
        notes: 'Teste'
      });

    expect(response.status).toBe(403);
    expect(response.body.message).toContain('Super Admin');
  });

  it('deve registrar tentativa no log', async () => {
    const log = await db.query(
      `SELECT * FROM security_logs
       WHERE event_type = 'UNAUTHORIZED_SUSPEND_ATTEMPT'
       ORDER BY created_at DESC LIMIT 1`
    );

    expect(log.rows.length).toBe(1);
    expect(log.rows[0].severity).toBe('CRITICO');
  });
});
```

---

## Testes de Reativacao (UC02)

### TC-BE-09 - Reativar tenant suspenso

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-09 |
| **Cenario** | CN-BE-07 |
| **Massa** | MT-TENANT-02, MT-SUPERADMIN-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Tenant suspenso ha 30 dias

#### Request

```http
POST /admin/tenants/550e8400-e29b-41d4-a716-446655440002/reactivate
Authorization: Bearer {superadmin-token}
Content-Type: application/json

{
  "notes": "Pagamento regularizado. Reativar acesso imediato."
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "id": "550e8400-e29b-41d4-a716-446655440002",
  "status": "ACTIVE",
  "reactivated_at": "2025-12-01T15:00:00Z",
  "reactivated_by": "550e8400-e29b-41d4-a716-446655440100",
  "days_suspended": 30,
  "message": "Tenant reativado com sucesso"
}
```

#### Codigo de Teste

```javascript
describe('TC-BE-09 - Reativar tenant suspenso', () => {
  const suspendedTenantId = '550e8400-e29b-41d4-a716-446655440002';

  beforeAll(async () => {
    // Garantir tenant suspenso ha 30 dias
    await db.query(
      `UPDATE tenants
       SET status = 'SUSPENDED',
           suspended_at = NOW() - INTERVAL '30 days',
           suspension_reason = 'Inadimplencia'
       WHERE id = $1`,
      [suspendedTenantId]
    );
  });

  it('deve reativar tenant com sucesso', async () => {
    const response = await request(app)
      .post(`/admin/tenants/${suspendedTenantId}/reactivate`)
      .set('Authorization', `Bearer ${superAdminToken}`)
      .send({
        notes: 'Pagamento regularizado. Reativar acesso imediato.'
      });

    expect(response.status).toBe(200);
    expect(response.body.status).toBe('ACTIVE');
    expect(response.body.days_suspended).toBe(30);
  });

  it('deve limpar campos de suspensao', async () => {
    const result = await db.query(
      `SELECT status, suspended_at, suspended_by,
              suspension_reason, suspension_notes
       FROM tenants WHERE id = $1`,
      [suspendedTenantId]
    );

    expect(result.rows[0].status).toBe('ACTIVE');
    expect(result.rows[0].suspended_at).toBeNull();
    expect(result.rows[0].suspended_by).toBeNull();
    expect(result.rows[0].suspension_reason).toBeNull();
    expect(result.rows[0].suspension_notes).toBeNull();
  });

  it('deve registrar dados de reativacao', async () => {
    const result = await db.query(
      'SELECT reactivated_at, reactivated_by FROM tenants WHERE id = $1',
      [suspendedTenantId]
    );

    expect(result.rows[0].reactivated_at).not.toBeNull();
    expect(result.rows[0].reactivated_by).toBeDefined();
  });

  it('deve enviar email de reativacao', async () => {
    const jobs = await emailQueue.getJobs(['waiting', 'active']);
    const reactivationEmail = jobs.find(
      job => job.data.type === 'tenant_reactivated'
    );

    expect(reactivationEmail).toBeDefined();
  });
});
```

---

### TC-BE-10 - Tentar reativar tenant nao suspenso

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-10 |
| **Cenario** | CN-BE-17 |
| **Massa** | MT-TENANT-01 (ativo) |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "invalid_operation",
  "message": "Apenas tenants suspensos podem ser reativados",
  "current_status": "ACTIVE"
}
```

---

## Testes de Bloqueio de Acesso (UC03)

### TC-BE-14 - Bloquear login de usuario de tenant suspenso

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-14 |
| **Cenario** | CN-BE-09 |
| **Massa** | MT-USER-SUSPENDED-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Usuario pertence a tenant com status SUSPENDED

#### Request

```http
POST /auth/login
Content-Type: application/json

{
  "email": "admin@cartorio-suspenso.com.br",
  "password": "Admin@123"
}
```

#### Response Esperado

```http
HTTP/1.1 403 Forbidden

{
  "error": "tenant_suspended",
  "message": "Acesso bloqueado. Seu cartorio esta temporariamente suspenso.",
  "support": {
    "email": "suporte@gednotarial.com.br",
    "phone": "(11) 9999-9999"
  },
  "suspended_since": "2025-10-15T10:00:00Z"
}
```

#### Codigo de Teste

```javascript
describe('TC-BE-14 - Bloquear login de tenant suspenso', () => {
  it('deve bloquear login com 403', async () => {
    const response = await request(app)
      .post('/auth/login')
      .send({
        email: 'admin@cartorio-suspenso.com.br',
        password: 'Admin@123'
      });

    expect(response.status).toBe(403);
    expect(response.body.error).toBe('tenant_suspended');
    expect(response.body.support).toBeDefined();
  });

  it('nao deve retornar token', async () => {
    const response = await request(app)
      .post('/auth/login')
      .send({
        email: 'admin@cartorio-suspenso.com.br',
        password: 'Admin@123'
      });

    expect(response.body.access_token).toBeUndefined();
    expect(response.body.refresh_token).toBeUndefined();
  });

  it('deve registrar tentativa de login', async () => {
    const log = await db.query(
      `SELECT * FROM login_attempts
       WHERE email = 'admin@cartorio-suspenso.com.br'
       ORDER BY created_at DESC LIMIT 1`
    );

    expect(log.rows.length).toBe(1);
    expect(log.rows[0].status).toBe('blocked_suspended_tenant');
  });
});
```

---

## Testes de APIs durante Suspensao (UC04 e UC05)

### TC-BE-20 - Permitir GET em tenant suspenso

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-20 |
| **Cenario** | CN-BE-10 |
| **Massa** | MT-TOKEN-SUSPENDED-TENANT |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Token valido de usuario de tenant suspenso

#### Request

```http
GET /api/v1/livros?page=1&pageSize=20
Authorization: Bearer {token-tenant-suspenso}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "items": [
    {
      "id": "uuid-livro-1",
      "numero": 1,
      "competencia": "NOTAS",
      "tipo": "ESCRITURAS"
    }
  ],
  "totalCount": 5
}
```

#### Codigo de Teste

```javascript
describe('TC-BE-20 - Permitir GET em tenant suspenso', () => {
  let suspendedTenantToken;

  beforeAll(async () => {
    // Criar token para tenant suspenso (bypass login para teste)
    suspendedTenantToken = generateTestToken({
      userId: 'uuid-user-suspended',
      tenantId: 'uuid-tenant-suspended',
      roles: ['Admin']
    });
  });

  it('deve permitir listagem GET', async () => {
    const response = await request(app)
      .get('/api/v1/livros?page=1&pageSize=20')
      .set('Authorization', `Bearer ${suspendedTenantToken}`);

    expect(response.status).toBe(200);
    expect(response.body.items).toBeDefined();
    expect(Array.isArray(response.body.items)).toBe(true);
  });

  it('deve aplicar filtro de tenant', async () => {
    const response = await request(app)
      .get('/api/v1/livros')
      .set('Authorization', `Bearer ${suspendedTenantToken}`);

    const items = response.body.items;
    items.forEach(item => {
      expect(item.tenant_id).toBe('uuid-tenant-suspended');
    });
  });
});
```

---

### TC-BE-21 - Bloquear POST em tenant suspenso

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-21 |
| **Cenario** | CN-BE-29 |
| **Massa** | MT-TOKEN-SUSPENDED-TENANT |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/v1/livros
Authorization: Bearer {token-tenant-suspenso}
Content-Type: application/json

{
  "numero": 100,
  "competencia": "NOTAS",
  "tipo": "ESCRITURAS"
}
```

#### Response Esperado

```http
HTTP/1.1 403 Forbidden

{
  "status": 403,
  "error": "Forbidden",
  "message": "Tenant suspenso. Operacoes de escrita bloqueadas.",
  "code": "TENANT_SUSPENDED",
  "support": "suporte@gednotarial.com.br"
}
```

#### Codigo de Teste

```javascript
describe('TC-BE-21 - Bloquear POST em tenant suspenso', () => {
  it('deve bloquear criacao com 403', async () => {
    const response = await request(app)
      .post('/api/v1/livros')
      .set('Authorization', `Bearer ${suspendedTenantToken}`)
      .send({
        numero: 100,
        competencia: 'NOTAS',
        tipo: 'ESCRITURAS'
      });

    expect(response.status).toBe(403);
    expect(response.body.code).toBe('TENANT_SUSPENDED');
  });

  it('nao deve criar recurso no banco', async () => {
    const countBefore = await db.query(
      'SELECT COUNT(*) FROM livros WHERE tenant_id = $1',
      ['uuid-tenant-suspended']
    );

    await request(app)
      .post('/api/v1/livros')
      .set('Authorization', `Bearer ${suspendedTenantToken}`)
      .send({
        numero: 100,
        competencia: 'NOTAS',
        tipo: 'ESCRITURAS'
      });

    const countAfter = await db.query(
      'SELECT COUNT(*) FROM livros WHERE tenant_id = $1',
      ['uuid-tenant-suspended']
    );

    expect(countAfter.rows[0].count).toBe(countBefore.rows[0].count);
  });

  it('deve registrar log de tentativa bloqueada', async () => {
    const log = await db.query(
      `SELECT * FROM api_logs
       WHERE tenant_id = $1
       AND method = 'POST'
       AND status_code = 403
       ORDER BY created_at DESC LIMIT 1`,
      ['uuid-tenant-suspended']
    );

    expect(log.rows.length).toBe(1);
  });
});
```

---

### TC-BE-22 - Bloquear PUT em tenant suspenso

Similar ao TC-BE-21, mas com metodo PUT.

---

### TC-BE-23 - Bloquear DELETE em tenant suspenso

Similar ao TC-BE-21, mas com metodo DELETE.

---

### TC-BE-24 - Bloquear upload em tenant suspenso

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-24 |
| **Cenario** | CN-BE-32 |
| **Prioridade** | Critica |

#### Request

```http
POST /api/v1/documentos/upload
Authorization: Bearer {token-tenant-suspenso}
Content-Type: multipart/form-data

[arquivo.pdf]
```

#### Response Esperado

```http
HTTP/1.1 403 Forbidden

{
  "error": "Forbidden",
  "message": "Tenant suspenso. Upload bloqueado.",
  "code": "TENANT_SUSPENDED"
}
```

---

## Testes de Job de Arquivamento (UC06)

### TC-BE-26 - Job identifica tenants elegiveis

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-26 |
| **Cenario** | CN-BE-36 |
| **Massa** | MT-TENANT-ARCHIVAL |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- 3 tenants suspensos: 89 dias, 91 dias, 100 dias

#### Codigo de Teste

```javascript
describe('TC-BE-26 - Job identifica tenants elegiveis', () => {
  beforeAll(async () => {
    // Setup: 3 tenants com diferentes tempos de suspensao
    await db.query(`
      INSERT INTO tenants (id, nome, status, suspended_at) VALUES
      ('tenant-89d', 'Tenant 89 dias', 'SUSPENDED', NOW() - INTERVAL '89 days'),
      ('tenant-91d', 'Tenant 91 dias', 'SUSPENDED', NOW() - INTERVAL '91 days'),
      ('tenant-100d', 'Tenant 100 dias', 'SUSPENDED', NOW() - INTERVAL '100 days')
    `);
  });

  it('deve identificar apenas tenants com 90+ dias', async () => {
    const archivalJob = new ArchivalJob();
    const eligibleTenants = await archivalJob.findEligibleTenants();

    expect(eligibleTenants.length).toBe(2);
    expect(eligibleTenants.map(t => t.id)).toContain('tenant-91d');
    expect(eligibleTenants.map(t => t.id)).toContain('tenant-100d');
    expect(eligibleTenants.map(t => t.id)).not.toContain('tenant-89d');
  });

  it('deve enviar notificacao ao Super Admin', async () => {
    const archivalJob = new ArchivalJob();
    await archivalJob.run();

    const jobs = await emailQueue.getJobs(['waiting']);
    const notification = jobs.find(
      job => job.data.type === 'archival_notification'
    );

    expect(notification).toBeDefined();
    expect(notification.data.tenantsCount).toBe(2);
  });

  afterAll(async () => {
    await db.query(`DELETE FROM tenants WHERE id IN ('tenant-89d', 'tenant-91d', 'tenant-100d')`);
  });
});
```

---

### TC-BE-27 - Arquivamento apos periodo de contestacao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-27 |
| **Cenario** | CN-BE-38 |
| **Prioridade** | Critica |

#### Codigo de Teste

```javascript
describe('TC-BE-27 - Arquivamento completo', () => {
  const tenantToArchive = 'tenant-97d';

  beforeAll(async () => {
    // Tenant suspenso ha 97 dias (90 + 7 contestacao)
    await db.query(`
      INSERT INTO tenants (id, nome, status, suspended_at, archival_notified_at) VALUES
      ('${tenantToArchive}', 'Tenant para arquivar', 'SUSPENDED',
       NOW() - INTERVAL '97 days', NOW() - INTERVAL '7 days')
    `);

    // Criar alguns documentos
    await db.query(`
      INSERT INTO documentos (id, tenant_id, nome, path) VALUES
      ('doc-1', '${tenantToArchive}', 'documento1.pdf', '/storage/doc1.pdf'),
      ('doc-2', '${tenantToArchive}', 'documento2.pdf', '/storage/doc2.pdf')
    `);
  });

  it('deve mover documentos para cold storage', async () => {
    const archivalJob = new ArchivalJob();
    await archivalJob.archiveTenant(tenantToArchive);

    // Verificar se arquivos foram movidos
    const movedFiles = await s3.listObjects({
      Bucket: 'cold-storage',
      Prefix: `archived/${tenantToArchive}/`
    });

    expect(movedFiles.Contents.length).toBe(2);
  });

  it('deve alterar status para CANCELLED', async () => {
    const result = await db.query(
      'SELECT status, archived_at FROM tenants WHERE id = $1',
      [tenantToArchive]
    );

    expect(result.rows[0].status).toBe('CANCELLED');
    expect(result.rows[0].archived_at).not.toBeNull();
  });

  it('deve manter logs de auditoria', async () => {
    const logs = await db.query(
      'SELECT COUNT(*) FROM audit_logs WHERE tenant_id = $1',
      [tenantToArchive]
    );

    expect(parseInt(logs.rows[0].count)).toBeGreaterThan(0);
  });

  it('deve enviar relatorio ao Super Admin', async () => {
    const jobs = await emailQueue.getJobs(['waiting']);
    const report = jobs.find(
      job => job.data.type === 'archival_report' &&
             job.data.tenantId === tenantToArchive
    );

    expect(report).toBeDefined();
  });
});
```

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC | Prioridade |
|---------------|---------|-------|-----|------------|
| TC-BE-01 | CN-BE-01 | MT-TENANT-01 | UC01 | Critica |
| TC-BE-02 | CN-BE-11 | MT-TENANT-01 | UC01 | Critica |
| TC-BE-03 | CN-BE-12 | MT-TENANT-01 | UC01 | Alta |
| TC-BE-04 | CN-BE-13 | MT-TENANT-02 | UC01 | Alta |
| TC-BE-05 | CN-BE-15 | MT-USER-COMMON | UC01 | Critica |
| TC-BE-09 | CN-BE-07 | MT-TENANT-02 | UC02 | Critica |
| TC-BE-10 | CN-BE-17 | MT-TENANT-01 | UC02 | Alta |
| TC-BE-14 | CN-BE-09 | MT-USER-SUSPENDED | UC03 | Critica |
| TC-BE-20 | CN-BE-10 | MT-TOKEN-SUSPENDED | UC04 | Critica |
| TC-BE-21 | CN-BE-29 | MT-TOKEN-SUSPENDED | UC05 | Critica |
| TC-BE-26 | CN-BE-36 | MT-TENANT-ARCHIVAL | UC06 | Alta |
| TC-BE-27 | CN-BE-38 | MT-TENANT-ARCHIVAL | UC06 | Critica |

---

## Resultados de Execucao

### Execucao: [DATA]

| Caso de Teste | Status | Tempo | Observacao |
|---------------|--------|-------|------------|
| TC-BE-01 | - | - | - |
| TC-BE-02 | - | - | - |
| TC-BE-03 | - | - | - |
| TC-BE-04 | - | - | - |
| TC-BE-05 | - | - | - |
| TC-BE-09 | - | - | - |
| TC-BE-10 | - | - | - |
| TC-BE-14 | - | - | - |
| TC-BE-20 | - | - | - |
| TC-BE-21 | - | - | - |
| TC-BE-26 | - | - | - |
| TC-BE-27 | - | - | - |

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
