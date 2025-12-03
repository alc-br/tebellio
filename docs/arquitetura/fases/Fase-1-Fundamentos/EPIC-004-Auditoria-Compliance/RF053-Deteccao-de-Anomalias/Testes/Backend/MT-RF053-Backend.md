# Massa de Teste Backend - RF053

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF053 - Deteccao de Anomalias
**TC Relacionado:** TC-RF053-Backend
**Tipo:** Backend (API/Engine)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Tenants | 2 | MT-TENANT-A, MT-TENANT-B |
| Usuarios | 4 | MT-USER-01 a MT-USER-04 |
| Regras de Deteccao | 8 | MT-REGRA-01 a MT-REGRA-08 |
| Anomalias | 6 | MT-ANOMALIA-01 a MT-ANOMALIA-06 |
| Eventos de Teste | 5 conjuntos | MT-EVENTOS-01 a MT-EVENTOS-05 |
| Configuracoes de Alerta | 3 | MT-ALERT-CONFIG-01 a MT-ALERT-CONFIG-03 |

---

## Tenants

### MT-TENANT-A - Cartorio Principal

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-A |
| **UUID** | 550e8400-e29b-41d4-a716-446655440000 |
| **Nome** | Cartorio do 1o Oficio de Notas |
| **CNPJ** | 12.345.678/0001-01 |
| **Status** | ATIVO |

```sql
INSERT INTO tenants (id, nome, cnpj, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440000',
  'Cartorio do 1o Oficio de Notas',
  '12345678000101',
  'ATIVO',
  '2024-01-01 00:00:00'
);
```

---

### MT-TENANT-B - Cartorio Secundario

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-B |
| **UUID** | 550e8400-e29b-41d4-a716-446655440001 |
| **Nome** | Cartorio do 2o Oficio de Notas |
| **Status** | ATIVO |

```sql
INSERT INTO tenants (id, nome, cnpj, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440001',
  'Cartorio do 2o Oficio de Notas',
  '98765432000199',
  'ATIVO',
  '2024-02-01 00:00:00'
);
```

---

## Usuarios

### MT-USER-01 - Usuario Normal Tenant A

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440010 |
| **Tenant** | MT-TENANT-A |
| **Email** | user@cartorio-a.com.br |
| **Senha** | User@123 |
| **Nome** | Usuario Teste A |
| **Status** | ATIVO |
| **Roles** | ["Operador"] |

```sql
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440010',
  '550e8400-e29b-41d4-a716-446655440000',
  'user@cartorio-a.com.br',
  '$2b$12$hashedPassword...',
  'Usuario Teste A',
  'ATIVO',
  '["Operador"]',
  '2024-01-01 00:00:00'
);
```

---

### MT-USER-ADMIN - Admin Tenant A

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-ADMIN |
| **UUID** | 550e8400-e29b-41d4-a716-446655440011 |
| **Tenant** | MT-TENANT-A |
| **Email** | admin@cartorio-a.com.br |
| **Senha** | Admin@123 |
| **Nome** | Administrador A |
| **Status** | ATIVO |
| **Roles** | ["Admin", "Seguranca"] |

```sql
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440011',
  '550e8400-e29b-41d4-a716-446655440000',
  'admin@cartorio-a.com.br',
  '$2b$12$hashedPasswordAdmin...',
  'Administrador A',
  'ATIVO',
  '["Admin", "Seguranca"]',
  '2024-01-01 00:00:00'
);
```

---

### MT-USER-OPERADOR - Operador Tenant A

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-OPERADOR |
| **UUID** | 550e8400-e29b-41d4-a716-446655440012 |
| **Tenant** | MT-TENANT-A |
| **Email** | operador@cartorio-a.com.br |
| **Senha** | Oper@123 |
| **Roles** | ["Operador"] |

---

### MT-USER-TENANT-B - Usuario Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-TENANT-B |
| **UUID** | 550e8400-e29b-41d4-a716-446655440013 |
| **Tenant** | MT-TENANT-B |
| **Email** | user@cartorio-b.com.br |
| **Roles** | ["Operador"] |

---

## Regras de Deteccao

### MT-REGRA-01 - BRUTE_FORCE

| Campo | Valor |
|-------|-------|
| **ID** | MT-REGRA-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440100 |
| **Tenant** | MT-TENANT-A |
| **Nome** | BRUTE_FORCE |
| **Tipo** | BRUTE_FORCE |
| **Threshold** | 5 tentativas em 5 minutos |
| **Acao Automatica** | BLOQUEAR_USUARIO |
| **Duracao Bloqueio** | 15 minutos |
| **Status** | ATIVO |

```sql
INSERT INTO anomaly_rules (id, tenant_id, nome, tipo, threshold_config, acao_automatica, ativo, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440100',
  '550e8400-e29b-41d4-a716-446655440000',
  'BRUTE_FORCE',
  'BRUTE_FORCE',
  '{"tentativas": 5, "janela_minutos": 5}',
  'BLOQUEAR_USUARIO',
  true,
  '2024-01-01 00:00:00'
);
```

---

### MT-REGRA-02 - MASS_DOWNLOAD

| Campo | Valor |
|-------|-------|
| **ID** | MT-REGRA-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440101 |
| **Tipo** | MASS_DOWNLOAD |
| **Threshold** | 50 downloads em 10 minutos |
| **Acao** | ALERTA |

```sql
INSERT INTO anomaly_rules (id, tenant_id, nome, tipo, threshold_config, acao_automatica, ativo, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440101',
  '550e8400-e29b-41d4-a716-446655440000',
  'MASS_DOWNLOAD',
  'MASS_DOWNLOAD',
  '{"downloads_max": 50, "janela_minutos": 10}',
  'ALERTA',
  true,
  '2024-01-01 00:00:00'
);
```

---

### MT-REGRA-03 - OFF_HOURS_ACCESS

| Campo | Valor |
|-------|-------|
| **ID** | MT-REGRA-03 |
| **Tipo** | OFF_HOURS_ACCESS |
| **Horario Permitido** | 06:00 - 22:00 |
| **Dias** | Segunda a Sexta |
| **Acao** | ALERTA |

```sql
INSERT INTO anomaly_rules (id, tenant_id, nome, tipo, threshold_config, acao_automatica, ativo, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440102',
  '550e8400-e29b-41d4-a716-446655440000',
  'OFF_HOURS_ACCESS',
  'OFF_HOURS_ACCESS',
  '{"horario_inicio": "06:00", "horario_fim": "22:00", "dias": ["seg", "ter", "qua", "qui", "sex"]}',
  'ALERTA',
  true,
  '2024-01-01 00:00:00'
);
```

---

### MT-REGRA-04 - UNUSUAL_IP

| Campo | Valor |
|-------|-------|
| **ID** | MT-REGRA-04 |
| **Tipo** | UNUSUAL_IP |
| **Acao** | REQUERER_MFA |

---

### MT-REGRA-05 - MULTIPLE_SESSIONS

| Campo | Valor |
|-------|-------|
| **ID** | MT-REGRA-05 |
| **Tipo** | MULTIPLE_SESSIONS |
| **Threshold** | Mais de 3 sessoes |
| **Acao** | ALERTA |

---

### MT-REGRA-06 - PRIVILEGE_ESCALATION

| Campo | Valor |
|-------|-------|
| **ID** | MT-REGRA-06 |
| **Tipo** | PRIVILEGE_ESCALATION |
| **Threshold** | Qualquer tentativa |
| **Acao** | BLOQUEAR_SESSAO |

---

### MT-REGRA-07 - DATA_EXFILTRATION

| Campo | Valor |
|-------|-------|
| **ID** | MT-REGRA-07 |
| **Tipo** | DATA_EXFILTRATION |
| **Threshold** | Mais de 100 registros exportados |
| **Acao** | ALERTA_USUARIO |

---

### MT-REGRA-08 - CROSS_TENANT

| Campo | Valor |
|-------|-------|
| **ID** | MT-REGRA-08 |
| **Tipo** | CROSS_TENANT |
| **Threshold** | Qualquer tentativa |
| **Acao** | BLOQUEAR_SESSAO |

---

## Anomalias

### MT-ANOMALIA-01 - Brute Force Detectado

| Campo | Valor |
|-------|-------|
| **ID** | MT-ANOMALIA-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440200 |
| **Tenant** | MT-TENANT-A |
| **Regra** | MT-REGRA-01 |
| **Usuario** | MT-USER-01 |
| **Severidade** | CRITICA |
| **Status** | ABERTA |
| **IP Origem** | 192.168.1.100 |
| **Detalhes** | 7 tentativas de login falhadas em 3 minutos |

```sql
INSERT INTO anomalias (id, tenant_id, regra_id, usuario_id, severidade, status, detalhes, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440200',
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440100',
  '550e8400-e29b-41d4-a716-446655440010',
  'CRITICA',
  'ABERTA',
  '{"tentativas": 7, "ip_origem": "192.168.1.100", "janela_tempo": "3 minutos"}',
  '2025-12-01 10:05:00'
);
```

---

### MT-ANOMALIA-02 - Mass Download

| Campo | Valor |
|-------|-------|
| **ID** | MT-ANOMALIA-02 |
| **Regra** | MASS_DOWNLOAD |
| **Severidade** | ALTA |
| **Detalhes** | 65 documentos baixados em 8 minutos |

---

### MT-ANOMALIA-03 - Acesso Fora do Horario

| Campo | Valor |
|-------|-------|
| **ID** | MT-ANOMALIA-03 |
| **Regra** | OFF_HOURS_ACCESS |
| **Severidade** | MEDIA |
| **Horario** | 23:30 |

---

### MT-ANOMALIA-04 - IP Incomum

| Campo | Valor |
|-------|-------|
| **ID** | MT-ANOMALIA-04 |
| **Regra** | UNUSUAL_IP |
| **Severidade** | ALTA |
| **IP** | 185.220.101.1 (Russia) |

---

### MT-ANOMALIA-05 - Tentativa Cross-Tenant

| Campo | Valor |
|-------|-------|
| **ID** | MT-ANOMALIA-05 |
| **Regra** | CROSS_TENANT |
| **Severidade** | CRITICA |
| **Usuario Tenant** | A |
| **Recurso Tenant** | B |

---

### MT-ANOMALIA-06 - Resolvida como Falso Positivo

| Campo | Valor |
|-------|-------|
| **ID** | MT-ANOMALIA-06 |
| **Status** | RESOLVIDA |
| **Resolucao** | FALSO_POSITIVO |
| **Justificativa** | Usuario esqueceu senha |

---

## Eventos de Teste

### MT-EVENTOS-01 - Sequencia de Login Falhado

| Evento | Timestamp | Usuario | IP | Resultado |
|--------|-----------|---------|-----|-----------|
| 1 | 10:00:00 | MT-USER-01 | 192.168.1.100 | FALHA |
| 2 | 10:00:30 | MT-USER-01 | 192.168.1.100 | FALHA |
| 3 | 10:01:00 | MT-USER-01 | 192.168.1.100 | FALHA |
| 4 | 10:01:30 | MT-USER-01 | 192.168.1.100 | FALHA |
| 5 | 10:02:00 | MT-USER-01 | 192.168.1.100 | FALHA |

---

### MT-EVENTOS-02 - Downloads em Massa

| Evento | Timestamp | Usuario | Documento ID |
|--------|-----------|---------|--------------|
| 1-65 | 10:00:00 - 10:08:00 | MT-USER-01 | doc-001 a doc-065 |

---

### MT-EVENTOS-03 - Logins de IPs Diversos

| Evento | Timestamp | Usuario | IP | Pais |
|--------|-----------|---------|-----|------|
| 1 | 09:00:00 | MT-USER-01 | 192.168.1.1 | Brasil |
| 2 | 14:00:00 | MT-USER-01 | 185.220.101.1 | Russia |

---

### MT-EVENTOS-04 - Sessoes Multiplas

| Sessao | IP | User-Agent | Timestamp |
|--------|-----|-----------|-----------|
| 1 | 192.168.1.1 | Chrome/Windows | 10:00:00 |
| 2 | 192.168.1.2 | Firefox/Linux | 10:05:00 |
| 3 | 192.168.1.3 | Safari/Mac | 10:10:00 |
| 4 | 192.168.1.4 | Chrome/Android | 10:15:00 |

---

### MT-EVENTOS-05 - Tentativa de Elevacao de Privilegio

| Evento | Endpoint | Metodo | Perfil Usuario | Perfil Necessario |
|--------|----------|--------|----------------|-------------------|
| 1 | /api/admin/usuarios | POST | Operador | Admin |

---

## Configuracoes de Alerta

### MT-ALERT-CONFIG-01 - Email Admin

| Campo | Valor |
|-------|-------|
| **ID** | MT-ALERT-CONFIG-01 |
| **Tenant** | MT-TENANT-A |
| **Canal** | EMAIL |
| **Destinatario** | admin@cartorio-a.com.br |
| **Severidades** | CRITICA, ALTA |
| **Ativo** | Sim |

```sql
INSERT INTO alert_configs (id, tenant_id, canal, destinatario, severidades, ativo)
VALUES (
  '550e8400-e29b-41d4-a716-446655440300',
  '550e8400-e29b-41d4-a716-446655440000',
  'EMAIL',
  'admin@cartorio-a.com.br',
  '["CRITICA", "ALTA"]',
  true
);
```

---

### MT-ALERT-CONFIG-02 - Webhook Externo

| Campo | Valor |
|-------|-------|
| **ID** | MT-ALERT-CONFIG-02 |
| **Canal** | WEBHOOK |
| **URL** | https://external-system.com/webhooks/anomalias |
| **Secret** | webhook-secret-key |
| **Severidades** | CRITICA |

---

### MT-ALERT-CONFIG-03 - Consolidacao

| Campo | Valor |
|-------|-------|
| **ID** | MT-ALERT-CONFIG-03 |
| **Consolidar** | Sim |
| **Janela** | 10 minutos |
| **Similaridade** | Usuario + Regra + IP |

---

## Dados Historicos

### MT-LOGS-HISTORICOS - Ultimos 7 Dias

```sql
-- 15000 eventos de login dos ultimos 7 dias
-- 23 anomalias que seriam detectadas
-- Distribuicao:
--   - BRUTE_FORCE: 8 ocorrencias
--   - MASS_DOWNLOAD: 5 ocorrencias
--   - OFF_HOURS: 10 ocorrencias
```

---

## Scripts de Setup

### Script Completo de Setup

```sql
-- ================================================
-- MASSA DE TESTE - RF053 Backend
-- ================================================

-- Limpar dados existentes
DELETE FROM anomalias WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);
DELETE FROM anomaly_rules WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);
DELETE FROM alert_configs WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);
DELETE FROM users WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);
DELETE FROM tenants WHERE id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);

-- Inserir Tenants
INSERT INTO tenants (id, nome, cnpj, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440000', 'Cartorio do 1o Oficio de Notas', '12345678000101', 'ATIVO', '2024-01-01 00:00:00'),
('550e8400-e29b-41d4-a716-446655440001', 'Cartorio do 2o Oficio de Notas', '98765432000199', 'ATIVO', '2024-02-01 00:00:00');

-- Inserir Usuarios
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440000', 'user@cartorio-a.com.br', '$2b$12$hashedPassword1', 'Usuario Teste A', 'ATIVO', '["Operador"]', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440011', '550e8400-e29b-41d4-a716-446655440000', 'admin@cartorio-a.com.br', '$2b$12$hashedPassword2', 'Administrador A', 'ATIVO', '["Admin", "Seguranca"]', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440012', '550e8400-e29b-41d4-a716-446655440000', 'operador@cartorio-a.com.br', '$2b$12$hashedPassword3', 'Operador A', 'ATIVO', '["Operador"]', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440013', '550e8400-e29b-41d4-a716-446655440001', 'user@cartorio-b.com.br', '$2b$12$hashedPassword4', 'Usuario B', 'ATIVO', '["Operador"]', '2024-02-01');

-- Inserir Regras
INSERT INTO anomaly_rules (id, tenant_id, nome, tipo, threshold_config, acao_automatica, ativo, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440100', '550e8400-e29b-41d4-a716-446655440000', 'BRUTE_FORCE', 'BRUTE_FORCE', '{"tentativas": 5, "janela_minutos": 5}', 'BLOQUEAR_USUARIO', true, '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440101', '550e8400-e29b-41d4-a716-446655440000', 'MASS_DOWNLOAD', 'MASS_DOWNLOAD', '{"downloads_max": 50, "janela_minutos": 10}', 'ALERTA', true, '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440102', '550e8400-e29b-41d4-a716-446655440000', 'OFF_HOURS_ACCESS', 'OFF_HOURS_ACCESS', '{"horario_inicio": "06:00", "horario_fim": "22:00"}', 'ALERTA', true, '2024-01-01');

-- Inserir Configuracoes de Alerta
INSERT INTO alert_configs (id, tenant_id, canal, destinatario, severidades, ativo) VALUES
('550e8400-e29b-41d4-a716-446655440300', '550e8400-e29b-41d4-a716-446655440000', 'EMAIL', 'admin@cartorio-a.com.br', '["CRITICA", "ALTA"]', true);
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-TENANT-A | Todos | Tenant principal de testes |
| MT-TENANT-B | TC-BE-14, TC-BE-34 | Testes cross-tenant |
| MT-USER-01 | TC-BE-07 a TC-BE-14 | Usuario para testes de deteccao |
| MT-USER-ADMIN | TC-BE-01 a TC-BE-06 | Admin para configuracoes |
| MT-REGRA-01 | TC-BE-07, TC-BE-28 | Regra BRUTE_FORCE |
| MT-REGRA-02 | TC-BE-08 | Regra MASS_DOWNLOAD |
| MT-ANOMALIA-01 | TC-BE-24, TC-BE-25 | Anomalia para investigacao |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
