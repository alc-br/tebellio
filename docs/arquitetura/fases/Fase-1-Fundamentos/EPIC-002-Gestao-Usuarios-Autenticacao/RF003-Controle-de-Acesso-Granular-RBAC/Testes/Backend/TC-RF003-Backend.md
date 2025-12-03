# Casos de Teste Backend - RF003

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF003 - Controle de Acesso Granular (RBAC)
**CN Relacionado:** CN-RF003-Backend
**MT Relacionado:** MT-RF003-Backend
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Gestao de Perfis | 12 | TC-BE-01 a TC-BE-12 |
| Atribuicao de Perfis | 8 | TC-BE-13 a TC-BE-20 |
| Verificacao de Permissoes | 10 | TC-BE-21 a TC-BE-30 |
| Seguranca Cross-Tenant | 8 | TC-BE-31 a TC-BE-38 |
| Auditoria e Logs | 4 | TC-BE-39 a TC-BE-42 |
| **TOTAL** | **42** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 42 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de Gestao de Perfis (UC01, UC02)

### TC-BE-01 - Listar perfis do tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-01 |
| **Cenario** | CN-BE-01 |
| **Massa** | MT-ROLE-01, MT-ROLE-02 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- API rodando
- Admin autenticado no Tenant A
- Perfis MT-ROLE-01 e MT-ROLE-02 cadastrados

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Obter token admin | MT-USER-ADMIN-01 | Token valido |
| 2 | GET /api/roles | Authorization: Bearer {token} | HTTP 200 |
| 3 | Verificar quantidade | - | Exatamente 7 perfis (5 padrao + 2 custom) |
| 4 | Verificar tenant_id | - | Todos do Tenant A |

#### Request

```http
GET /api/roles?page=1&pageSize=20
Authorization: Bearer eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...
```

#### Response Esperado

```json
{
  "items": [
    {
      "id": "uuid-role-admin",
      "nome": "Administrador",
      "descricao": "Acesso total ao sistema",
      "is_system": true,
      "status": "ATIVO",
      "usuarios_count": 2,
      "permissions_count": 18,
      "created_at": "2024-01-01T00:00:00Z"
    },
    {
      "id": "uuid-role-escrevente",
      "nome": "Escrevente",
      "descricao": "Operacoes de lavratura",
      "is_system": true,
      "status": "ATIVO",
      "usuarios_count": 5,
      "permissions_count": 10,
      "created_at": "2024-01-01T00:00:00Z"
    },
    // ... outros perfis
  ],
  "totalCount": 7,
  "page": 1,
  "pageSize": 20
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Todos os perfis sao do Tenant A
- [ ] Perfis padrao visiveis
- [ ] Perfis customizados visiveis
- [ ] Nenhum perfil do Tenant B
- [ ] Tempo de resposta < 500ms

#### Codigo do Teste (Jest + Supertest)

```javascript
describe('GET /api/roles', () => {
  let adminToken;

  beforeAll(async () => {
    // Setup: Login como admin
    const loginRes = await request(app)
      .post('/auth/login')
      .send({
        email: 'admin@cartorio-a.com.br',
        password: 'Admin@123'
      });
    adminToken = loginRes.body.access_token;
  });

  it('TC-BE-01: deve listar perfis do tenant', async () => {
    const response = await request(app)
      .get('/api/roles')
      .set('Authorization', `Bearer ${adminToken}`)
      .query({ page: 1, pageSize: 20 });

    expect(response.status).toBe(200);
    expect(response.body.items).toBeInstanceOf(Array);
    expect(response.body.totalCount).toBe(7); // 5 padrao + 2 custom

    // Verificar que todos sao do mesmo tenant
    const tenantIds = response.body.items.map(r => r.tenant_id);
    const uniqueTenants = [...new Set(tenantIds)];
    expect(uniqueTenants).toHaveLength(1);

    // Verificar estrutura dos perfis
    const firstRole = response.body.items[0];
    expect(firstRole).toHaveProperty('id');
    expect(firstRole).toHaveProperty('nome');
    expect(firstRole).toHaveProperty('is_system');
    expect(firstRole).toHaveProperty('usuarios_count');
  });
});
```

---

### TC-BE-02 - Criar perfil customizado

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-02 |
| **Cenario** | CN-BE-05 |
| **Massa** | MT-USER-ADMIN-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Obter token admin | MT-USER-ADMIN-01 | Token valido |
| 2 | POST /api/roles | Body com perfil | HTTP 201 |
| 3 | Verificar tenant_id | - | tenant_id = Tenant A |
| 4 | Verificar permissoes | - | Permissoes corretas |
| 5 | GET /api/roles/{id} | - | Perfil retornado |

#### Request

```http
POST /api/roles
Authorization: Bearer eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...
Content-Type: application/json

{
  "nome": "Auxiliar Administrativo",
  "descricao": "Suporte administrativo com acesso limitado",
  "permissions": [
    "livros.visualizar",
    "atos.visualizar",
    "documentos.visualizar",
    "documentos.download"
  ]
}
```

#### Response Esperado

```json
{
  "id": "uuid-novo-role",
  "tenant_id": "550e8400-e29b-41d4-a716-446655440000",
  "nome": "Auxiliar Administrativo",
  "descricao": "Suporte administrativo com acesso limitado",
  "is_system": false,
  "status": "ATIVO",
  "permissions": [
    {
      "id": "uuid-perm-1",
      "code": "livros.visualizar",
      "modulo": "Livros",
      "descricao": "Visualizar livros"
    },
    {
      "id": "uuid-perm-2",
      "code": "atos.visualizar",
      "modulo": "Atos",
      "descricao": "Visualizar atos"
    },
    // ... outras permissoes
  ],
  "created_at": "2025-12-01T10:00:00Z"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 retornado
- [ ] tenant_id injetado do token
- [ ] is_system = false
- [ ] Permissoes associadas corretamente
- [ ] Log de auditoria registrado

#### Codigo do Teste

```javascript
describe('POST /api/roles', () => {
  let adminToken;

  beforeAll(async () => {
    const loginRes = await request(app)
      .post('/auth/login')
      .send({
        email: 'admin@cartorio-a.com.br',
        password: 'Admin@123'
      });
    adminToken = loginRes.body.access_token;
  });

  it('TC-BE-02: deve criar perfil customizado', async () => {
    const roleData = {
      nome: 'Auxiliar Administrativo',
      descricao: 'Suporte administrativo com acesso limitado',
      permissions: [
        'livros.visualizar',
        'atos.visualizar',
        'documentos.visualizar',
        'documentos.download'
      ]
    };

    const response = await request(app)
      .post('/api/roles')
      .set('Authorization', `Bearer ${adminToken}`)
      .send(roleData);

    expect(response.status).toBe(201);
    expect(response.body.nome).toBe(roleData.nome);
    expect(response.body.is_system).toBe(false);
    expect(response.body.status).toBe('ATIVO');
    expect(response.body.permissions).toHaveLength(4);
    expect(response.body.tenant_id).toBeTruthy();

    // Verificar permissoes
    const permissionCodes = response.body.permissions.map(p => p.code);
    expect(permissionCodes).toEqual(expect.arrayContaining(roleData.permissions));

    // Verificar log de auditoria
    const logs = await db.query(
      'SELECT * FROM audit_logs WHERE event_type = $1 AND resource_id = $2',
      ['ROLE_CREATED', response.body.id]
    );
    expect(logs.rows).toHaveLength(1);
  });
});
```

---

### TC-BE-03 - Criar perfil com nome duplicado

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-03 |
| **Cenario** | CN-BE-17 |
| **Massa** | MT-USER-ADMIN-01, MT-ROLE-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/roles
Authorization: Bearer {admin-token}
Content-Type: application/json

{
  "nome": "Escrevente",
  "descricao": "Tentativa de duplicar",
  "permissions": ["livros.visualizar"]
}
```

#### Response Esperado

```json
{
  "error": "conflict",
  "message": "Ja existe perfil com este nome",
  "field": "nome"
}
```

#### Codigo do Teste

```javascript
it('TC-BE-03: deve rejeitar nome duplicado', async () => {
  const roleData = {
    nome: 'Escrevente', // Nome ja existente
    descricao: 'Tentativa de duplicar',
    permissions: ['livros.visualizar']
  };

  const response = await request(app)
    .post('/api/roles')
    .set('Authorization', `Bearer ${adminToken}`)
    .send(roleData);

  expect(response.status).toBe(409);
  expect(response.body.error).toBe('conflict');
  expect(response.body.message).toContain('Ja existe perfil');

  // Verificar que nenhum perfil foi criado
  const roles = await db.query(
    'SELECT COUNT(*) FROM roles WHERE nome = $1 AND tenant_id = $2',
    ['Escrevente', tenantId]
  );
  expect(parseInt(roles.rows[0].count)).toBe(1); // Apenas o original
});
```

---

### TC-BE-04 - Criar perfil sem permissoes

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-04 |
| **Cenario** | CN-BE-18 |
| **Massa** | MT-USER-ADMIN-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/roles
Authorization: Bearer {admin-token}
Content-Type: application/json

{
  "nome": "Perfil Vazio",
  "descricao": "Sem permissoes",
  "permissions": []
}
```

#### Response Esperado

```json
{
  "error": "bad_request",
  "message": "Selecione ao menos uma permissao",
  "field": "permissions"
}
```

#### Codigo do Teste

```javascript
it('TC-BE-04: deve rejeitar perfil sem permissoes', async () => {
  const roleData = {
    nome: 'Perfil Vazio',
    descricao: 'Sem permissoes',
    permissions: []
  };

  const response = await request(app)
    .post('/api/roles')
    .set('Authorization', `Bearer ${adminToken}`)
    .send(roleData);

  expect(response.status).toBe(400);
  expect(response.body.message).toContain('ao menos uma permissao');
});
```

---

### TC-BE-05 - Editar permissoes do perfil

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-05 |
| **Cenario** | CN-BE-08 |
| **Massa** | MT-USER-ADMIN-01, MT-ROLE-02 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Perfil customizado MT-ROLE-02 existe
- Perfil possui 3 usuarios vinculados

#### Request

```http
PUT /api/roles/550e8400-e29b-41d4-a716-446655440210
Authorization: Bearer {admin-token}
Content-Type: application/json

{
  "permissions": [
    "livros.visualizar",
    "atos.visualizar",
    "atos.editar",
    "documentos.visualizar"
  ]
}
```

#### Response Esperado

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440210",
  "nome": "Auxiliar Operacional",
  "permissions": [
    {
      "code": "livros.visualizar",
      "modulo": "Livros"
    },
    {
      "code": "atos.visualizar",
      "modulo": "Atos"
    },
    {
      "code": "atos.editar",
      "modulo": "Atos"
    },
    {
      "code": "documentos.visualizar",
      "modulo": "Documentos"
    }
  ],
  "usuarios_afetados": 3,
  "updated_at": "2025-12-01T10:05:00Z"
}
```

#### Codigo do Teste

```javascript
it('TC-BE-05: deve editar permissoes do perfil', async () => {
  const roleId = '550e8400-e29b-41d4-a716-446655440210';

  // Obter permissoes antigas
  const oldRole = await request(app)
    .get(`/api/roles/${roleId}`)
    .set('Authorization', `Bearer ${adminToken}`);

  const newPermissions = [
    'livros.visualizar',
    'atos.visualizar',
    'atos.editar',
    'documentos.visualizar'
  ];

  const response = await request(app)
    .put(`/api/roles/${roleId}`)
    .set('Authorization', `Bearer ${adminToken}`)
    .send({ permissions: newPermissions });

  expect(response.status).toBe(200);
  expect(response.body.permissions).toHaveLength(4);

  const permCodes = response.body.permissions.map(p => p.code);
  expect(permCodes).toEqual(expect.arrayContaining(newPermissions));

  // Verificar que cache foi invalidado
  const cacheKeys = await redis.keys(`user:*:permissions`);
  expect(cacheKeys).toHaveLength(0); // Cache limpo

  // Verificar log de auditoria
  const logs = await db.query(
    'SELECT * FROM audit_logs WHERE event_type = $1 AND resource_id = $2',
    ['ROLE_UPDATED', roleId]
  );
  expect(logs.rows[0].metadata.old_permissions).toBeDefined();
  expect(logs.rows[0].metadata.new_permissions).toBeDefined();
});
```

---

### TC-BE-06 - Editar perfil de sistema

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-06 |
| **Cenario** | CN-BE-21 |
| **Massa** | MT-USER-ADMIN-01, MT-ROLE-ADMIN |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PUT /api/roles/550e8400-e29b-41d4-a716-446655440200
Authorization: Bearer {admin-token}
Content-Type: application/json

{
  "permissions": ["livros.visualizar"]
}
```

#### Response Esperado

```json
{
  "error": "forbidden",
  "message": "Perfil de sistema nao pode ser alterado"
}
```

#### Codigo do Teste

```javascript
it('TC-BE-06: deve rejeitar edicao de perfil de sistema', async () => {
  const systemRoleId = '550e8400-e29b-41d4-a716-446655440200'; // Administrador

  const response = await request(app)
    .put(`/api/roles/${systemRoleId}`)
    .set('Authorization', `Bearer ${adminToken}`)
    .send({ permissions: ['livros.visualizar'] });

  expect(response.status).toBe(403);
  expect(response.body.message).toContain('sistema nao pode ser alterado');

  // Verificar que perfil nao foi modificado
  const role = await db.query('SELECT * FROM roles WHERE id = $1', [systemRoleId]);
  expect(role.rows[0].is_system).toBe(true);
});
```

---

### TC-BE-07 - Excluir perfil sem usuarios

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-07 |
| **Cenario** | CN-BE-11 |
| **Massa** | MT-USER-ADMIN-01, MT-ROLE-03 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Perfil MT-ROLE-03 existe
- Perfil nao possui usuarios vinculados

#### Request

```http
DELETE /api/roles/550e8400-e29b-41d4-a716-446655440211
Authorization: Bearer {admin-token}
```

#### Response Esperado

```http
HTTP/1.1 204 No Content
```

#### Codigo do Teste

```javascript
it('TC-BE-07: deve excluir perfil sem usuarios', async () => {
  const roleId = '550e8400-e29b-41d4-a716-446655440211';

  // Verificar que perfil existe
  const roleBefore = await db.query('SELECT * FROM roles WHERE id = $1', [roleId]);
  expect(roleBefore.rows).toHaveLength(1);

  const response = await request(app)
    .delete(`/api/roles/${roleId}`)
    .set('Authorization', `Bearer ${adminToken}`);

  expect(response.status).toBe(204);

  // Verificar que perfil foi removido
  const roleAfter = await db.query('SELECT * FROM roles WHERE id = $1', [roleId]);
  expect(roleAfter.rows).toHaveLength(0);

  // Verificar log de auditoria
  const logs = await db.query(
    'SELECT * FROM audit_logs WHERE event_type = $1 AND resource_id = $2',
    ['ROLE_DELETED', roleId]
  );
  expect(logs.rows).toHaveLength(1);
});
```

---

### TC-BE-08 - Excluir perfil em uso

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-08 |
| **Cenario** | CN-BE-24 |
| **Massa** | MT-USER-ADMIN-01, MT-ROLE-02 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Perfil MT-ROLE-02 possui 3 usuarios

#### Request

```http
DELETE /api/roles/550e8400-e29b-41d4-a716-446655440210
Authorization: Bearer {admin-token}
```

#### Response Esperado

```json
{
  "error": "conflict",
  "message": "Perfil possui 3 usuarios vinculados. Reatribua-os antes de excluir.",
  "usuarios_count": 3
}
```

#### Codigo do Teste

```javascript
it('TC-BE-08: deve rejeitar exclusao de perfil em uso', async () => {
  const roleId = '550e8400-e29b-41d4-a716-446655440210';

  const response = await request(app)
    .delete(`/api/roles/${roleId}`)
    .set('Authorization', `Bearer ${adminToken}`);

  expect(response.status).toBe(409);
  expect(response.body.message).toContain('usuarios vinculados');
  expect(response.body.usuarios_count).toBe(3);

  // Verificar que perfil ainda existe
  const role = await db.query('SELECT * FROM roles WHERE id = $1', [roleId]);
  expect(role.rows).toHaveLength(1);
});
```

---

## Testes de Atribuicao de Perfis (UC05)

### TC-BE-13 - Atribuir perfil em uma competencia

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-13 |
| **Cenario** | CN-BE-12 |
| **Massa** | MT-USER-ADMIN-01, MT-USER-02, MT-ROLE-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PUT /api/users/550e8400-e29b-41d4-a716-446655440020/roles
Authorization: Bearer {admin-token}
Content-Type: application/json

{
  "roles": {
    "NOTAS": "550e8400-e29b-41d4-a716-446655440201"
  }
}
```

#### Response Esperado

```json
{
  "user_id": "550e8400-e29b-41d4-a716-446655440020",
  "roles": {
    "NOTAS": {
      "role_id": "550e8400-e29b-41d4-a716-446655440201",
      "role_name": "Escrevente",
      "permissions": [
        "livros.visualizar",
        "livros.criar",
        "atos.visualizar",
        "atos.lavrar"
      ]
    }
  },
  "updated_at": "2025-12-01T10:10:00Z"
}
```

#### Codigo do Teste

```javascript
describe('PUT /api/users/:userId/roles', () => {
  it('TC-BE-13: deve atribuir perfil em uma competencia', async () => {
    const userId = '550e8400-e29b-41d4-a716-446655440020';
    const roleId = '550e8400-e29b-41d4-a716-446655440201'; // Escrevente

    const response = await request(app)
      .put(`/api/users/${userId}/roles`)
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        roles: {
          NOTAS: roleId
        }
      });

    expect(response.status).toBe(200);
    expect(response.body.roles.NOTAS).toBeDefined();
    expect(response.body.roles.NOTAS.role_id).toBe(roleId);
    expect(response.body.roles.NOTAS.permissions).toBeInstanceOf(Array);

    // Verificar no banco
    const userRoles = await db.query(
      'SELECT * FROM user_roles WHERE user_id = $1 AND competencia = $2',
      [userId, 'NOTAS']
    );
    expect(userRoles.rows).toHaveLength(1);
    expect(userRoles.rows[0].role_id).toBe(roleId);

    // Verificar cache invalidado
    const cacheKey = `user:${userId}:permissions`;
    const cached = await redis.get(cacheKey);
    expect(cached).toBeNull();
  });
});
```

---

### TC-BE-14 - Atribuir perfis em multiplas competencias

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-14 |
| **Cenario** | CN-BE-13 |
| **Massa** | MT-USER-ADMIN-01, MT-USER-02 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PUT /api/users/550e8400-e29b-41d4-a716-446655440020/roles
Authorization: Bearer {admin-token}
Content-Type: application/json

{
  "roles": {
    "NOTAS": "550e8400-e29b-41d4-a716-446655440201",
    "CIVIL": "550e8400-e29b-41d4-a716-446655440202",
    "RTD": "550e8400-e29b-41d4-a716-446655440203"
  }
}
```

#### Codigo do Teste

```javascript
it('TC-BE-14: deve atribuir perfis em multiplas competencias', async () => {
  const userId = '550e8400-e29b-41d4-a716-446655440020';
  const roles = {
    NOTAS: '550e8400-e29b-41d4-a716-446655440201', // Escrevente
    CIVIL: '550e8400-e29b-41d4-a716-446655440202', // Atendente
    RTD: '550e8400-e29b-41d4-a716-446655440203'    // Consulta
  };

  const response = await request(app)
    .put(`/api/users/${userId}/roles`)
    .set('Authorization', `Bearer ${adminToken}`)
    .send({ roles });

  expect(response.status).toBe(200);
  expect(Object.keys(response.body.roles)).toHaveLength(3);

  // Verificar cada competencia
  expect(response.body.roles.NOTAS.role_name).toBe('Escrevente');
  expect(response.body.roles.CIVIL.role_name).toBe('Atendente');
  expect(response.body.roles.RTD.role_name).toBe('Consulta');

  // Verificar no banco
  const userRoles = await db.query(
    'SELECT * FROM user_roles WHERE user_id = $1',
    [userId]
  );
  expect(userRoles.rows).toHaveLength(3);
});
```

---

### TC-BE-15 - Remover perfil de competencia

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-15 |
| **Cenario** | CN-BE-14 |
| **Massa** | MT-USER-ADMIN-01, MT-USER-03 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PUT /api/users/550e8400-e29b-41d4-a716-446655440021/roles
Authorization: Bearer {admin-token}
Content-Type: application/json

{
  "roles": {
    "NOTAS": "550e8400-e29b-41d4-a716-446655440201",
    "CIVIL": null
  }
}
```

#### Codigo do Teste

```javascript
it('TC-BE-15: deve remover perfil de competencia', async () => {
  const userId = '550e8400-e29b-41d4-a716-446655440021';

  // Setup: Usuario tem perfil em NOTAS e CIVIL
  await db.query(
    'INSERT INTO user_roles (user_id, competencia, role_id) VALUES ($1, $2, $3)',
    [userId, 'CIVIL', '550e8400-e29b-41d4-a716-446655440202']
  );

  const response = await request(app)
    .put(`/api/users/${userId}/roles`)
    .set('Authorization', `Bearer ${adminToken}`)
    .send({
      roles: {
        NOTAS: '550e8400-e29b-41d4-a716-446655440201',
        CIVIL: null // Remover
      }
    });

  expect(response.status).toBe(200);
  expect(response.body.roles.NOTAS).toBeDefined();
  expect(response.body.roles.CIVIL).toBeUndefined();

  // Verificar no banco
  const civilRole = await db.query(
    'SELECT * FROM user_roles WHERE user_id = $1 AND competencia = $2',
    [userId, 'CIVIL']
  );
  expect(civilRole.rows).toHaveLength(0);
});
```

---

### TC-BE-16 - Rejeitar atribuicao sem competencias

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-16 |
| **Cenario** | CN-BE-25 |
| **Massa** | MT-USER-ADMIN-01, MT-USER-02 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PUT /api/users/550e8400-e29b-41d4-a716-446655440020/roles
Authorization: Bearer {admin-token}
Content-Type: application/json

{
  "roles": {}
}
```

#### Response Esperado

```json
{
  "error": "bad_request",
  "message": "Usuario deve ter perfil em pelo menos uma competencia"
}
```

#### Codigo do Teste

```javascript
it('TC-BE-16: deve rejeitar atribuicao sem competencias', async () => {
  const userId = '550e8400-e29b-41d4-a716-446655440020';

  const response = await request(app)
    .put(`/api/users/${userId}/roles`)
    .set('Authorization', `Bearer ${adminToken}`)
    .send({ roles: {} });

  expect(response.status).toBe(400);
  expect(response.body.message).toContain('pelo menos uma competencia');
});
```

---

### TC-BE-17 - Rejeitar auto-rebaixamento de admin

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-17 |
| **Cenario** | CN-BE-26 |
| **Massa** | MT-USER-ADMIN-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PUT /api/users/550e8400-e29b-41d4-a716-446655440010/roles
Authorization: Bearer {admin-token}
Content-Type: application/json

{
  "roles": {
    "NOTAS": "550e8400-e29b-41d4-a716-446655440201"
  }
}
```

#### Response Esperado

```json
{
  "error": "forbidden",
  "message": "Nao e possivel rebaixar seu proprio perfil"
}
```

#### Codigo do Teste

```javascript
it('TC-BE-17: deve rejeitar auto-rebaixamento de admin', async () => {
  // Token do proprio admin
  const adminUserId = '550e8400-e29b-41d4-a716-446655440010';

  const response = await request(app)
    .put(`/api/users/${adminUserId}/roles`)
    .set('Authorization', `Bearer ${adminToken}`)
    .send({
      roles: {
        NOTAS: '550e8400-e29b-41d4-a716-446655440201' // Nao e Admin
      }
    });

  expect(response.status).toBe(403);
  expect(response.body.message).toContain('proprio perfil');

  // Verificar que perfil nao mudou
  const userRoles = await db.query(
    'SELECT * FROM user_roles WHERE user_id = $1',
    [adminUserId]
  );
  const hasAdmin = userRoles.rows.some(
    r => r.role_id === '550e8400-e29b-41d4-a716-446655440200'
  );
  expect(hasAdmin).toBe(true);
});
```

---

## Testes de Verificacao de Permissoes (UC06)

### TC-BE-21 - Verificar permissao concedida

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-21 |
| **Cenario** | CN-BE-15 |
| **Massa** | MT-USER-03 (Escrevente) |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Usuario MT-USER-03 possui perfil Escrevente em NOTAS
- Escrevente tem permissao "atos.lavrar"

#### Request

```http
POST /api/atos
Authorization: Bearer {token-escrevente}
Content-Type: application/json

{
  "livro_id": "uuid-livro-notas",
  "tipo": "ESCRITURA",
  "partes": [...]
}
```

#### Response Esperado

```http
HTTP/1.1 201 Created
```

#### Codigo do Teste

```javascript
describe('Middleware de Permissoes', () => {
  it('TC-BE-21: deve permitir acesso com permissao', async () => {
    // Login como escrevente
    const loginRes = await request(app)
      .post('/auth/login')
      .send({
        email: 'escrevente@cartorio-a.com.br',
        password: 'Senha@123'
      });
    const escreventeToken = loginRes.body.access_token;

    // Tentar criar ato (requer atos.lavrar)
    const response = await request(app)
      .post('/api/atos')
      .set('Authorization', `Bearer ${escreventeToken}`)
      .send({
        livro_id: '550e8400-e29b-41d4-a716-446655440100',
        tipo: 'ESCRITURA',
        partes: [
          { nome: 'Parte A', tipo: 'OUTORGANTE' },
          { nome: 'Parte B', tipo: 'OUTORGADO' }
        ]
      });

    expect(response.status).toBe(201);
    expect(response.body.id).toBeDefined();
  });
});
```

---

### TC-BE-22 - Rejeitar acesso sem permissao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-22 |
| **Cenario** | CN-BE-35 |
| **Massa** | MT-USER-04 (Consulta) |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Usuario MT-USER-04 possui perfil Consulta em NOTAS
- Consulta NAO tem permissao "atos.lavrar"

#### Request

```http
POST /api/atos
Authorization: Bearer {token-consulta}
Content-Type: application/json

{
  "livro_id": "uuid-livro-notas",
  "tipo": "ESCRITURA"
}
```

#### Response Esperado

```json
{
  "error": "forbidden",
  "message": "Voce nao tem permissao para esta acao",
  "required_permission": "atos.lavrar"
}
```

#### Codigo do Teste

```javascript
it('TC-BE-22: deve rejeitar acesso sem permissao', async () => {
  // Login como consulta
  const loginRes = await request(app)
    .post('/auth/login')
    .send({
      email: 'consulta@cartorio-a.com.br',
      password: 'Senha@123'
    });
  const consultaToken = loginRes.body.access_token;

  // Tentar criar ato (NAO tem permissao)
  const response = await request(app)
    .post('/api/atos')
    .set('Authorization', `Bearer ${consultaToken}`)
    .send({
      livro_id: '550e8400-e29b-41d4-a716-446655440100',
      tipo: 'ESCRITURA'
    });

  expect(response.status).toBe(403);
  expect(response.body.message).toContain('nao tem permissao');
  expect(response.body.required_permission).toBe('atos.lavrar');

  // Verificar log de acesso negado
  const logs = await db.query(
    'SELECT * FROM security_logs WHERE event_type = $1 AND user_id = $2 ORDER BY created_at DESC LIMIT 1',
    ['ACCESS_DENIED', '550e8400-e29b-41d4-a716-446655440022']
  );
  expect(logs.rows).toHaveLength(1);
});
```

---

### TC-BE-23 - Rejeitar acesso sem perfil na competencia

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-23 |
| **Cenario** | CN-BE-27 |
| **Massa** | MT-USER-03 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Usuario tem perfil em NOTAS
- Usuario NAO tem perfil em RTD

#### Request

```http
POST /api/atos
Authorization: Bearer {token}
Content-Type: application/json

{
  "livro_id": "uuid-livro-rtd",
  "tipo": "MATRICULA"
}
```

#### Response Esperado

```json
{
  "error": "forbidden",
  "message": "Acesso negado a esta competencia",
  "competencia": "RTD"
}
```

#### Codigo do Teste

```javascript
it('TC-BE-23: deve rejeitar acesso sem perfil na competencia', async () => {
  const escreventeToken = await getToken('escrevente@cartorio-a.com.br');

  // Tentar acessar recurso de RTD (sem perfil)
  const response = await request(app)
    .post('/api/atos')
    .set('Authorization', `Bearer ${escreventeToken}`)
    .send({
      livro_id: '550e8400-e29b-41d4-a716-446655440150', // Livro de RTD
      tipo: 'MATRICULA'
    });

  expect(response.status).toBe(403);
  expect(response.body.message).toContain('Acesso negado a esta competencia');
  expect(response.body.competencia).toBe('RTD');
});
```

---

### TC-BE-24 - Administrador bypass de verificacao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-24 |
| **Cenario** | CN-BE-34 |
| **Massa** | MT-USER-ADMIN-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo do Teste

```javascript
it('TC-BE-24: administrador deve ter acesso total', async () => {
  const adminToken = await getToken('admin@cartorio-a.com.br');

  // Tentar todas as operacoes possiveis
  const operations = [
    { method: 'get', url: '/api/livros' },
    { method: 'post', url: '/api/livros', body: { numero: 999, competencia: 'NOTAS' } },
    { method: 'get', url: '/api/usuarios' },
    { method: 'get', url: '/api/roles' },
    { method: 'get', url: '/api/configuracoes' }
  ];

  for (const op of operations) {
    const response = await request(app)
      [op.method](op.url)
      .set('Authorization', `Bearer ${adminToken}`)
      .send(op.body || {});

    // Admin deve ter acesso a tudo
    expect(response.status).not.toBe(403);
  }
});
```

---

### TC-BE-25 - Cache de permissoes funcionando

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-25 |
| **Cenario** | CN-BE-33 |
| **Massa** | MT-USER-03 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo do Teste

```javascript
it('TC-BE-25: deve usar cache de permissoes', async () => {
  const escreventeToken = await getToken('escrevente@cartorio-a.com.br');
  const userId = '550e8400-e29b-41d4-a716-446655440021';
  const cacheKey = `user:${userId}:permissions`;

  // Primeira requisicao - cache miss
  await redis.del(cacheKey);

  const spy = jest.spyOn(db, 'query');

  const response1 = await request(app)
    .get('/api/livros')
    .set('Authorization', `Bearer ${escreventeToken}`);

  expect(response1.status).toBe(200);
  const dbCallsFirst = spy.mock.calls.length;

  // Segunda requisicao - cache hit
  const response2 = await request(app)
    .get('/api/livros')
    .set('Authorization', `Bearer ${escreventeToken}`);

  expect(response2.status).toBe(200);
  const dbCallsSecond = spy.mock.calls.length;

  // Cache deve evitar query ao banco
  expect(dbCallsSecond).toBe(dbCallsFirst);

  // Verificar que cache existe
  const cached = await redis.get(cacheKey);
  expect(cached).toBeTruthy();

  spy.mockRestore();
});
```

---

## Testes de Seguranca Cross-Tenant (UC03, UC05)

### TC-BE-31 - Rejeitar acesso a perfil de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-31 |
| **Cenario** | CN-BE-37 |
| **Massa** | MT-USER-ADMIN-01, MT-ROLE-TENANT-B |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/roles/550e8400-e29b-41d4-a716-446655440299
Authorization: Bearer {token-tenant-a}
```

#### Response Esperado

```json
{
  "error": "not_found",
  "message": "Recurso nao encontrado"
}
```

#### Codigo do Teste

```javascript
describe('Seguranca Cross-Tenant', () => {
  it('TC-BE-31: deve rejeitar acesso a perfil de outro tenant', async () => {
    const tenantAToken = await getToken('admin@cartorio-a.com.br');
    const tenantBRoleId = '550e8400-e29b-41d4-a716-446655440299';

    const response = await request(app)
      .get(`/api/roles/${tenantBRoleId}`)
      .set('Authorization', `Bearer ${tenantAToken}`);

    expect(response.status).toBe(404);
    expect(response.body.message).toContain('nao encontrado');

    // Verificar log de seguranca
    const logs = await db.query(
      'SELECT * FROM security_logs WHERE event_type = $1 ORDER BY created_at DESC LIMIT 1',
      ['CROSS_TENANT_ACCESS']
    );
    expect(logs.rows).toHaveLength(1);
    expect(logs.rows[0].severity).toBe('CRITICO');
  });
});
```

---

### TC-BE-32 - Rejeitar atribuicao de perfil de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-32 |
| **Cenario** | CN-BE-38 |
| **Massa** | MT-USER-ADMIN-01, MT-USER-02, MT-ROLE-TENANT-B |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PUT /api/users/550e8400-e29b-41d4-a716-446655440020/roles
Authorization: Bearer {token-tenant-a}
Content-Type: application/json

{
  "roles": {
    "NOTAS": "550e8400-e29b-41d4-a716-446655440299"
  }
}
```

#### Response Esperado

```json
{
  "error": "not_found",
  "message": "Perfil nao encontrado"
}
```

#### Codigo do Teste

```javascript
it('TC-BE-32: deve rejeitar atribuicao de perfil de outro tenant', async () => {
  const tenantAToken = await getToken('admin@cartorio-a.com.br');
  const tenantAUserId = '550e8400-e29b-41d4-a716-446655440020';
  const tenantBRoleId = '550e8400-e29b-41d4-a716-446655440299';

  const response = await request(app)
    .put(`/api/users/${tenantAUserId}/roles`)
    .set('Authorization', `Bearer ${tenantAToken}`)
    .send({
      roles: {
        NOTAS: tenantBRoleId
      }
    });

  expect(response.status).toBe(404);

  // Verificar que perfil nao foi atribuido
  const userRoles = await db.query(
    'SELECT * FROM user_roles WHERE user_id = $1 AND role_id = $2',
    [tenantAUserId, tenantBRoleId]
  );
  expect(userRoles.rows).toHaveLength(0);

  // Log de seguranca
  const logs = await db.query(
    'SELECT * FROM security_logs WHERE event_type = $1 ORDER BY created_at DESC LIMIT 1',
    ['CROSS_TENANT_ACCESS']
  );
  expect(logs.rows).toHaveLength(1);
});
```

---

## Testes de Auditoria (UC02, UC03, UC05)

### TC-BE-39 - Log de criacao de perfil

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-39 |
| **Cenario** | CN-BE-44 |
| **Massa** | MT-USER-ADMIN-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo do Teste

```javascript
describe('Logs de Auditoria', () => {
  it('TC-BE-39: deve registrar log de criacao de perfil', async () => {
    const adminToken = await getToken('admin@cartorio-a.com.br');

    const response = await request(app)
      .post('/api/roles')
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        nome: 'Teste Auditoria',
        permissions: ['livros.visualizar']
      });

    expect(response.status).toBe(201);
    const roleId = response.body.id;

    // Verificar log
    const logs = await db.query(
      'SELECT * FROM audit_logs WHERE event_type = $1 AND resource_id = $2',
      ['ROLE_CREATED', roleId]
    );

    expect(logs.rows).toHaveLength(1);
    const log = logs.rows[0];

    expect(log.event_type).toBe('ROLE_CREATED');
    expect(log.resource_type).toBe('role');
    expect(log.resource_id).toBe(roleId);
    expect(log.user_id).toBeTruthy();
    expect(log.metadata).toHaveProperty('nome');
    expect(log.metadata).toHaveProperty('permissions');
    expect(log.timestamp).toBeTruthy();
  });
});
```

---

### TC-BE-40 - Log de alteracao de permissoes

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-40 |
| **Cenario** | CN-BE-45 |
| **Massa** | MT-USER-ADMIN-01, MT-ROLE-02 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo do Teste

```javascript
it('TC-BE-40: deve registrar log de alteracao de permissoes', async () => {
  const adminToken = await getToken('admin@cartorio-a.com.br');
  const roleId = '550e8400-e29b-41d4-a716-446655440210';

  // Obter permissoes antigas
  const oldRole = await db.query('SELECT * FROM roles WHERE id = $1', [roleId]);
  const oldPermissions = await db.query(
    'SELECT permission_code FROM role_permissions WHERE role_id = $1',
    [roleId]
  );

  // Alterar permissoes
  const response = await request(app)
    .put(`/api/roles/${roleId}`)
    .set('Authorization', `Bearer ${adminToken}`)
    .send({
      permissions: ['livros.visualizar', 'atos.visualizar', 'atos.editar']
    });

  expect(response.status).toBe(200);

  // Verificar log
  const logs = await db.query(
    'SELECT * FROM audit_logs WHERE event_type = $1 AND resource_id = $2 ORDER BY created_at DESC LIMIT 1',
    ['ROLE_UPDATED', roleId]
  );

  expect(logs.rows).toHaveLength(1);
  const log = logs.rows[0];

  expect(log.metadata.old_permissions).toBeInstanceOf(Array);
  expect(log.metadata.new_permissions).toBeInstanceOf(Array);
  expect(log.metadata.usuarios_afetados).toBeGreaterThan(0);
});
```

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC | Prioridade |
|---------------|---------|-------|-----|-----------|
| TC-BE-01 | CN-BE-01 | MT-ROLE-01, MT-ROLE-02 | UC01 | Critica |
| TC-BE-02 | CN-BE-05 | MT-USER-ADMIN-01 | UC02 | Critica |
| TC-BE-03 | CN-BE-17 | MT-USER-ADMIN-01, MT-ROLE-01 | UC02 | Critica |
| TC-BE-04 | CN-BE-18 | MT-USER-ADMIN-01 | UC02 | Alta |
| TC-BE-05 | CN-BE-08 | MT-USER-ADMIN-01, MT-ROLE-02 | UC03 | Critica |
| TC-BE-06 | CN-BE-21 | MT-USER-ADMIN-01, MT-ROLE-ADMIN | UC03 | Critica |
| TC-BE-07 | CN-BE-11 | MT-USER-ADMIN-01, MT-ROLE-03 | UC04 | Alta |
| TC-BE-08 | CN-BE-24 | MT-USER-ADMIN-01, MT-ROLE-02 | UC04 | Critica |
| TC-BE-13 | CN-BE-12 | MT-USER-ADMIN-01, MT-USER-02 | UC05 | Critica |
| TC-BE-14 | CN-BE-13 | MT-USER-ADMIN-01, MT-USER-02 | UC05 | Critica |
| TC-BE-15 | CN-BE-14 | MT-USER-ADMIN-01, MT-USER-03 | UC05 | Alta |
| TC-BE-16 | CN-BE-25 | MT-USER-ADMIN-01, MT-USER-02 | UC05 | Critica |
| TC-BE-17 | CN-BE-26 | MT-USER-ADMIN-01 | UC05 | Critica |
| TC-BE-21 | CN-BE-15 | MT-USER-03 | UC06 | Critica |
| TC-BE-22 | CN-BE-35 | MT-USER-04 | UC06 | Critica |
| TC-BE-23 | CN-BE-27 | MT-USER-03 | UC06 | Critica |
| TC-BE-24 | CN-BE-34 | MT-USER-ADMIN-01 | UC06 | Alta |
| TC-BE-25 | CN-BE-33 | MT-USER-03 | UC06 | Alta |
| TC-BE-31 | CN-BE-37 | MT-USER-ADMIN-01 | UC03 | Critica |
| TC-BE-32 | CN-BE-38 | MT-USER-ADMIN-01, MT-USER-02 | UC05 | Critica |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
