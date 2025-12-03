# Massa de Teste Backend - RF006

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF006 - Cadastro de Tenant
**TC Relacionado:** TC-RF006-Backend
**Tipo:** Backend (API)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Super Admin | 1 | MT-SUPERADMIN-01 |
| Tenants Existentes | 5 | MT-TENANT-01 a MT-TENANT-05 |
| Tenants para Criacao | 6 | MT-TENANT-NEW-01 a MT-TENANT-NEW-06 |
| Tokens de Ativacao | 2 | MT-TOKEN-VALID, MT-TOKEN-EXPIRED |
| Dados Invalidos | 5 | MT-INVALID-* |
| CEPs | 3 | MT-CEP-* |
| SQL Injection | 1 | MT-SQL-INJECTION |

---

## Super Admin

### MT-SUPERADMIN-01 - Super Administrador

| Campo | Valor |
|-------|-------|
| **ID** | MT-SUPERADMIN-01 |
| **UUID** | 000e8400-e29b-41d4-a716-446655440000 |
| **Email** | superadmin@ged.com.br |
| **Senha** | SuperAdmin@2025 |
| **Nome** | Super Administrador GED |
| **Tipo** | SUPER_ADMIN |
| **Status** | ATIVO |

```sql
INSERT INTO system_users (id, email, password_hash, nome, tipo, status, created_at)
VALUES (
  '000e8400-e29b-41d4-a716-446655440000',
  'superadmin@ged.com.br',
  '$2b$12$SuperAdminHashedPassword...',
  'Super Administrador GED',
  'SUPER_ADMIN',
  'ATIVO',
  '2024-01-01 00:00:00'
);
```

---

## Tenants Existentes

### MT-TENANT-01 - Cartorio Ativo Professional

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440100 |
| **CNS** | CNS123 |
| **CNPJ** | 12.345.678/0001-01 |
| **Razao Social** | Cartorio do 1o Oficio de Notas |
| **Nome Fantasia** | 1o Oficio Notas |
| **Email** | admin@1oficio.com.br |
| **Telefone** | (11) 1234-5678 |
| **CEP** | 01310-100 |
| **Logradouro** | Avenida Paulista |
| **Numero** | 1000 |
| **Complemento** | Sala 100 |
| **Bairro** | Bela Vista |
| **Cidade** | Sao Paulo |
| **UF** | SP |
| **Plano** | PROFESSIONAL |
| **Status** | ACTIVE |
| **Max Storage** | 500 GB |
| **Max Users** | 20 |
| **Storage Used** | 250 GB |
| **Users Count** | 12 |

```sql
INSERT INTO tenants (
  id, cns, cnpj, razao_social, nome_fantasia, email, telefone,
  cep, logradouro, numero, complemento, bairro, cidade, uf,
  plano, status, max_storage_gb, max_users, storage_used_gb, users_count,
  created_at, created_by
) VALUES (
  '550e8400-e29b-41d4-a716-446655440100',
  'CNS123',
  '12345678000101',
  'Cartorio do 1o Oficio de Notas',
  '1o Oficio Notas',
  'admin@1oficio.com.br',
  '11123456789',
  '01310100',
  'Avenida Paulista',
  '1000',
  'Sala 100',
  'Bela Vista',
  'Sao Paulo',
  'SP',
  'PROFESSIONAL',
  'ACTIVE',
  500,
  20,
  250.5,
  12,
  '2024-01-01 00:00:00',
  '000e8400-e29b-41d4-a716-446655440000'
);
```

---

### MT-TENANT-02 - Cartorio Ativo Basic

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440101 |
| **CNS** | CNS456 |
| **CNPJ** | 98.765.432/0001-99 |
| **Razao Social** | Cartorio do 2o Oficio de Registro |
| **Plano** | BASIC |
| **Status** | ACTIVE |
| **Max Storage** | 100 GB |
| **Max Users** | 5 |
| **Storage Used** | 45 GB |
| **Users Count** | 3 |

```sql
INSERT INTO tenants (
  id, cns, cnpj, razao_social, nome_fantasia, email, telefone,
  cep, logradouro, numero, bairro, cidade, uf,
  plano, status, max_storage_gb, max_users, storage_used_gb, users_count,
  created_at, created_by
) VALUES (
  '550e8400-e29b-41d4-a716-446655440101',
  'CNS456',
  '98765432000199',
  'Cartorio do 2o Oficio de Registro',
  '2o Oficio Registro',
  'admin@2oficio.com.br',
  '11987654321',
  '04543011',
  'Avenida Brigadeiro Faria Lima',
  '2000',
  'Itaim Bibi',
  'Sao Paulo',
  'SP',
  'BASIC',
  'ACTIVE',
  100,
  5,
  45.2,
  3,
  '2024-02-01 00:00:00',
  '000e8400-e29b-41d4-a716-446655440000'
);
```

---

### MT-TENANT-03 - Cartorio Ativo Enterprise

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-03 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440102 |
| **CNS** | CNS789 |
| **CNPJ** | 11.222.333/0001-44 |
| **Razao Social** | Cartorio do 3o Oficio de Titulos e Documentos |
| **Plano** | ENTERPRISE |
| **Status** | ACTIVE |
| **Max Storage** | NULL (ilimitado) |
| **Max Users** | NULL (ilimitado) |
| **Storage Used** | 1500 GB |
| **Users Count** | 50 |

```sql
INSERT INTO tenants (
  id, cns, cnpj, razao_social, nome_fantasia, email, telefone,
  cep, logradouro, numero, bairro, cidade, uf,
  plano, status, max_storage_gb, max_users, storage_used_gb, users_count,
  created_at, created_by
) VALUES (
  '550e8400-e29b-41d4-a716-446655440102',
  'CNS789',
  '11222333000144',
  'Cartorio do 3o Oficio de Titulos e Documentos',
  '3o Oficio Titulos',
  'admin@3oficio.com.br',
  '11999887766',
  '01310200',
  'Rua Augusta',
  '500',
  'Consolacao',
  'Sao Paulo',
  'SP',
  'ENTERPRISE',
  'ACTIVE',
  NULL,
  NULL,
  1500.8,
  50,
  '2024-03-01 00:00:00',
  '000e8400-e29b-41d4-a716-446655440000'
);
```

---

### MT-TENANT-04 - Tenant Pendente de Ativacao

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-04 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440103 |
| **CNS** | CNS999 |
| **CNPJ** | 22.333.444/0001-55 |
| **Razao Social** | Cartorio Pendente Ltda |
| **Plano** | PROFESSIONAL |
| **Status** | PENDING |
| **Max Storage** | 500 GB |
| **Max Users** | 20 |

```sql
INSERT INTO tenants (
  id, cns, cnpj, razao_social, nome_fantasia, email, telefone,
  cep, logradouro, numero, bairro, cidade, uf,
  plano, status, max_storage_gb, max_users,
  created_at, created_by
) VALUES (
  '550e8400-e29b-41d4-a716-446655440103',
  'CNS999',
  '22333444000155',
  'Cartorio Pendente Ltda',
  'Cartorio Pendente',
  'admin@pendente.com.br',
  '11888776655',
  '01311000',
  'Rua Haddock Lobo',
  '200',
  'Jardins',
  'Sao Paulo',
  'SP',
  'PROFESSIONAL',
  'PENDING',
  500,
  20,
  '2024-11-01 00:00:00',
  '000e8400-e29b-41d4-a716-446655440000'
);
```

---

### MT-TENANT-05 - Tenant Professional com Muitos Usuarios (para teste de downgrade)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-05 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440104 |
| **CNS** | CNS888 |
| **CNPJ** | 33.444.555/0001-66 |
| **Razao Social** | Cartorio com Muitos Usuarios |
| **Plano** | PROFESSIONAL |
| **Status** | ACTIVE |
| **Max Users** | 20 |
| **Users Count** | 15 |

```sql
INSERT INTO tenants (
  id, cns, cnpj, razao_social, email,
  cep, logradouro, numero, bairro, cidade, uf,
  plano, status, max_storage_gb, max_users, users_count,
  created_at, created_by
) VALUES (
  '550e8400-e29b-41d4-a716-446655440104',
  'CNS888',
  '33444555000166',
  'Cartorio com Muitos Usuarios',
  'admin@muitos.com.br',
  '01311100',
  'Rua Oscar Freire',
  '300',
  'Jardins',
  'Sao Paulo',
  'SP',
  'PROFESSIONAL',
  'ACTIVE',
  500,
  20,
  15,
  '2024-05-01 00:00:00',
  '000e8400-e29b-41d4-a716-446655440000'
);
```

---

## Tenants para Criacao (Novos)

### MT-TENANT-NEW-01 - Novo Tenant Professional Completo

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-NEW-01 |
| **CNS** | CNS-NEW-001 |
| **CNPJ** | 44.555.666/0001-77 |
| **Razao Social** | Novo Cartorio Professional Ltda |
| **Nome Fantasia** | Novo Professional |
| **Email** | admin@novoprofessional.com.br |
| **Telefone** | (21) 98765-4321 |
| **CEP** | 20040-020 |
| **Logradouro** | Avenida Rio Branco |
| **Numero** | 123 |
| **Complemento** | Sala 500 |
| **Bairro** | Centro |
| **Cidade** | Rio de Janeiro |
| **UF** | RJ |
| **Plano** | PROFESSIONAL |
| **Observacoes** | Tenant criado para testes de criacao |

```json
{
  "cnpj": "44.555.666/0001-77",
  "razao_social": "Novo Cartorio Professional Ltda",
  "nome_fantasia": "Novo Professional",
  "cns": "CNS-NEW-001",
  "email": "admin@novoprofessional.com.br",
  "telefone": "(21) 98765-4321",
  "endereco": {
    "cep": "20040-020",
    "logradouro": "Avenida Rio Branco",
    "numero": "123",
    "complemento": "Sala 500",
    "bairro": "Centro",
    "cidade": "Rio de Janeiro",
    "uf": "RJ"
  },
  "plano": "PROFESSIONAL",
  "observacoes": "Tenant criado para testes de criacao"
}
```

---

### MT-TENANT-NEW-02 - Novo Tenant Basic

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-NEW-02 |
| **CNS** | CNS-NEW-002 |
| **CNPJ** | 55.666.777/0001-88 |
| **Razao Social** | Novo Cartorio Basic Ltda |
| **Plano** | BASIC |

```json
{
  "cnpj": "55.666.777/0001-88",
  "razao_social": "Novo Cartorio Basic Ltda",
  "cns": "CNS-NEW-002",
  "email": "admin@novobasic.com.br",
  "telefone": "(31) 3333-4444",
  "endereco": {
    "cep": "30140-071",
    "logradouro": "Avenida Afonso Pena",
    "numero": "1500",
    "bairro": "Centro",
    "cidade": "Belo Horizonte",
    "uf": "MG"
  },
  "plano": "BASIC"
}
```

---

### MT-TENANT-NEW-03 - Novo Tenant Enterprise

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-NEW-03 |
| **CNS** | CNS-NEW-003 |
| **CNPJ** | 66.777.888/0001-99 |
| **Razao Social** | Novo Cartorio Enterprise SA |
| **Plano** | ENTERPRISE |

```json
{
  "cnpj": "66.777.888/0001-99",
  "razao_social": "Novo Cartorio Enterprise SA",
  "cns": "CNS-NEW-003",
  "email": "admin@novoenterprise.com.br",
  "telefone": "(41) 4444-5555",
  "endereco": {
    "cep": "80020-100",
    "logradouro": "Rua XV de Novembro",
    "numero": "999",
    "bairro": "Centro",
    "cidade": "Curitiba",
    "uf": "PR"
  },
  "plano": "ENTERPRISE"
}
```

---

### MT-TENANT-NEW-04 - Tenant para teste de falha no email

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-NEW-04 |
| **CNPJ** | 77.888.999/0001-10 |
| **Email** | email-que-vai-falhar@test.com.br |

```json
{
  "cnpj": "77.888.999/0001-10",
  "razao_social": "Tenant Email Falha",
  "cns": "CNS-EMAIL-FAIL",
  "email": "email-que-vai-falhar@test.com.br",
  "telefone": "(11) 5555-6666",
  "endereco": {
    "cep": "01310-100",
    "logradouro": "Av Paulista",
    "numero": "2000",
    "bairro": "Bela Vista",
    "cidade": "Sao Paulo",
    "uf": "SP"
  },
  "plano": "BASIC"
}
```

---

### MT-TENANT-NEW-05 - Tenant com CNPJ sem formatacao

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-NEW-05 |
| **CNPJ** | 88999000000111 (sem formatacao) |

```json
{
  "cnpj": "88999000000111",
  "razao_social": "Tenant CNPJ Sem Formatacao",
  "cns": "CNS-NO-FORMAT",
  "email": "admin@semformatacao.com.br",
  "telefone": "(11) 6666-7777",
  "endereco": {
    "cep": "01310-100",
    "logradouro": "Av Paulista",
    "numero": "3000",
    "bairro": "Bela Vista",
    "cidade": "Sao Paulo",
    "uf": "SP"
  },
  "plano": "BASIC"
}
```

---

### MT-TENANT-NEW-06 - Tenant com razao social no limite (200 caracteres)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-NEW-06 |
| **Razao Social** | Razao social com exatamente duzentos caracteres para testar o limite maximo permitido pelo sistema de cadastro de tenants na plataforma GED conforme especificacao tecnica definida no RF006 |

```json
{
  "cnpj": "99.000.111/0001-22",
  "razao_social": "Razao social com exatamente duzentos caracteres para testar o limite maximo permitido pelo sistema de cadastro de tenants na plataforma GED conforme especificacao tecnica definida no RF006",
  "cns": "CNS-LONG-NAME",
  "email": "admin@longname.com.br",
  "telefone": "(11) 7777-8888",
  "endereco": {
    "cep": "01310-100",
    "logradouro": "Av Paulista",
    "numero": "4000",
    "bairro": "Bela Vista",
    "cidade": "Sao Paulo",
    "uf": "SP"
  },
  "plano": "BASIC"
}
```

---

## Tokens de Ativacao

### MT-TOKEN-VALID - Token Valido para Ativacao

| Campo | Valor |
|-------|-------|
| **ID** | MT-TOKEN-VALID |
| **Token** | act_550e8400e29b41d4a716446655440103 |
| **Tenant** | MT-TENANT-04 (PENDING) |
| **Gerado Em** | 2025-11-30 10:00:00 (< 48h) |
| **Expira Em** | 2025-12-02 10:00:00 |
| **Status** | ATIVO |

```sql
INSERT INTO activation_tokens (id, tenant_id, token, created_at, expires_at, status)
VALUES (
  'uuid-token-valid',
  '550e8400-e29b-41d4-a716-446655440103',
  'act_550e8400e29b41d4a716446655440103',
  '2025-11-30 10:00:00',
  '2025-12-02 10:00:00',
  'ACTIVE'
);
```

---

### MT-TOKEN-EXPIRED - Token Expirado

| Campo | Valor |
|-------|-------|
| **ID** | MT-TOKEN-EXPIRED |
| **Token** | act_expired_550e8400e29b41d4a716446655440103 |
| **Tenant** | MT-TENANT-04 |
| **Gerado Em** | 2025-10-01 10:00:00 (> 48h) |
| **Expira Em** | 2025-10-03 10:00:00 (expirado) |
| **Status** | EXPIRADO |

```sql
INSERT INTO activation_tokens (id, tenant_id, token, created_at, expires_at, status)
VALUES (
  'uuid-token-expired',
  '550e8400-e29b-41d4-a716-446655440103',
  'act_expired_550e8400e29b41d4a716446655440103',
  '2025-10-01 10:00:00',
  '2025-10-03 10:00:00',
  'EXPIRED'
);
```

---

## Dados Invalidos

### MT-INVALID-CNPJ-01 - CNPJ com Digito Verificador Errado

| Campo | Valor |
|-------|-------|
| **ID** | MT-INVALID-CNPJ-01 |
| **CNPJ** | 12.345.678/0001-00 |
| **Erro** | Digito verificador incorreto |

```json
{
  "cnpj": "12.345.678/0001-00",
  "razao_social": "Tenant com CNPJ Invalido",
  "cns": "CNS-INVALID-CNPJ",
  "email": "admin@invalidcnpj.com.br",
  "plano": "BASIC"
}
```

**Resultado Esperado:** HTTP 400 - "CNPJ invalido"

---

### MT-INVALID-EMAIL-01 - Email sem @

| Campo | Valor |
|-------|-------|
| **ID** | MT-INVALID-EMAIL-01 |
| **Email** | email-sem-arroba.com.br |

```json
{
  "cnpj": "10.111.222/0001-33",
  "razao_social": "Tenant Email Invalido",
  "cns": "CNS-INVALID-EMAIL",
  "email": "email-sem-arroba.com.br",
  "plano": "BASIC"
}
```

**Resultado Esperado:** HTTP 400 - "Email invalido"

---

### MT-INVALID-LONG-01 - Razao social acima de 200 caracteres

| Campo | Valor |
|-------|-------|
| **ID** | MT-INVALID-LONG-01 |
| **Razao Social** | 201 caracteres |

```json
{
  "cnpj": "20.222.333/0001-44",
  "razao_social": "A".repeat(201),
  "cns": "CNS-TOO-LONG",
  "email": "admin@toolong.com.br",
  "plano": "BASIC"
}
```

**Resultado Esperado:** HTTP 400 - "Razao social deve conter no maximo 200 caracteres"

---

### MT-INCOMPLETE-01 - Dados Incompletos (faltando campos obrigatorios)

| Campo | Valor |
|-------|-------|
| **ID** | MT-INCOMPLETE-01 |

```json
{
  "cnpj": "30.333.444/0001-55",
  "cns": "CNS-INCOMPLETE"
  // Faltando: razao_social, email, endereco, plano
}
```

**Resultado Esperado:** HTTP 400 - Array de erros de validacao

---

### MT-INVALID-PLANO-01 - Plano inexistente

| Campo | Valor |
|-------|-------|
| **ID** | MT-INVALID-PLANO-01 |
| **Plano** | PREMIUM (nao existe) |

```json
{
  "cnpj": "40.444.555/0001-66",
  "razao_social": "Tenant Plano Invalido",
  "cns": "CNS-INVALID-PLANO",
  "email": "admin@invalidplano.com.br",
  "plano": "PREMIUM"
}
```

**Resultado Esperado:** HTTP 400 - "Plano invalido. Valores aceitos: BASIC, PROFESSIONAL, ENTERPRISE"

---

## CEPs

### MT-CEP-VALID - CEP Valido (Av Paulista)

| Campo | Valor |
|-------|-------|
| **ID** | MT-CEP-VALID |
| **CEP** | 01310-100 |
| **Logradouro** | Avenida Paulista |
| **Bairro** | Bela Vista |
| **Cidade** | Sao Paulo |
| **UF** | SP |

**API ViaCEP Response:**

```json
{
  "cep": "01310-100",
  "logradouro": "Avenida Paulista",
  "complemento": "",
  "bairro": "Bela Vista",
  "localidade": "Sao Paulo",
  "uf": "SP",
  "ibge": "3550308"
}
```

---

### MT-CEP-INVALID - CEP Invalido (formato errado)

| Campo | Valor |
|-------|-------|
| **ID** | MT-CEP-INVALID |
| **CEP** | 123 (formato invalido) |

**Resultado Esperado:** HTTP 400 - "CEP deve conter 8 digitos"

---

### MT-CEP-NOT-FOUND - CEP nao encontrado

| Campo | Valor |
|-------|-------|
| **ID** | MT-CEP-NOT-FOUND |
| **CEP** | 99999-999 |

**ViaCEP Response:** HTTP 404 ou { "erro": true }

**Resultado Esperado:** HTTP 404 - "CEP nao encontrado"

---

## SQL Injection

### MT-SQL-INJECTION - Payload de SQL Injection

| Campo | Valor |
|-------|-------|
| **ID** | MT-SQL-INJECTION |
| **CNS** | CNS'; DROP TABLE tenants;-- |

```json
{
  "cnpj": "50.555.666/0001-77",
  "razao_social": "Tenant SQL Injection",
  "cns": "CNS'; DROP TABLE tenants;--",
  "email": "admin@sqli.com.br",
  "plano": "BASIC"
}
```

**Resultado Esperado:**
- Query parametrizada previne injection
- Banco de dados permanece intacto
- CNS rejeitado por caracteres invalidos OU criado como string literal

---

## Scripts de Setup

### Script Completo de Setup

```sql
-- ================================================
-- MASSA DE TESTE - RF006 Backend
-- ================================================

-- Limpar dados existentes (ordem reversa por FK)
DELETE FROM activation_tokens WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440100',
  '550e8400-e29b-41d4-a716-446655440101',
  '550e8400-e29b-41d4-a716-446655440102',
  '550e8400-e29b-41d4-a716-446655440103',
  '550e8400-e29b-41d4-a716-446655440104'
);

DELETE FROM users WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440100',
  '550e8400-e29b-41d4-a716-446655440101',
  '550e8400-e29b-41d4-a716-446655440102',
  '550e8400-e29b-41d4-a716-446655440103',
  '550e8400-e29b-41d4-a716-446655440104'
);

DELETE FROM tenants WHERE id IN (
  '550e8400-e29b-41d4-a716-446655440100',
  '550e8400-e29b-41d4-a716-446655440101',
  '550e8400-e29b-41d4-a716-446655440102',
  '550e8400-e29b-41d4-a716-446655440103',
  '550e8400-e29b-41d4-a716-446655440104'
);

DELETE FROM system_users WHERE id = '000e8400-e29b-41d4-a716-446655440000';

-- ================================================
-- SUPER ADMIN
-- ================================================

INSERT INTO system_users (id, email, password_hash, nome, tipo, status, created_at)
VALUES (
  '000e8400-e29b-41d4-a716-446655440000',
  'superadmin@ged.com.br',
  '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.i8WPH',
  'Super Administrador GED',
  'SUPER_ADMIN',
  'ATIVO',
  '2024-01-01 00:00:00'
);

-- ================================================
-- TENANTS
-- ================================================

-- MT-TENANT-01 - Professional Ativo
INSERT INTO tenants (
  id, cns, cnpj, razao_social, nome_fantasia, email, telefone,
  cep, logradouro, numero, complemento, bairro, cidade, uf,
  plano, status, max_storage_gb, max_users, storage_used_gb, users_count,
  created_at, created_by
) VALUES (
  '550e8400-e29b-41d4-a716-446655440100',
  'CNS123',
  '12345678000101',
  'Cartorio do 1o Oficio de Notas',
  '1o Oficio Notas',
  'admin@1oficio.com.br',
  '11123456789',
  '01310100',
  'Avenida Paulista',
  '1000',
  'Sala 100',
  'Bela Vista',
  'Sao Paulo',
  'SP',
  'PROFESSIONAL',
  'ACTIVE',
  500,
  20,
  250.5,
  12,
  '2024-01-01 00:00:00',
  '000e8400-e29b-41d4-a716-446655440000'
);

-- MT-TENANT-02 - Basic Ativo
INSERT INTO tenants (
  id, cns, cnpj, razao_social, nome_fantasia, email, telefone,
  cep, logradouro, numero, bairro, cidade, uf,
  plano, status, max_storage_gb, max_users, storage_used_gb, users_count,
  created_at, created_by
) VALUES (
  '550e8400-e29b-41d4-a716-446655440101',
  'CNS456',
  '98765432000199',
  'Cartorio do 2o Oficio de Registro',
  '2o Oficio Registro',
  'admin@2oficio.com.br',
  '11987654321',
  '04543011',
  'Avenida Brigadeiro Faria Lima',
  '2000',
  'Itaim Bibi',
  'Sao Paulo',
  'SP',
  'BASIC',
  'ACTIVE',
  100,
  5,
  45.2,
  3,
  '2024-02-01 00:00:00',
  '000e8400-e29b-41d4-a716-446655440000'
);

-- MT-TENANT-03 - Enterprise Ativo
INSERT INTO tenants (
  id, cns, cnpj, razao_social, nome_fantasia, email, telefone,
  cep, logradouro, numero, bairro, cidade, uf,
  plano, status, max_storage_gb, max_users, storage_used_gb, users_count,
  created_at, created_by
) VALUES (
  '550e8400-e29b-41d4-a716-446655440102',
  'CNS789',
  '11222333000144',
  'Cartorio do 3o Oficio de Titulos e Documentos',
  '3o Oficio Titulos',
  'admin@3oficio.com.br',
  '11999887766',
  '01310200',
  'Rua Augusta',
  '500',
  'Consolacao',
  'Sao Paulo',
  'SP',
  'ENTERPRISE',
  'ACTIVE',
  NULL,
  NULL,
  1500.8,
  50,
  '2024-03-01 00:00:00',
  '000e8400-e29b-41d4-a716-446655440000'
);

-- MT-TENANT-04 - Pendente
INSERT INTO tenants (
  id, cns, cnpj, razao_social, nome_fantasia, email, telefone,
  cep, logradouro, numero, bairro, cidade, uf,
  plano, status, max_storage_gb, max_users,
  created_at, created_by
) VALUES (
  '550e8400-e29b-41d4-a716-446655440103',
  'CNS999',
  '22333444000155',
  'Cartorio Pendente Ltda',
  'Cartorio Pendente',
  'admin@pendente.com.br',
  '11888776655',
  '01311000',
  'Rua Haddock Lobo',
  '200',
  'Jardins',
  'Sao Paulo',
  'SP',
  'PROFESSIONAL',
  'PENDING',
  500,
  20,
  '2024-11-01 00:00:00',
  '000e8400-e29b-41d4-a716-446655440000'
);

-- MT-TENANT-05 - Professional com Muitos Usuarios
INSERT INTO tenants (
  id, cns, cnpj, razao_social, email,
  cep, logradouro, numero, bairro, cidade, uf,
  plano, status, max_storage_gb, max_users, users_count,
  created_at, created_by
) VALUES (
  '550e8400-e29b-41d4-a716-446655440104',
  'CNS888',
  '33444555000166',
  'Cartorio com Muitos Usuarios',
  'admin@muitos.com.br',
  '01311100',
  'Rua Oscar Freire',
  '300',
  'Jardins',
  'Sao Paulo',
  'SP',
  'PROFESSIONAL',
  'ACTIVE',
  500,
  20,
  15,
  '2024-05-01 00:00:00',
  '000e8400-e29b-41d4-a716-446655440000'
);

-- ================================================
-- ACTIVATION TOKENS
-- ================================================

-- Token Valido
INSERT INTO activation_tokens (id, tenant_id, token, created_at, expires_at, status)
VALUES (
  'uuid-token-valid',
  '550e8400-e29b-41d4-a716-446655440103',
  'act_550e8400e29b41d4a716446655440103',
  NOW() - INTERVAL '1 hour',
  NOW() + INTERVAL '47 hours',
  'ACTIVE'
);

-- Token Expirado
INSERT INTO activation_tokens (id, tenant_id, token, created_at, expires_at, status)
VALUES (
  'uuid-token-expired',
  '550e8400-e29b-41d4-a716-446655440103',
  'act_expired_550e8400e29b41d4a716446655440103',
  NOW() - INTERVAL '60 days',
  NOW() - INTERVAL '58 days',
  'EXPIRED'
);

-- ================================================
-- FIM DO SETUP
-- ================================================
```

---

### Script de Teardown

```sql
-- ================================================
-- TEARDOWN - RF006 Backend
-- ================================================

DELETE FROM activation_tokens WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440100',
  '550e8400-e29b-41d4-a716-446655440101',
  '550e8400-e29b-41d4-a716-446655440102',
  '550e8400-e29b-41d4-a716-446655440103',
  '550e8400-e29b-41d4-a716-446655440104'
);

DELETE FROM users WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440100',
  '550e8400-e29b-41d4-a716-446655440101',
  '550e8400-e29b-41d4-a716-446655440102',
  '550e8400-e29b-41d4-a716-446655440103',
  '550e8400-e29b-41d4-a716-446655440104'
);

DELETE FROM tenants WHERE id IN (
  '550e8400-e29b-41d4-a716-446655440100',
  '550e8400-e29b-41d4-a716-446655440101',
  '550e8400-e29b-41d4-a716-446655440102',
  '550e8400-e29b-41d4-a716-446655440103',
  '550e8400-e29b-41d4-a716-446655440104'
);

DELETE FROM system_users WHERE id = '000e8400-e29b-41d4-a716-446655440000';
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-SUPERADMIN-01 | Todos | Autenticacao Super Admin |
| MT-TENANT-01 | TC-BE-01 a TC-BE-05, TC-BE-16 a TC-BE-22 | Tenant ativo Professional |
| MT-TENANT-02 | TC-BE-01, TC-BE-02 | Tenant ativo Basic |
| MT-TENANT-03 | TC-BE-01, TC-BE-08 | Tenant ativo Enterprise |
| MT-TENANT-04 | TC-BE-24 a TC-BE-27, TC-BE-31 | Tenant pendente ativacao |
| MT-TENANT-05 | TC-BE-23 | Tenant para teste de downgrade |
| MT-TENANT-NEW-01 | TC-BE-06 | Criacao tenant Professional |
| MT-TENANT-NEW-02 | TC-BE-07 | Criacao tenant Basic |
| MT-TENANT-NEW-03 | TC-BE-08 | Criacao tenant Enterprise |
| MT-TENANT-NEW-04 | TC-BE-15 | Teste falha email |
| MT-TENANT-NEW-05 | TC-BE-28 | CNPJ sem formatacao |
| MT-TENANT-NEW-06 | TC-BE-29 | Razao social limite |
| MT-TOKEN-VALID | TC-BE-24 | Ativacao com sucesso |
| MT-TOKEN-EXPIRED | TC-BE-25 | Token expirado |
| MT-INVALID-CNPJ-01 | TC-BE-09 | CNPJ invalido |
| MT-INVALID-EMAIL-01 | TC-BE-12 | Email invalido |
| MT-INVALID-LONG-01 | TC-BE-30 | Campo longo |
| MT-INCOMPLETE-01 | TC-BE-13 | Campos faltando |
| MT-INVALID-PLANO-01 | TC-BE-* | Plano invalido |
| MT-CEP-VALID | TC-BE-14 | Busca CEP |
| MT-SQL-INJECTION | TC-BE-38 | SQL Injection |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
