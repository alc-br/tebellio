# Massa de Teste - RF###

**Versao:** 1.0
**Data:** YYYY-MM-DD
**RF Relacionado:** [RF### - Nome do Requisito]
**CN Relacionado:** CN-RF###

---

## Resumo da Massa

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Dados Validos | X | MT01-MT09 |
| Dados Invalidos | X | MT10-MT19 |
| Dados de Borda | X | MT20-MT29 |
| Dados de Seguranca | X | MT30-MT39 |
| Dados de Carga | X | MT40-MT49 |
| **TOTAL** | **XX** | - |

---

## Dados Validos (Cenarios Positivos)

### MT01 - Dados para criacao basica

**Usado em:** CN01, CN02

```json
{
  "campo1": "Valor Valido",
  "campo2": "email@exemplo.com",
  "campo3": 100,
  "campo4": true,
  "campo5": "2025-01-15T10:30:00Z"
}
```

| Campo | Valor | Observacao |
|-------|-------|------------|
| campo1 | "Valor Valido" | Texto simples, 12 caracteres |
| campo2 | "email@exemplo.com" | Email valido |
| campo3 | 100 | Numero inteiro positivo |
| campo4 | true | Booleano |
| campo5 | "2025-01-15T10:30:00Z" | Data/hora ISO 8601 |

---

### MT02 - Dados para edicao

**Usado em:** CN03

```json
{
  "id": "uuid-existente",
  "campo1": "Valor Alterado",
  "campo2": "novo@email.com"
}
```

---

### MT03 - Conjunto de registros para listagem

**Usado em:** CN02, CN04

| ID | Campo1 | Campo2 | Campo3 | Ativo |
|----|--------|--------|--------|-------|
| uuid-1 | "Registro 1" | "email1@teste.com" | 10 | true |
| uuid-2 | "Registro 2" | "email2@teste.com" | 20 | true |
| uuid-3 | "Registro 3" | "email3@teste.com" | 30 | true |
| uuid-4 | "Registro 4" | "email4@teste.com" | 40 | false |
| uuid-5 | "Registro 5" | "email5@teste.com" | 50 | true |

---

### MT04 - Dados com campos opcionais preenchidos

**Usado em:** CN01

```json
{
  "campo1": "Valor Completo",
  "campo2": "completo@email.com",
  "campo3": 200,
  "campo4": false,
  "campo5": "2025-06-15T14:00:00Z",
  "campo_opcional1": "Valor opcional",
  "campo_opcional2": "Outro valor opcional"
}
```

---

### MT05 - Dados com campos opcionais vazios

**Usado em:** CN01

```json
{
  "campo1": "Valor Minimo",
  "campo2": "minimo@email.com",
  "campo3": 1,
  "campo4": true,
  "campo_opcional1": null,
  "campo_opcional2": null
}
```

---

## Dados Invalidos (Cenarios Negativos)

### MT10 - Campos obrigatorios vazios

**Usado em:** CN10

```json
{
  "campo1": "",
  "campo2": "email@exemplo.com",
  "campo3": 100
}
```

**Erro esperado:** "campo1 e obrigatorio"

---

### MT11 - Email invalido

**Usado em:** CN11

```json
{
  "campo1": "Valor",
  "campo2": "email_invalido",
  "campo3": 100
}
```

**Erro esperado:** "Email invalido"

---

### MT12 - Registro duplicado

**Usado em:** CN12

```json
{
  "campo1": "Valor Existente",
  "campo2": "novo@email.com"
}
```

**Pre-requisito:** Ja existe registro com campo1="Valor Existente"
**Erro esperado:** "Ja existe registro com este campo1"

---

### MT13 - Formato de data invalido

**Usado em:** CN-negativo (criar se necessario)

```json
{
  "campo1": "Valor",
  "campo5": "15/01/2025"
}
```

**Erro esperado:** "Formato de data invalido. Use ISO 8601"

---

### MT14 - Tipo de dado incorreto

**Usado em:** CN-negativo (criar se necessario)

```json
{
  "campo1": "Valor",
  "campo3": "nao_e_numero"
}
```

**Erro esperado:** "campo3 deve ser um numero"

---

## Dados de Borda (Limites)

### MT20 - Campo no limite maximo

**Usado em:** CN20

```json
{
  "campo1": "[STRING COM 200 CARACTERES - Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation]",
  "campo2": "limite@email.com"
}
```

---

### MT21 - Campo acima do limite

**Usado em:** CN21

```json
{
  "campo1": "[STRING COM 201 CARACTERES - Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation X]",
  "campo2": "limite@email.com"
}
```

**Erro esperado:** "campo1 nao pode exceder 200 caracteres"

---

### MT22 - Numero no limite minimo

**Usado em:** CN22

```json
{
  "campo1": "Valor",
  "campo3": 0
}
```

---

### MT23 - Numero abaixo do limite

**Usado em:** CN23

```json
{
  "campo1": "Valor",
  "campo3": -1
}
```

**Erro esperado:** "campo3 deve ser maior ou igual a 0"

---

### MT24 - Numero no limite maximo

**Usado em:** CN-borda (criar se necessario)

```json
{
  "campo1": "Valor",
  "campo3": 999999999
}
```

---

## Dados de Seguranca

### MT30 - SQL Injection

**Usado em:** CN33

```json
{
  "campo1": "'; DROP TABLE users; --",
  "campo2": "email@teste.com"
}
```

---

### MT31 - XSS Attack

**Usado em:** CN34

```json
{
  "campo1": "<script>alert('XSS')</script>",
  "campo2": "email@teste.com"
}
```

---

### MT32 - Path Traversal

**Usado em:** CN-seguranca (criar se necessario)

```json
{
  "campo1": "../../../etc/passwd",
  "campo2": "email@teste.com"
}
```

---

### MT33 - Caracteres especiais

**Usado em:** CN-seguranca (criar se necessario)

```json
{
  "campo1": "Valor com 'aspas' e \"aspas duplas\" e <tags>",
  "campo2": "email+especial@teste.com"
}
```

---

### MT34 - Unicode e emojis

**Usado em:** CN-seguranca (criar se necessario)

```json
{
  "campo1": "Texto com acentuação: áéíóú e emoji: 😀",
  "campo2": "email@teste.com"
}
```

---

## Dados de Carga (Performance)

### MT40 - Dataset grande para listagem

**Usado em:** CN50, CN51

**Quantidade:** 10.000 registros

**Script de geracao:**

```sql
-- Script para gerar 10.000 registros de teste
INSERT INTO [tabela] (tenant_id, campo1, campo2, campo3, created_by)
SELECT
    'tenant-uuid-teste',
    'Registro ' || generate_series,
    'email' || generate_series || '@teste.com',
    generate_series % 100,
    'user-uuid-teste'
FROM generate_series(1, 10000);
```

---

### MT41 - Dados para teste de concorrencia

**Usado em:** CN-performance (criar se necessario)

| Thread | Operacao | Dados |
|--------|----------|-------|
| T1 | CREATE | campo1="Thread1-Create" |
| T2 | UPDATE | id=uuid-1, campo1="Thread2-Update" |
| T3 | DELETE | id=uuid-2 |
| T4 | READ | id=uuid-3 |
| T5 | CREATE | campo1="Thread5-Create" |

---

## Usuarios de Teste

### MT-USER01 - Admin com todas permissoes

```json
{
  "email": "admin@teste.com",
  "senha": "Admin@123",
  "tenant_id": "tenant-uuid-teste",
  "roles": ["Admin"],
  "permissoes": ["*"]
}
```

---

### MT-USER02 - Usuario com permissao de leitura

```json
{
  "email": "leitor@teste.com",
  "senha": "Leitor@123",
  "tenant_id": "tenant-uuid-teste",
  "roles": ["Viewer"],
  "permissoes": ["read"]
}
```

---

### MT-USER03 - Usuario sem permissao

```json
{
  "email": "sempermissao@teste.com",
  "senha": "SemPerm@123",
  "tenant_id": "tenant-uuid-teste",
  "roles": [],
  "permissoes": []
}
```

---

### MT-USER04 - Usuario de outro tenant

```json
{
  "email": "outro@teste.com",
  "senha": "Outro@123",
  "tenant_id": "outro-tenant-uuid",
  "roles": ["Admin"],
  "permissoes": ["*"]
}
```

---

## Scripts de Setup

### Script de criacao de massa

```sql
-- Arquivo: apoio/scripts/setup-massa-teste.sql

-- Limpar dados anteriores
DELETE FROM [tabela] WHERE tenant_id = 'tenant-uuid-teste';

-- Inserir dados de teste
INSERT INTO [tabela] (id, tenant_id, campo1, campo2, campo3, ativo, created_at, created_by)
VALUES
    ('uuid-1', 'tenant-uuid-teste', 'Registro 1', 'email1@teste.com', 10, true, NOW(), 'user-uuid'),
    ('uuid-2', 'tenant-uuid-teste', 'Registro 2', 'email2@teste.com', 20, true, NOW(), 'user-uuid'),
    ('uuid-3', 'tenant-uuid-teste', 'Registro 3', 'email3@teste.com', 30, true, NOW(), 'user-uuid');
```

---

### Script de limpeza

```sql
-- Arquivo: apoio/scripts/cleanup-massa-teste.sql

DELETE FROM [tabela] WHERE tenant_id = 'tenant-uuid-teste';
```

---

## Mapeamento Cenario x Massa

| Cenario | Massa de Teste | Observacao |
|---------|----------------|------------|
| CN01 | MT01 | Criacao basica |
| CN02 | MT03 | Listagem |
| CN03 | MT02 | Edicao |
| CN10 | MT10 | Campo vazio |
| CN11 | MT11 | Email invalido |
| CN12 | MT12 | Duplicado |
| CN20 | MT20 | Limite maximo |
| CN21 | MT21 | Acima do limite |
| CN30 | MT-USER03 | Sem autenticacao |
| CN31 | MT-USER02 | Sem permissao |
| CN32 | MT-USER04 | Outro tenant |
| CN33 | MT30 | SQL Injection |
| CN34 | MT31 | XSS |
| CN50 | MT40 | Grande volume |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | YYYY-MM-DD | [Nome] | Versao inicial |
