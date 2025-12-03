# Cenários de Teste - RF050 Backend

**Versão:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF050 - Trilha de Auditoria Completa
**Categoria:** Backend API Tests
**Status:** Em Desenvolvimento

---

## Índice de Cenários

| ID | Cenário | Prioridade | Complexidade |
|----|---------|------------|--------------|
| CN-BE-001 | Registrar evento de auditoria simples | Alta | Baixa |
| CN-BE-002 | Registrar evento com todos os campos | Alta | Média |
| CN-BE-003 | Validar campos obrigatórios | Alta | Baixa |
| CN-BE-004 | Registrar evento de login bem-sucedido | Alta | Média |
| CN-BE-005 | Registrar evento de login falho | Alta | Média |
| CN-BE-006 | Registrar logout com duração de sessão | Média | Média |
| CN-BE-007 | Registrar alteração de dados (UPDATE) | Alta | Alta |
| CN-BE-008 | Calcular diff entre estados | Alta | Alta |
| CN-BE-009 | Mascarar campos sensíveis | Alta | Média |
| CN-BE-010 | Calcular hash de integridade | Alta | Média |
| CN-BE-011 | Validar hash chain | Alta | Alta |
| CN-BE-012 | Bloquear UPDATE em logs | Crítica | Baixa |
| CN-BE-013 | Bloquear DELETE em logs | Crítica | Baixa |
| CN-BE-014 | Registrar evento assíncrono | Média | Média |
| CN-BE-015 | Registrar evento em lote | Média | Alta |
| CN-BE-016 | Capturar contexto completo (IP, user-agent) | Alta | Média |
| CN-BE-017 | Registrar evento de sistema (user=SYSTEM) | Média | Baixa |
| CN-BE-018 | Registrar tentativa de acesso negado | Alta | Média |
| CN-BE-019 | Registrar operação cross-tenant bloqueada | Alta | Média |
| CN-BE-020 | Consultar logs por tenant | Alta | Média |
| CN-BE-021 | Consultar logs por usuário | Alta | Média |
| CN-BE-022 | Consultar logs por recurso | Alta | Média |
| CN-BE-023 | Consultar logs por período | Alta | Média |
| CN-BE-024 | Filtrar logs por tipo de ação | Média | Baixa |
| CN-BE-025 | Filtrar logs por status | Média | Baixa |
| CN-BE-026 | Verificar integridade de log individual | Alta | Média |
| CN-BE-027 | Verificar integridade de hash chain completo | Alta | Alta |
| CN-BE-028 | Detectar tentativa de adulteração | Crítica | Alta |
| CN-BE-029 | Aplicar política de retenção | Média | Alta |
| CN-BE-030 | Mover logs para cold storage | Baixa | Alta |

---

## CN-BE-001: Registrar Evento de Auditoria Simples

### Descrição
Verificar que o sistema registra corretamente um evento de auditoria básico com campos mínimos obrigatórios.

### Pré-condições
- Sistema de auditoria inicializado
- Tenant ativo
- Usuário autenticado

### Dados de Entrada
```json
{
  "action": "CREATE",
  "resource_type": "livro",
  "resource_id": "550e8400-e29b-41d4-a716-446655440000",
  "tenant_id": "123e4567-e89b-12d3-a456-426614174000",
  "user_id": "789e4567-e89b-12d3-a456-426614174111"
}
```

### Passos
1. Executar ação CREATE em um livro
2. Sistema intercepta ação
3. Sistema captura contexto
4. Sistema persiste log de auditoria

### Resultado Esperado
- Log criado com sucesso
- Status HTTP 201
- Resposta contém:
  - `id` (UUID)
  - `timestamp` (UTC)
  - `tenant_id`
  - `user_id`
  - `action = "CREATE"`
  - `resource_type = "livro"`
  - `resource_id`
  - `hash` (SHA-256)

### Critérios de Aceite
- [ ] Log persiste no banco de dados
- [ ] Timestamp está em UTC
- [ ] Hash é calculado corretamente
- [ ] Todos os campos obrigatórios presentes

---

## CN-BE-002: Registrar Evento com Todos os Campos

### Descrição
Verificar que o sistema registra corretamente um evento completo com todos os campos disponíveis.

### Pré-condições
- Sistema de auditoria inicializado
- Tenant ativo
- Usuário autenticado com sessão ativa

### Dados de Entrada
```json
{
  "tenant_id": "123e4567-e89b-12d3-a456-426614174000",
  "user_id": "789e4567-e89b-12d3-a456-426614174111",
  "session_id": "999e4567-e89b-12d3-a456-426614174222",
  "action": "UPDATE",
  "resource_type": "ato",
  "resource_id": "550e8400-e29b-41d4-a716-446655440000",
  "old_values": {"status": "RASCUNHO", "numero": 1},
  "new_values": {"status": "PUBLICADO", "numero": 1},
  "ip_address": "192.168.1.100",
  "user_agent": "Mozilla/5.0",
  "request_id": "req-12345",
  "duration_ms": 156
}
```

### Passos
1. Executar UPDATE em um ato
2. Sistema captura estado anterior
3. Sistema aplica alteração
4. Sistema captura novo estado
5. Sistema calcula diff
6. Sistema persiste log completo

### Resultado Esperado
- Log completo criado
- Todos os campos preenchidos
- `old_values` e `new_values` preservados
- Hash chain calculado (inclui `previous_hash`)

### Critérios de Aceite
- [ ] Todos os campos presentes e válidos
- [ ] old_values e new_values são JSONB válidos
- [ ] IP address formato correto
- [ ] Duration em milissegundos
- [ ] Hash chain vinculado ao log anterior

---

## CN-BE-003: Validar Campos Obrigatórios

### Descrição
Verificar que o sistema valida e rejeita logs sem campos obrigatórios.

### Pré-condições
- Sistema de auditoria ativo

### Cenários de Teste

#### Cenário 3.1: Falta tenant_id
```json
{
  "user_id": "789e4567-e89b-12d3-a456-426614174111",
  "action": "CREATE",
  "resource_type": "livro"
}
```
**Resultado Esperado:**
- HTTP 400 Bad Request
- Mensagem: "Campo obrigatório 'tenant_id' ausente"

#### Cenário 3.2: Falta user_id
```json
{
  "tenant_id": "123e4567-e89b-12d3-a456-426614174000",
  "action": "CREATE",
  "resource_type": "livro"
}
```
**Resultado Esperado:**
- HTTP 400 Bad Request
- Mensagem: "Campo obrigatório 'user_id' ausente"

#### Cenário 3.3: Falta action
```json
{
  "tenant_id": "123e4567-e89b-12d3-a456-426614174000",
  "user_id": "789e4567-e89b-12d3-a456-426614174111",
  "resource_type": "livro"
}
```
**Resultado Esperado:**
- HTTP 400 Bad Request
- Mensagem: "Campo obrigatório 'action' ausente"

#### Cenário 3.4: Action inválida
```json
{
  "tenant_id": "123e4567-e89b-12d3-a456-426614174000",
  "user_id": "789e4567-e89b-12d3-a456-426614174111",
  "action": "INVALID_ACTION",
  "resource_type": "livro"
}
```
**Resultado Esperado:**
- HTTP 400 Bad Request
- Mensagem: "Action inválida. Valores aceitos: CREATE, READ, UPDATE, DELETE, LOGIN, LOGOUT..."

### Critérios de Aceite
- [ ] Sistema rejeita logs incompletos
- [ ] Mensagens de erro são claras
- [ ] Nenhum log parcial persiste no banco

---

## CN-BE-004: Registrar Evento de Login Bem-Sucedido

### Descrição
Verificar que o sistema registra corretamente um evento de login com sucesso.

### Pré-condições
- Sistema de autenticação ativo
- Usuário com credenciais válidas

### Dados de Entrada
```json
{
  "email": "user@example.com",
  "password": "senha123",
  "ip_address": "192.168.1.50",
  "user_agent": "Mozilla/5.0 (Windows NT 10.0)"
}
```

### Passos
1. POST /api/auth/login
2. Sistema valida credenciais
3. Sistema gera sessão e token
4. Sistema registra evento LOGIN_SUCCESS

### Resultado Esperado
```json
{
  "id": "uuid",
  "timestamp": "2025-12-01T10:00:00Z",
  "tenant_id": "tenant-uuid",
  "user_id": "user-uuid",
  "session_id": "session-uuid",
  "action": "LOGIN_SUCCESS",
  "resource_type": "auth",
  "ip_address": "192.168.1.50",
  "user_agent": "Mozilla/5.0 (Windows NT 10.0)",
  "status": "SUCCESS",
  "new_values": {
    "auth_method": "password",
    "device_type": "desktop",
    "browser": "Chrome"
  }
}
```

### Critérios de Aceite
- [ ] Log de LOGIN_SUCCESS criado
- [ ] Session_id gerado e registrado
- [ ] IP e user_agent capturados
- [ ] Informações de dispositivo extraídas
- [ ] Token retornado ao cliente

---

## CN-BE-005: Registrar Evento de Login Falho

### Descrição
Verificar que o sistema registra tentativas de login com falha para detecção de ataques.

### Pré-condições
- Sistema de autenticação ativo

### Cenários

#### Cenário 5.1: Senha Incorreta
```json
{
  "email": "user@example.com",
  "password": "senha_errada",
  "ip_address": "192.168.1.50"
}
```

**Resultado Esperado:**
```json
{
  "action": "LOGIN_FAILED",
  "status": "ERROR",
  "error_message": "Credenciais inválidas",
  "new_values": {
    "failure_reason": "invalid_password",
    "attempt_count": 1
  }
}
```

#### Cenário 5.2: Usuário Inexistente
```json
{
  "email": "naoexiste@example.com",
  "password": "senha123"
}
```

**Resultado Esperado:**
```json
{
  "action": "LOGIN_FAILED",
  "status": "ERROR",
  "error_message": "Credenciais inválidas",
  "new_values": {
    "failure_reason": "user_not_found",
    "email_attempted": "naoexiste@example.com"
  }
}
```

#### Cenário 5.3: Conta Bloqueada
```json
{
  "email": "blocked@example.com",
  "password": "senha123"
}
```

**Resultado Esperado:**
```json
{
  "action": "LOGIN_FAILED",
  "status": "DENIED",
  "error_message": "Conta bloqueada",
  "new_values": {
    "failure_reason": "account_blocked",
    "blocked_until": "2025-12-01T12:00:00Z"
  }
}
```

### Critérios de Aceite
- [ ] Todas as tentativas falhas são registradas
- [ ] Motivo da falha é registrado
- [ ] Contador de tentativas incrementado
- [ ] IP do atacante registrado
- [ ] Após 5 tentativas, conta temporariamente bloqueada

---

## CN-BE-006: Registrar Logout com Duração de Sessão

### Descrição
Verificar que o sistema registra logout e calcula duração da sessão.

### Pré-condições
- Usuário autenticado com sessão ativa

### Dados de Entrada
```json
{
  "session_id": "999e4567-e89b-12d3-a456-426614174222",
  "user_id": "789e4567-e89b-12d3-a456-426614174111"
}
```

### Passos
1. POST /api/auth/logout
2. Sistema captura sessão atual
3. Sistema calcula tempo de sessão
4. Sistema invalida token
5. Sistema registra evento LOGOUT

### Resultado Esperado
```json
{
  "action": "LOGOUT",
  "status": "SUCCESS",
  "session_id": "999e4567-e89b-12d3-a456-426614174222",
  "new_values": {
    "session_duration_minutes": 45,
    "logout_type": "explicit",
    "login_time": "2025-12-01T10:00:00Z",
    "logout_time": "2025-12-01T10:45:00Z"
  }
}
```

### Critérios de Aceite
- [ ] Evento LOGOUT registrado
- [ ] Duração da sessão calculada corretamente
- [ ] Token invalidado
- [ ] Tipo de logout identificado (explicit vs timeout)

---

## CN-BE-007: Registrar Alteração de Dados (UPDATE)

### Descrição
Verificar que o sistema registra corretamente alterações em entidades, mantendo histórico completo.

### Pré-condições
- Livro existente no banco
- Usuário com permissão de edição

### Estado Inicial
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "nome": "Livro de Notas 1",
  "numero": 1,
  "status": "ABERTO",
  "data_abertura": "2025-01-01"
}
```

### Dados de Alteração
```json
{
  "nome": "Livro de Notas 001",
  "status": "ENCERRADO",
  "data_encerramento": "2025-12-01"
}
```

### Passos
1. PUT /api/livros/{id}
2. Sistema captura estado atual (before)
3. Sistema aplica alterações
4. Sistema captura novo estado (after)
5. Sistema registra log de auditoria

### Resultado Esperado
```json
{
  "action": "UPDATE",
  "resource_type": "livro",
  "resource_id": "550e8400-e29b-41d4-a716-446655440000",
  "status": "SUCCESS",
  "old_values": {
    "nome": "Livro de Notas 1",
    "status": "ABERTO",
    "data_encerramento": null
  },
  "new_values": {
    "nome": "Livro de Notas 001",
    "status": "ENCERRADO",
    "data_encerramento": "2025-12-01"
  }
}
```

### Critérios de Aceite
- [ ] Estado anterior capturado corretamente
- [ ] Novo estado capturado corretamente
- [ ] Apenas campos alterados registrados
- [ ] Alteração e log salvos em transação única
- [ ] Rollback de alteração também reverte log

---

## CN-BE-008: Calcular Diff Entre Estados

### Descrição
Verificar que o sistema identifica precisamente quais campos foram alterados.

### Pré-condições
- Entidade com múltiplos campos

### Estado Anterior
```json
{
  "id": "uuid",
  "nome": "Livro A",
  "numero": 1,
  "status": "ABERTO",
  "folhas_usadas": 50,
  "observacao": "Teste"
}
```

### Estado Novo
```json
{
  "id": "uuid",
  "nome": "Livro A",
  "numero": 1,
  "status": "ENCERRADO",
  "folhas_usadas": 100,
  "observacao": "Teste"
}
```

### Resultado Esperado
```json
{
  "changes": [
    {
      "field": "status",
      "old_value": "ABERTO",
      "new_value": "ENCERRADO"
    },
    {
      "field": "folhas_usadas",
      "old_value": 50,
      "new_value": 100
    }
  ],
  "fields_changed": 2,
  "fields_unchanged": 4
}
```

### Critérios de Aceite
- [ ] Apenas campos alterados no diff
- [ ] Campos inalterados não aparecem
- [ ] Tipos de dados preservados (número não vira string)
- [ ] NULL e undefined tratados corretamente

---

## CN-BE-009: Mascarar Campos Sensíveis

### Descrição
Verificar que o sistema mascara automaticamente campos sensíveis antes de persistir no log.

### Pré-condições
- Entidade com campos marcados como sensíveis

### Cenários

#### Cenário 9.1: Alteração de Senha
```json
{
  "old_values": {
    "password_hash": "$2b$10$abc..."
  },
  "new_values": {
    "password_hash": "$2b$10$xyz..."
  }
}
```

**Resultado Esperado:**
```json
{
  "old_values": {
    "password_hash": "***MASKED***"
  },
  "new_values": {
    "password_hash": "***MASKED***"
  }
}
```

#### Cenário 9.2: Dados Pessoais Sensíveis
```json
{
  "old_values": {
    "cpf": "123.456.789-00",
    "conta_bancaria": "12345-6"
  },
  "new_values": {
    "cpf": "987.654.321-00",
    "conta_bancaria": "98765-4"
  }
}
```

**Resultado Esperado:**
```json
{
  "old_values": {
    "cpf": "***.***.789-00",
    "conta_bancaria": "***MASKED***"
  },
  "new_values": {
    "cpf": "***.***.321-00",
    "conta_bancaria": "***MASKED***"
  }
}
```

### Critérios de Aceite
- [ ] Senhas sempre mascaradas
- [ ] CPF parcialmente mascarado
- [ ] Dados bancários completamente mascarados
- [ ] Sistema configurável (lista de campos sensíveis)

---

## CN-BE-010: Calcular Hash de Integridade

### Descrição
Verificar que o sistema calcula corretamente hash SHA-256 para cada log.

### Pré-condições
- Log de auditoria criado

### Dados do Log
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "timestamp": "2025-12-01T10:00:00.000Z",
  "tenant_id": "123e4567-e89b-12d3-a456-426614174000",
  "user_id": "789e4567-e89b-12d3-a456-426614174111",
  "action": "CREATE",
  "resource_type": "livro",
  "resource_id": "550e8400-e29b-41d4-a716-446655440000"
}
```

### Cálculo do Hash
```
input = JSON.stringify(log, fields_sorted)
hash = SHA256(input)
```

### Resultado Esperado
```json
{
  "hash": "a3c5f7e9d1b2c4a6f8e0d2b4c6a8f0e2d4b6c8a0f2e4d6b8c0a2f4e6d8b0c2a4"
}
```

### Validação
1. Recriar hash com mesmos dados
2. Comparar hashes
3. Hashes devem ser idênticos

### Critérios de Aceite
- [ ] Hash calculado em SHA-256
- [ ] Hash sempre de 64 caracteres hexadecimal
- [ ] Mesmos dados sempre geram mesmo hash
- [ ] Qualquer alteração muda completamente o hash

---

## CN-BE-011: Validar Hash Chain

### Descrição
Verificar que cada log referencia corretamente o hash do log anterior, formando uma cadeia imutável.

### Pré-condições
- Múltiplos logs de auditoria sequenciais

### Sequência de Logs

#### Log N-1
```json
{
  "id": "log-001",
  "timestamp": "2025-12-01T10:00:00Z",
  "action": "CREATE",
  "hash": "abc123...",
  "previous_hash": "000000..."
}
```

#### Log N
```json
{
  "id": "log-002",
  "timestamp": "2025-12-01T10:01:00Z",
  "action": "UPDATE",
  "previous_hash": "abc123...",
  "hash": "def456..."
}
```

#### Log N+1
```json
{
  "id": "log-003",
  "timestamp": "2025-12-01T10:02:00Z",
  "action": "DELETE",
  "previous_hash": "def456...",
  "hash": "ghi789..."
}
```

### Validação
```typescript
function validateChain(logs: AuditLog[]): boolean {
  for (let i = 1; i < logs.length; i++) {
    if (logs[i].previous_hash !== logs[i-1].hash) {
      return false;
    }
  }
  return true;
}
```

### Critérios de Aceite
- [ ] Cada log referencia hash do anterior
- [ ] Primeiro log tem previous_hash = genesis
- [ ] Chain contínua sem quebras
- [ ] Validação detecta qualquer quebra na chain

---

## CN-BE-012: Bloquear UPDATE em Logs

### Descrição
Verificar que triggers de banco de dados bloqueiam tentativas de alteração em logs de auditoria.

### Pré-condições
- Log de auditoria existente no banco

### Tentativa de Alteração
```sql
UPDATE audit_logs
SET action = 'MODIFIED',
    status = 'TAMPERED'
WHERE id = '550e8400-e29b-41d4-a716-446655440000';
```

### Resultado Esperado
```
ERROR: Operação não permitida
DETAIL: Logs de auditoria são imutáveis
HINT: Registros de auditoria não podem ser alterados
```

### Verificações Adicionais
1. Tentar UPDATE via ORM
2. Tentar UPDATE direto no banco
3. Tentar UPDATE como superuser
4. Tentar UPDATE com trigger desabilitado (deve falhar)

### Critérios de Aceite
- [ ] UPDATE bloqueado em qualquer circunstância
- [ ] Mensagem de erro clara
- [ ] Tentativa de UPDATE é registrada em log separado
- [ ] Trigger não pode ser desabilitado sem permissão especial

---

## CN-BE-013: Bloquear DELETE em Logs

### Descrição
Verificar que triggers bloqueiam exclusão de logs de auditoria.

### Pré-condições
- Log de auditoria existente

### Tentativa de Exclusão
```sql
DELETE FROM audit_logs
WHERE id = '550e8400-e29b-41d4-a716-446655440000';
```

### Resultado Esperado
```
ERROR: Operação não permitida
DETAIL: Logs de auditoria não podem ser excluídos
HINT: Use políticas de retenção para arquivamento
```

### Cenários Adicionais

#### Cenário 13.1: DELETE em cascata
```sql
DELETE FROM tenants WHERE id = 'tenant-uuid';
```
**Resultado:** Tenant excluído, mas logs preservados (FK nullable)

#### Cenário 13.2: TRUNCATE TABLE
```sql
TRUNCATE audit_logs;
```
**Resultado:** Operação bloqueada

### Critérios de Aceite
- [ ] DELETE bloqueado completamente
- [ ] TRUNCATE também bloqueado
- [ ] Cascata não afeta logs
- [ ] Tentativa registrada em log de segurança

---

## CN-BE-014: Registrar Evento Assíncrono

### Descrição
Verificar que o sistema pode registrar logs de forma assíncrona sem bloquear operação principal.

### Pré-condições
- Fila de eventos configurada (RabbitMQ/Redis)

### Fluxo

1. **Operação Síncrona:**
```typescript
POST /api/livros
{
  "nome": "Novo Livro",
  "numero": 1
}
```

2. **Sistema enfileira log:**
```json
{
  "event": "audit.log.create",
  "payload": {
    "action": "CREATE",
    "resource_type": "livro",
    "...": "..."
  }
}
```

3. **Worker processa fila:**
```typescript
auditWorker.on('audit.log.create', async (payload) => {
  await auditService.createLog(payload);
});
```

### Medições
- Tempo de resposta da API (sem log): ~50ms
- Tempo de resposta da API (com log assíncrono): ~52ms
- Tempo de persistência do log: ~100ms (em background)

### Critérios de Aceite
- [ ] Resposta da API não aguarda persistência do log
- [ ] Overhead < 5% no tempo de resposta
- [ ] Log persiste em até 1 segundo
- [ ] Falha no log não afeta operação principal

---

## CN-BE-015: Registrar Evento em Lote

### Descrição
Verificar que o sistema registra operações em lote com log individual por item.

### Pré-condições
- Múltiplos registros a serem atualizados

### Operação em Lote
```typescript
PATCH /api/livros/bulk
{
  "ids": [
    "550e8400-e29b-41d4-a716-446655440001",
    "550e8400-e29b-41d4-a716-446655440002",
    "550e8400-e29b-41d4-a716-446655440003"
  ],
  "updates": {
    "status": "ARQUIVADO"
  }
}
```

### Resultado Esperado

#### Log Pai (Operação em Lote)
```json
{
  "id": "batch-log-001",
  "action": "BULK_UPDATE",
  "resource_type": "livro",
  "new_values": {
    "batch_size": 3,
    "field_updated": "status",
    "child_logs": ["log-001", "log-002", "log-003"]
  }
}
```

#### Logs Filhos (Um por item)
```json
[
  {
    "id": "log-001",
    "parent_log_id": "batch-log-001",
    "action": "UPDATE",
    "resource_type": "livro",
    "resource_id": "550e8400-e29b-41d4-a716-446655440001",
    "old_values": {"status": "ABERTO"},
    "new_values": {"status": "ARQUIVADO"}
  },
  {
    "id": "log-002",
    "parent_log_id": "batch-log-001",
    "action": "UPDATE",
    "resource_type": "livro",
    "resource_id": "550e8400-e29b-41d4-a716-446655440002",
    "old_values": {"status": "ABERTO"},
    "new_values": {"status": "ARQUIVADO"}
  },
  {
    "id": "log-003",
    "parent_log_id": "batch-log-001",
    "action": "UPDATE",
    "resource_type": "livro",
    "resource_id": "550e8400-e29b-41d4-a716-446655440003",
    "old_values": {"status": "ABERTO"},
    "new_values": {"status": "ARQUIVADO"}
  }
]
```

### Critérios de Aceite
- [ ] Log pai criado para operação em lote
- [ ] Log filho individual para cada item
- [ ] Relação pai-filho preservada (parent_log_id)
- [ ] Todos os logs em mesma transação

---

## CN-BE-016: Capturar Contexto Completo

### Descrição
Verificar que o sistema captura todo o contexto da requisição (IP, user-agent, headers relevantes).

### Pré-condições
- Requisição HTTP com headers completos

### Headers da Requisição
```http
POST /api/livros HTTP/1.1
Host: api.ged.com
Authorization: Bearer eyJhbGc...
X-Tenant-ID: 123e4567-e89b-12d3-a456-426614174000
X-Request-ID: req-abc-123
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64)
X-Forwarded-For: 203.0.113.42, 198.51.100.15
Accept-Language: pt-BR
```

### Resultado Esperado
```json
{
  "ip_address": "203.0.113.42",
  "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
  "request_id": "req-abc-123",
  "new_values": {
    "client_info": {
      "browser": "Chrome",
      "browser_version": "120.0",
      "os": "Windows",
      "os_version": "10",
      "device": "Desktop"
    },
    "location": {
      "ip": "203.0.113.42",
      "country": "BR",
      "region": "SP"
    },
    "language": "pt-BR"
  }
}
```

### Critérios de Aceite
- [ ] IP real capturado (não proxy)
- [ ] User-agent parseado corretamente
- [ ] Request-ID propagado
- [ ] Informações de geolocalização (opcional)
- [ ] Dados de dispositivo extraídos

---

## CN-BE-017: Registrar Evento de Sistema

### Descrição
Verificar que eventos automáticos (jobs, triggers) são registrados com user_id = SYSTEM.

### Pré-condições
- Job agendado configurado

### Evento de Sistema
```typescript
// Job de backup automático
async function dailyBackupJob() {
  const result = await backupService.execute();

  await auditService.log({
    user_id: 'SYSTEM',
    session_id: null,
    action: 'BACKUP',
    resource_type: 'system',
    status: result.success ? 'SUCCESS' : 'ERROR'
  });
}
```

### Resultado Esperado
```json
{
  "tenant_id": null,
  "user_id": "00000000-0000-0000-0000-000000000000",
  "session_id": null,
  "action": "BACKUP",
  "resource_type": "system",
  "status": "SUCCESS",
  "ip_address": "127.0.0.1",
  "user_agent": "Node.js/20.0.0",
  "new_values": {
    "job_name": "daily_backup",
    "triggered_at": "2025-12-01T03:00:00Z",
    "backup_size_mb": 1024,
    "duration_ms": 45000
  }
}
```

### Critérios de Aceite
- [ ] user_id = UUID especial para SYSTEM
- [ ] session_id = null
- [ ] tenant_id = null (ação global)
- [ ] Tipo de job identificado
- [ ] Resultado da operação registrado

---

## CN-BE-018: Registrar Tentativa de Acesso Negado

### Descrição
Verificar que tentativas de acesso não autorizado são registradas para auditoria de segurança.

### Pré-condições
- Usuário sem permissão adequada

### Tentativa de Acesso
```typescript
GET /api/tenants/{other-tenant-id}/livros
Authorization: Bearer <token-tenant-A>
```

### Resultado Esperado
```json
{
  "action": "READ",
  "resource_type": "livro",
  "status": "DENIED",
  "error_message": "Acesso negado: usuário não pertence ao tenant",
  "new_values": {
    "denial_reason": "cross_tenant_access",
    "user_tenant": "tenant-A",
    "attempted_tenant": "tenant-B",
    "permission_required": "livro:read",
    "user_permissions": ["livro:read@tenant-A"]
  }
}
```

**Resposta HTTP:**
```
HTTP 403 Forbidden
{
  "error": "Acesso negado",
  "message": "Você não tem permissão para acessar este recurso"
}
```

### Critérios de Aceite
- [ ] Tentativa negada registrada
- [ ] Status = DENIED
- [ ] Motivo da negação detalhado
- [ ] Tentativas repetidas geram alerta
- [ ] IP do atacante registrado

---

## CN-BE-019: Registrar Operação Cross-Tenant Bloqueada

### Descrição
Verificar que tentativas de acessar dados de outro tenant são bloqueadas e registradas.

### Pré-condições
- Sistema multi-tenant ativo
- Usuário autenticado no tenant A

### Tentativa Cross-Tenant
```typescript
DELETE /api/livros/550e8400-e29b-41d4-a716-446655440000
X-Tenant-ID: tenant-A
// Mas o livro pertence ao tenant-B
```

### Verificação
```sql
SELECT tenant_id FROM livros
WHERE id = '550e8400-e29b-41d4-a716-446655440000';
-- Retorna: tenant-B
```

### Resultado Esperado
```json
{
  "action": "DELETE",
  "resource_type": "livro",
  "resource_id": "550e8400-e29b-41d4-a716-446655440000",
  "status": "DENIED",
  "error_message": "Violação de isolamento de tenant",
  "new_values": {
    "violation_type": "cross_tenant_access",
    "user_tenant": "tenant-A",
    "resource_tenant": "tenant-B",
    "security_level": "CRITICAL"
  }
}
```

**Alerta Gerado:**
```json
{
  "type": "SECURITY_ALERT",
  "severity": "CRITICAL",
  "message": "Tentativa de acesso cross-tenant detectada",
  "user_id": "user-uuid",
  "timestamp": "2025-12-01T10:00:00Z"
}
```

### Critérios de Aceite
- [ ] Operação bloqueada
- [ ] Log de segurança criado
- [ ] Alerta gerado para admin
- [ ] Após 3 tentativas, usuário bloqueado temporariamente

---

## CN-BE-020: Consultar Logs por Tenant

### Descrição
Verificar que é possível consultar logs filtrados por tenant.

### Pré-condições
- Múltiplos logs de diferentes tenants

### Requisição
```http
GET /api/audit-logs?tenant_id=123e4567-e89b-12d3-a456-426614174000&limit=20&offset=0
Authorization: Bearer <admin-token>
```

### Resultado Esperado
```json
{
  "data": [
    {
      "id": "log-001",
      "tenant_id": "123e4567-e89b-12d3-a456-426614174000",
      "action": "CREATE",
      "...": "..."
    }
  ],
  "pagination": {
    "total": 150,
    "limit": 20,
    "offset": 0,
    "pages": 8
  }
}
```

### Validação
- Todos os logs retornados pertencem ao tenant solicitado
- Logs de outros tenants não aparecem
- Paginação funciona corretamente

### Critérios de Aceite
- [ ] Filtro por tenant funciona
- [ ] Isolamento de dados garantido
- [ ] Paginação correta
- [ ] Performance adequada (índice em tenant_id)

---

## CN-BE-021: Consultar Logs por Usuário

### Descrição
Verificar que é possível consultar histórico completo de ações de um usuário.

### Requisição
```http
GET /api/audit-logs?user_id=789e4567-e89b-12d3-a456-426614174111&order_by=timestamp&order=desc
```

### Resultado Esperado
```json
{
  "user": {
    "id": "789e4567-e89b-12d3-a456-426614174111",
    "name": "João Silva",
    "email": "joao@example.com"
  },
  "summary": {
    "total_actions": 45,
    "period": {
      "first_action": "2025-01-01T10:00:00Z",
      "last_action": "2025-12-01T10:00:00Z"
    },
    "actions_by_type": {
      "CREATE": 10,
      "READ": 20,
      "UPDATE": 12,
      "DELETE": 3
    }
  },
  "logs": [
    {
      "id": "log-045",
      "timestamp": "2025-12-01T10:00:00Z",
      "action": "UPDATE",
      "resource_type": "livro",
      "...": "..."
    }
  ]
}
```

### Critérios de Aceite
- [ ] Todas as ações do usuário retornadas
- [ ] Ordenação cronológica
- [ ] Resumo estatístico incluído
- [ ] Filtros adicionais funcionam (data, ação, recurso)

---

## CN-BE-022: Consultar Logs por Recurso

### Descrição
Verificar que é possível consultar histórico completo de um recurso específico.

### Requisição
```http
GET /api/audit-logs?resource_type=livro&resource_id=550e8400-e29b-41d4-a716-446655440000
```

### Resultado Esperado
```json
{
  "resource": {
    "type": "livro",
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "current_state": {
      "nome": "Livro de Notas 001",
      "status": "ENCERRADO"
    }
  },
  "timeline": [
    {
      "timestamp": "2025-01-01T10:00:00Z",
      "action": "CREATE",
      "user": "João Silva",
      "changes": {
        "nome": "Livro de Notas 1",
        "status": "ABERTO"
      }
    },
    {
      "timestamp": "2025-06-15T14:30:00Z",
      "action": "UPDATE",
      "user": "Maria Santos",
      "changes": {
        "nome": {
          "from": "Livro de Notas 1",
          "to": "Livro de Notas 001"
        }
      }
    },
    {
      "timestamp": "2025-12-01T09:00:00Z",
      "action": "UPDATE",
      "user": "João Silva",
      "changes": {
        "status": {
          "from": "ABERTO",
          "to": "ENCERRADO"
        }
      }
    }
  ]
}
```

### Critérios de Aceite
- [ ] Timeline completa do recurso
- [ ] Estado atual vs histórico
- [ ] Todas as alterações listadas cronologicamente
- [ ] Informações do usuário incluídas

---

## CN-BE-023: Consultar Logs por Período

### Descrição
Verificar consultas com filtros de data e hora.

### Cenários

#### Cenário 23.1: Período Específico
```http
GET /api/audit-logs?start_date=2025-11-01&end_date=2025-11-30
```

#### Cenário 23.2: Últimas 24 horas
```http
GET /api/audit-logs?period=24h
```

#### Cenário 23.3: Horário de Pico
```http
GET /api/audit-logs?start_time=09:00&end_time=18:00&timezone=America/Sao_Paulo
```

### Resultado Esperado
- Logs dentro do período solicitado
- Timezone considerado corretamente
- Performance otimizada (índice em timestamp)

### Critérios de Aceite
- [ ] Filtro de data funciona corretamente
- [ ] Timezone UTC no banco, convertido na resposta
- [ ] Suporte a períodos relativos (24h, 7d, 30d)
- [ ] Query otimizada com índices

---

## CN-BE-024: Filtrar Logs por Tipo de Ação

### Descrição
Verificar filtros por tipo de ação (CREATE, UPDATE, DELETE, etc).

### Requisição
```http
GET /api/audit-logs?actions=CREATE,DELETE&tenant_id=123e4567-e89b-12d3-a456-426614174000
```

### Resultado Esperado
```json
{
  "filters": {
    "actions": ["CREATE", "DELETE"],
    "tenant_id": "123e4567-e89b-12d3-a456-426614174000"
  },
  "data": [
    {
      "action": "CREATE",
      "...": "..."
    },
    {
      "action": "DELETE",
      "...": "..."
    }
  ]
}
```

### Critérios de Aceite
- [ ] Múltiplas ações em filtro (OR)
- [ ] Apenas ações solicitadas retornadas
- [ ] Combinação com outros filtros

---

## CN-BE-025: Filtrar Logs por Status

### Descrição
Verificar filtros por status da operação (SUCCESS, ERROR, DENIED).

### Requisição
```http
GET /api/audit-logs?status=ERROR,DENIED&start_date=2025-11-01
```

### Resultado Esperado
```json
{
  "data": [
    {
      "status": "ERROR",
      "error_message": "Falha ao criar livro",
      "...": "..."
    },
    {
      "status": "DENIED",
      "error_message": "Acesso negado",
      "...": "..."
    }
  ],
  "summary": {
    "total_errors": 15,
    "total_denied": 8
  }
}
```

### Critérios de Aceite
- [ ] Filtro por status funciona
- [ ] Útil para análise de erros
- [ ] Combinável com outros filtros

---

## CN-BE-026: Verificar Integridade de Log Individual

### Descrição
Verificar que é possível validar a integridade de um log específico recalculando seu hash.

### Pré-condições
- Log existente no banco

### Requisição
```http
POST /api/audit-logs/{id}/verify-integrity
```

### Processo de Verificação
```typescript
async function verifyLogIntegrity(logId: string): Promise<boolean> {
  const log = await db.auditLogs.findById(logId);
  const storedHash = log.hash;

  // Recalcular hash
  const calculatedHash = calculateHash(log);

  return storedHash === calculatedHash;
}
```

### Resultado Esperado - Integridade OK
```json
{
  "log_id": "550e8400-e29b-41d4-a716-446655440000",
  "integrity": "VALID",
  "stored_hash": "abc123...",
  "calculated_hash": "abc123...",
  "match": true,
  "verified_at": "2025-12-01T10:00:00Z"
}
```

### Resultado Esperado - Integridade Comprometida
```json
{
  "log_id": "550e8400-e29b-41d4-a716-446655440000",
  "integrity": "INVALID",
  "stored_hash": "abc123...",
  "calculated_hash": "xyz789...",
  "match": false,
  "alert": "CRITICAL - Log may have been tampered",
  "verified_at": "2025-12-01T10:00:00Z"
}
```

### Critérios de Aceite
- [ ] Hash recalculado corretamente
- [ ] Comparação exata
- [ ] Alerta gerado se comprometido
- [ ] Tentativa de adulteração registrada

---

## CN-BE-027: Verificar Integridade de Hash Chain Completo

### Descrição
Verificar a integridade de toda a cadeia de hash (blockchain-style).

### Requisição
```http
POST /api/audit-logs/verify-chain
{
  "tenant_id": "123e4567-e89b-12d3-a456-426614174000",
  "start_date": "2025-11-01",
  "end_date": "2025-11-30"
}
```

### Processo de Verificação
```typescript
async function verifyHashChain(
  tenantId: string,
  startDate: Date,
  endDate: Date
): Promise<ChainVerificationResult> {
  const logs = await db.auditLogs.find({
    tenant_id: tenantId,
    timestamp: { $gte: startDate, $lte: endDate }
  }).sort({ timestamp: 'asc' });

  const results = [];

  for (let i = 0; i < logs.length; i++) {
    const log = logs[i];
    const prevLog = i > 0 ? logs[i-1] : null;

    // Verificar hash individual
    const hashValid = verifyHash(log);

    // Verificar link com anterior
    const chainValid = !prevLog || (log.previous_hash === prevLog.hash);

    results.push({
      log_id: log.id,
      hash_valid: hashValid,
      chain_valid: chainValid
    });

    if (!hashValid || !chainValid) {
      break; // Para na primeira falha
    }
  }

  return {
    logs_verified: results.length,
    all_valid: results.every(r => r.hash_valid && r.chain_valid),
    details: results
  };
}
```

### Resultado Esperado - Chain Válida
```json
{
  "status": "VALID",
  "period": {
    "start": "2025-11-01T00:00:00Z",
    "end": "2025-11-30T23:59:59Z"
  },
  "logs_verified": 1523,
  "all_valid": true,
  "broken_links": [],
  "verified_at": "2025-12-01T10:00:00Z",
  "verification_duration_ms": 2345
}
```

### Resultado Esperado - Chain Quebrada
```json
{
  "status": "INVALID",
  "period": {
    "start": "2025-11-01T00:00:00Z",
    "end": "2025-11-30T23:59:59Z"
  },
  "logs_verified": 1523,
  "all_valid": false,
  "broken_links": [
    {
      "log_id": "log-789",
      "position": 456,
      "issue": "hash_mismatch",
      "stored_hash": "abc123...",
      "calculated_hash": "xyz789..."
    },
    {
      "log_id": "log-790",
      "position": 457,
      "issue": "chain_broken",
      "previous_hash": "old456...",
      "expected_previous_hash": "xyz789..."
    }
  ],
  "verified_at": "2025-12-01T10:00:00Z"
}
```

### Critérios de Aceite
- [ ] Todos os logs verificados sequencialmente
- [ ] Hash individual validado
- [ ] Link com log anterior validado
- [ ] Primeira quebra identificada com precisão
- [ ] Alerta crítico se chain comprometida
- [ ] Performance adequada (< 5s para 10k logs)

---

## CN-BE-028: Detectar Tentativa de Adulteração

### Descrição
Verificar que o sistema detecta e alerta sobre tentativas de adulteração de logs.

### Cenários de Adulteração

#### Cenário 28.1: Alteração de Conteúdo
```sql
-- Tentativa de alterar log diretamente no banco
UPDATE audit_logs
SET new_values = '{"status": "MODIFIED"}'::jsonb
WHERE id = 'log-uuid';
```

**Resultado Esperado:**
- Operação bloqueada por trigger
- Evento registrado em log de segurança

#### Cenário 28.2: Exclusão de Log
```sql
DELETE FROM audit_logs WHERE id = 'log-uuid';
```

**Resultado Esperado:**
- Operação bloqueada por trigger
- Alerta de segurança gerado

#### Cenário 28.3: Inserção com Hash Falso
```typescript
// Tentativa de inserir log com hash inválido
await db.auditLogs.insert({
  action: "CREATE",
  hash: "fake-hash-123",
  previous_hash: "also-fake"
});
```

**Resultado Esperado:**
```json
{
  "error": "Hash verification failed",
  "message": "Tentativa de inserir log com hash inválido",
  "security_event": {
    "type": "TAMPERING_ATTEMPT",
    "severity": "CRITICAL",
    "user": "admin-user-id",
    "ip": "192.168.1.100"
  }
}
```

### Sistema de Detecção

```typescript
// Job de verificação contínua
async function continuousIntegrityCheck() {
  setInterval(async () => {
    const recentLogs = await getLastNLogs(100);
    const chainValid = verifyHashChain(recentLogs);

    if (!chainValid) {
      await generateSecurityAlert({
        type: 'TAMPERING_DETECTED',
        severity: 'CRITICAL',
        logs_affected: recentLogs.filter(l => !l.valid)
      });

      await notifySecurityTeam();
      await lockAuditSystem();
    }
  }, 60000); // Verificar a cada minuto
}
```

### Critérios de Aceite
- [ ] Triggers bloqueiam UPDATE/DELETE
- [ ] Hash inválido rejeitado na inserção
- [ ] Verificação contínua em background
- [ ] Alertas em tempo real
- [ ] Sistema bloqueado em caso de adulteração
- [ ] Notificações enviadas para equipe de segurança

---

## CN-BE-029: Aplicar Política de Retenção

### Descrição
Verificar que o job de retenção move logs antigos para cold storage conforme política configurada.

### Pré-condições
- Política de retenção configurada
- Logs com mais de 1 ano (hot storage limit)

### Configuração de Retenção
```json
{
  "log_type": "CRUD",
  "hot_storage_days": 365,
  "warm_storage_days": 730,
  "cold_storage_days": 1825,
  "compress": true,
  "encrypt": true
}
```

### Execução do Job
```typescript
POST /api/admin/audit-logs/apply-retention
{
  "dry_run": false,
  "log_types": ["CRUD", "ACCESS"]
}
```

### Resultado Esperado
```json
{
  "status": "COMPLETED",
  "execution_time": "2025-12-01T03:00:00Z",
  "duration_ms": 45000,
  "logs_processed": 150000,
  "actions_taken": {
    "moved_to_warm": 50000,
    "moved_to_cold": 75000,
    "archived": 25000
  },
  "storage_freed_mb": 2048,
  "errors": []
}
```

### Verificações
1. Logs movidos para warm storage (1-2 anos)
2. Logs movidos para cold storage (2-5 anos)
3. Logs antigos arquivados em Glacier
4. Referências mantidas no índice
5. Compressão aplicada
6. Criptografia em repouso

### Critérios de Aceite
- [ ] Política aplicada corretamente
- [ ] Logs preservados (não excluídos)
- [ ] Storage liberado no hot storage
- [ ] Índice atualizado
- [ ] Logs ainda consultáveis (com latência maior)
- [ ] Job executável em dry-run

---

## CN-BE-030: Mover Logs para Cold Storage

### Descrição
Verificar que logs são corretamente movidos para cold storage e podem ser restaurados.

### Pré-condições
- Logs elegíveis para cold storage
- S3/Glacier configurado

### Processo de Arquivamento

#### 1. Identificar Logs Elegíveis
```sql
SELECT id, tenant_id, timestamp,
       pg_column_size(old_values) + pg_column_size(new_values) as size_bytes
FROM audit_logs
WHERE timestamp < NOW() - INTERVAL '2 years'
  AND storage_tier = 'HOT'
ORDER BY timestamp ASC;
```

#### 2. Compactar e Mover
```typescript
async function archiveLogs(logs: AuditLog[]) {
  // Agrupar por tenant e mês
  const groups = groupBy(logs, l => `${l.tenant_id}-${l.timestamp.month}`);

  for (const [key, groupLogs] of groups) {
    // Compactar
    const compressed = gzip(JSON.stringify(groupLogs));

    // Upload para S3 Glacier
    await s3.putObject({
      Bucket: 'audit-logs-cold',
      Key: `${key}.json.gz`,
      Body: compressed,
      StorageClass: 'GLACIER'
    });

    // Atualizar referência no banco
    await db.auditLogs.updateMany(
      { id: { $in: groupLogs.map(l => l.id) } },
      {
        storage_tier: 'COLD',
        storage_location: `s3://audit-logs-cold/${key}.json.gz`
      }
    );
  }
}
```

#### 3. Restaurar de Cold Storage
```http
POST /api/audit-logs/restore
{
  "log_ids": ["log-001", "log-002"],
  "priority": "standard"
}
```

**Resposta:**
```json
{
  "status": "RESTORING",
  "estimated_time_hours": 12,
  "restore_request_id": "restore-req-123",
  "logs_count": 2,
  "message": "Logs serão restaurados em até 12 horas"
}
```

### Critérios de Aceite
- [ ] Logs compactados antes de arquivar
- [ ] Upload para Glacier bem-sucedido
- [ ] Referência mantida no banco
- [ ] Restauração funciona (pode levar horas)
- [ ] Compressão >= 70% de redução
- [ ] Integridade verificada após restauração

---

## Resumo de Prioridades

| Prioridade | Cenários | Ordem de Implementação |
|------------|----------|------------------------|
| Crítica | CN-BE-012, CN-BE-013, CN-BE-028 | Sprint 1 |
| Alta | CN-BE-001 a CN-BE-011, CN-BE-016 a CN-BE-027 | Sprint 1-2 |
| Média | CN-BE-014, CN-BE-015, CN-BE-024, CN-BE-025, CN-BE-029 | Sprint 2-3 |
| Baixa | CN-BE-030 | Sprint 3 |

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Sistema | Criação inicial |
