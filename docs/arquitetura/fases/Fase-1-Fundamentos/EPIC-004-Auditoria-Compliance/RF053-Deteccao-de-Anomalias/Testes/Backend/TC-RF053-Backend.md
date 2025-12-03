# Casos de Teste Backend - RF053

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF053 - Deteccao de Anomalias
**CN Relacionado:** CN-RF053-Backend
**MT Relacionado:** MT-RF053-Backend
**Tipo:** Backend (API/Engine)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Configuracao de Regras | 6 | TC-BE-01 a TC-BE-06 |
| Deteccao de Anomalias | 12 | TC-BE-07 a TC-BE-18 |
| Alertas e Notificacoes | 5 | TC-BE-19 a TC-BE-23 |
| Investigacao | 4 | TC-BE-24 a TC-BE-27 |
| Bloqueios Automaticos | 5 | TC-BE-28 a TC-BE-32 |
| Seguranca | 6 | TC-BE-33 a TC-BE-38 |
| **TOTAL** | **38** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 38 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de Configuracao de Regras (UC01)

### TC-BE-01 - Criar regra BRUTE_FORCE customizada

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-01 |
| **Cenario** | CN-BE-01 |
| **Massa** | MT-USER-ADMIN, MT-TENANT-A |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- API rodando
- Usuario admin autenticado
- Tenant ativo

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Obter token | MT-USER-ADMIN | Token valido |
| 2 | POST /api/anomalias/regras | MT-REGRA-BRUTE-FORCE | HTTP 201 Created |
| 3 | Verificar response | - | Regra criada com ID |
| 4 | Verificar banco | - | Regra persistida corretamente |
| 5 | Verificar tenant_id | - | tenant_id injetado automaticamente |

#### Request

```http
POST /api/anomalias/regras
Authorization: Bearer {token-admin}
Content-Type: application/json

{
  "nome": "BRUTE_FORCE_CUSTOM",
  "descricao": "Detectar multiplas falhas de login",
  "tipo": "BRUTE_FORCE",
  "threshold": {
    "tentativas": 7,
    "janela_minutos": 5
  },
  "acao_automatica": "BLOQUEAR_USUARIO",
  "parametros_acao": {
    "duracao_minutos": 15
  },
  "notificar": ["ADMIN", "USUARIO"],
  "ativo": true
}
```

#### Response Esperado

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "id": "uuid-regra",
  "tenant_id": "uuid-tenant-a",
  "nome": "BRUTE_FORCE_CUSTOM",
  "tipo": "BRUTE_FORCE",
  "threshold": {
    "tentativas": 7,
    "janela_minutos": 5
  },
  "acao_automatica": "BLOQUEAR_USUARIO",
  "ativo": true,
  "created_at": "2025-12-01T10:00:00Z"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 retornado
- [ ] Regra criada com ID unico
- [ ] tenant_id injetado automaticamente
- [ ] Regra ativa por padrao
- [ ] Todos os campos salvos corretamente

---

### TC-BE-02 - Atualizar threshold de regra existente

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-02 |
| **Cenario** | CN-BE-02 |
| **Massa** | MT-USER-ADMIN, MT-REGRA-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PUT /api/anomalias/regras/{uuid-regra}
Authorization: Bearer {token-admin}
Content-Type: application/json

{
  "threshold": {
    "tentativas": 10,
    "janela_minutos": 5
  }
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": "uuid-regra",
  "threshold": {
    "tentativas": 10,
    "janela_minutos": 5
  },
  "updated_at": "2025-12-01T11:00:00Z"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Threshold atualizado
- [ ] Log de auditoria registrado
- [ ] Sistema passa a usar novo threshold

---

### TC-BE-03 - Testar regra com dados historicos

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-03 |
| **Cenario** | CN-BE-05 |
| **Massa** | MT-USER-ADMIN, MT-REGRA-01, MT-LOGS-HISTORICOS |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/anomalias/regras/{uuid-regra}/testar
Authorization: Bearer {token-admin}
Content-Type: application/json

{
  "periodo": {
    "inicio": "2025-11-24T00:00:00Z",
    "fim": "2025-12-01T00:00:00Z"
  },
  "dry_run": true
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "total_eventos_analisados": 15000,
  "anomalias_detectadas": 23,
  "detalhes": [
    {
      "usuario": "user@example.com",
      "timestamp": "2025-11-25T14:30:00Z",
      "threshold_excedido": "7 tentativas em 3 minutos"
    }
  ],
  "dry_run": true
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Simulacao executada sem acoes
- [ ] Quantidade de anomalias detectadas retornada
- [ ] Nenhuma acao automatica disparada

---

## Testes de Deteccao de Anomalias (UC02)

### TC-BE-07 - Detectar brute force attack

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-07 |
| **Cenario** | CN-BE-06 |
| **Massa** | MT-USER-01, MT-REGRA-BRUTE-FORCE |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Regra BRUTE_FORCE ativa (threshold: 5 tentativas em 5 min)
- Usuario existe no sistema

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | POST /auth/login (falha) | Senha errada 1x | HTTP 401 |
| 2 | POST /auth/login (falha) | Senha errada 2x | HTTP 401 |
| 3 | POST /auth/login (falha) | Senha errada 3x | HTTP 401 |
| 4 | POST /auth/login (falha) | Senha errada 4x | HTTP 401 |
| 5 | POST /auth/login (falha) | Senha errada 5x | HTTP 401 |
| 6 | Verificar anomalias | GET /api/anomalias | Anomalia criada |
| 7 | Verificar detalhes | - | Severidade CRITICA |
| 8 | Verificar acao | - | Usuario bloqueado |

#### Anomalia Esperada

```json
{
  "id": "uuid-anomalia",
  "tenant_id": "uuid-tenant-a",
  "regra": "BRUTE_FORCE",
  "severidade": "CRITICA",
  "usuario_id": "uuid-user-01",
  "detalhes": {
    "tentativas": 5,
    "janela_tempo": "5 minutos",
    "ip_origem": "192.168.1.100",
    "timestamps": [...]
  },
  "acao_tomada": "USUARIO_BLOQUEADO",
  "created_at": "2025-12-01T10:05:00Z"
}
```

#### Criterios de Aprovacao
- [ ] Anomalia detectada apos 5a tentativa
- [ ] Severidade classificada como CRITICA
- [ ] Usuario bloqueado automaticamente
- [ ] Notificacao enviada ao admin
- [ ] Log de seguranca registrado

---

### TC-BE-08 - Detectar mass download

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-08 |
| **Cenario** | CN-BE-07 |
| **Massa** | MT-USER-01, MT-REGRA-MASS-DOWNLOAD, MT-DOCUMENTOS-50 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Loop: Download de 65 docs | Em 8 minutos | HTTP 200 OK |
| 2 | Verificar contador | - | Contador incrementado |
| 3 | Apos 50o download | - | Anomalia criada |
| 4 | Verificar anomalia | GET /api/anomalias | Severidade ALTA |

#### Criterios de Aprovacao
- [ ] Anomalia detectada apos 50o download
- [ ] Severidade: ALTA
- [ ] Lista de documentos baixados registrada
- [ ] IP e sessao identificados

---

### TC-BE-09 - Detectar acesso fora do horario

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-09 |
| **Cenario** | CN-BE-08 |
| **Massa** | MT-USER-01, MT-REGRA-OFF-HOURS |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Regra OFF_HOURS_ACCESS ativa (horario permitido: 6h-22h)
- Sistema mockado para timestamp 23:30

#### Request

```http
POST /auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "SenhaCorreta@123"
}
```

#### Criterios de Aprovacao
- [ ] Login bem-sucedido (nao bloqueia)
- [ ] Anomalia criada com severidade MEDIA
- [ ] Horario do acesso registrado
- [ ] Alerta enviado ao admin

---

### TC-BE-10 - Detectar IP de localizacao incomum

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-10 |
| **Cenario** | CN-BE-09 |
| **Massa** | MT-USER-01, MT-REGRA-UNUSUAL-IP |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Usuario normalmente acessa do Brasil (IPs historicos)
- Regra UNUSUAL_IP ativa

#### Request com IP da Russia

```http
POST /auth/login
X-Forwarded-For: 185.220.101.1
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "SenhaCorreta@123"
}
```

#### Criterios de Aprovacao
- [ ] Anomalia detectada
- [ ] Severidade: ALTA
- [ ] Pais de origem identificado (Russia)
- [ ] Historico de IPs comparado
- [ ] MFA pode ser requerido

---

### TC-BE-11 - Detectar sessoes multiplas simultaneas

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-11 |
| **Cenario** | CN-BE-10 |
| **Massa** | MT-USER-01, MT-REGRA-MULTIPLE-SESSIONS |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Login dispositivo 1 | IP 192.168.1.1 | Sessao criada |
| 2 | Login dispositivo 2 | IP 192.168.1.2 | Sessao criada |
| 3 | Login dispositivo 3 | IP 192.168.1.3 | Sessao criada |
| 4 | Login dispositivo 4 | IP 192.168.1.4 | Anomalia detectada |

#### Criterios de Aprovacao
- [ ] Anomalia detectada na 4a sessao
- [ ] Severidade: MEDIA
- [ ] IPs de todas as sessoes registrados
- [ ] User-Agent identificado

---

### TC-BE-12 - Detectar tentativa de elevacao de privilegio

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-12 |
| **Cenario** | CN-BE-11 |
| **Massa** | MT-USER-OPERADOR, MT-REGRA-PRIVILEGE-ESCALATION |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/admin/usuarios
Authorization: Bearer {token-operador}
Content-Type: application/json

{
  "email": "novo@example.com",
  "role": "Admin"
}
```

#### Response Esperado

```http
HTTP/1.1 403 Forbidden

{
  "error": "forbidden",
  "message": "Permissao insuficiente"
}
```

#### Criterios de Aprovacao
- [ ] Acesso negado (403)
- [ ] Anomalia criada imediatamente
- [ ] Severidade: CRITICA
- [ ] Endpoint tentado documentado
- [ ] Perfil atual vs necessario comparado

---

### TC-BE-13 - Detectar exfiltracao de dados

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-13 |
| **Cenario** | CN-BE-12 |
| **Massa** | MT-USER-01, MT-REGRA-DATA-EXFILTRATION |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/relatorios/exportar
Authorization: Bearer {token}
Content-Type: application/json

{
  "tipo": "usuarios",
  "formato": "CSV",
  "filtro": "todos",
  "quantidade_estimada": 250
}
```

#### Criterios de Aprovacao
- [ ] Anomalia detectada
- [ ] Severidade: CRITICA
- [ ] Tipo de dados exportados registrado
- [ ] Volume documentado
- [ ] Possivel bloqueio da exportacao

---

### TC-BE-14 - Detectar tentativa cross-tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-14 |
| **Cenario** | CN-BE-13 |
| **Massa** | MT-USER-TENANT-A, MT-LIVRO-TENANT-B |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/livros/{uuid-livro-tenant-b}
Authorization: Bearer {token-tenant-a}
```

#### Response Esperado

```http
HTTP/1.1 404 Not Found
```

#### Criterios de Aprovacao
- [ ] HTTP 404 retornado
- [ ] Anomalia criada imediatamente
- [ ] Severidade: CRITICA
- [ ] tenant_id do token vs recurso documentados
- [ ] Log de seguranca CRITICO adicional

---

## Testes de Alertas e Notificacoes (UC03)

### TC-BE-19 - Enviar alerta por email (anomalia critica)

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-19 |
| **Cenario** | CN-BE-16 |
| **Massa** | MT-ANOMALIA-CRITICA, MT-ADMIN-EMAIL |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Criar anomalia critica | MT-ANOMALIA-CRITICA | Anomalia criada |
| 2 | Aguardar processamento | - | Fila de alertas processada |
| 3 | Verificar envio de email | Mock SMTP | Email enviado |
| 4 | Validar conteudo | - | Template correto |
| 5 | Verificar registro | - | Envio registrado |

#### Template de Email Esperado

```
Assunto: [ALERTA CRITICO] Anomalia Detectada - Brute Force

Severidade: CRITICA
Regra: Multiplas Falhas de Login (BRUTE_FORCE)
Data/Hora: 01/12/2025 10:05:00

Detalhes:
- Usuario: user@example.com
- Tentativas: 7 falhas em 5 minutos
- IP de Origem: 192.168.1.100
- Localizacao: Sao Paulo, BR

Acao Tomada: Usuario bloqueado temporariamente por 15 minutos

[Investigar] [Desbloquear] [Marcar Falso Positivo]
```

#### Criterios de Aprovacao
- [ ] Email enviado ao admin
- [ ] Template correto aplicado
- [ ] Detalhes completos no corpo
- [ ] Links de acao funcionais
- [ ] Envio registrado na tabela de logs

---

### TC-BE-20 - Enviar alerta por webhook

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-20 |
| **Cenario** | CN-BE-17 |
| **Massa** | MT-ANOMALIA-ALTA, MT-WEBHOOK-CONFIG |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request ao Webhook

```http
POST https://external-system.com/webhooks/anomalias
Content-Type: application/json
X-Signature: sha256-hash

{
  "event": "anomalia.detectada",
  "timestamp": "2025-12-01T10:00:00Z",
  "anomalia": {
    "id": "uuid-anomalia",
    "severidade": "ALTA",
    "regra": "MASS_DOWNLOAD",
    "detalhes": {...}
  }
}
```

#### Criterios de Aprovacao
- [ ] HTTP POST enviado ao webhook
- [ ] JSON com estrutura padrao
- [ ] Assinatura HMAC incluida
- [ ] Retry em caso de falha (3x)
- [ ] Envio registrado

---

### TC-BE-21 - Consolidar multiplos alertas similares

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-21 |
| **Cenario** | CN-BE-18 |
| **Massa** | MT-ANOMALIAS-SIMILARES |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Criar 5 anomalias similares | Mesmo IP, 10 min | 5 anomalias criadas |
| 2 | Sistema detecta padrão | - | Consolidacao ativada |
| 3 | Verificar alertas | - | Apenas 1 alerta enviado |
| 4 | Validar conteudo | - | Resumo de todas as ocorrencias |

#### Criterios de Aprovacao
- [ ] Unico alerta enviado
- [ ] Resumo de todas as tentativas incluido
- [ ] Contador de ocorrencias presente
- [ ] Spam de notificacoes evitado

---

## Testes de Investigacao (UC04)

### TC-BE-24 - Recuperar detalhes completos da anomalia

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-24 |
| **Cenario** | CN-BE-20 |
| **Massa** | MT-USER-ADMIN, MT-ANOMALIA-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/anomalias/{uuid-anomalia}
Authorization: Bearer {token-admin}
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": "uuid-anomalia",
  "tenant_id": "uuid-tenant-a",
  "regra": "BRUTE_FORCE",
  "severidade": "CRITICA",
  "status": "ABERTA",
  "usuario": {
    "id": "uuid-user",
    "nome": "Usuario Teste",
    "email": "user@example.com"
  },
  "detalhes": {
    "tentativas": 7,
    "ip_origem": "192.168.1.100",
    "geolocalizacao": "Sao Paulo, BR",
    "timestamps": [...]
  },
  "timeline": [
    {
      "timestamp": "2025-12-01T10:00:00Z",
      "evento": "Login falhou",
      "detalhes": "Senha incorreta"
    }
  ],
  "acao_tomada": "USUARIO_BLOQUEADO",
  "created_at": "2025-12-01T10:05:00Z"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Dados completos da anomalia
- [ ] Timeline de eventos incluida
- [ ] Contexto do usuario presente
- [ ] Isolamento de tenant aplicado

---

### TC-BE-25 - Marcar anomalia como falso positivo

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-25 |
| **Cenario** | CN-BE-21 |
| **Massa** | MT-USER-ADMIN, MT-ANOMALIA-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PATCH /api/anomalias/{uuid-anomalia}/resolucao
Authorization: Bearer {token-admin}
Content-Type: application/json

{
  "decisao": "FALSO_POSITIVO",
  "justificativa": "Usuario esqueceu a senha e tentou varias vezes. Comportamento legitimo confirmado por telefone."
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "id": "uuid-anomalia",
  "status": "RESOLVIDA",
  "resolucao": {
    "tipo": "FALSO_POSITIVO",
    "justificativa": "...",
    "resolvido_por": "uuid-admin",
    "resolvido_em": "2025-12-01T11:00:00Z"
  }
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Status alterado para RESOLVIDA
- [ ] Justificativa registrada
- [ ] Admin documentado
- [ ] Usuario desbloqueado (se aplicavel)

---

### TC-BE-26 - Confirmar incidente e bloquear usuario

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-26 |
| **Cenario** | CN-BE-22 |
| **Massa** | MT-USER-ADMIN, MT-ANOMALIA-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/anomalias/{uuid-anomalia}/acoes
Authorization: Bearer {token-admin}
Content-Type: application/json

{
  "decisao": "CONFIRMAR_INCIDENTE",
  "acao": "BLOQUEAR_USUARIO",
  "parametros": {
    "duracao": "permanente"
  },
  "justificativa": "Tentativa confirmada de invasao. IP rastreado como origem de ataques."
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Usuario bloqueado permanentemente
- [ ] Sessoes invalidadas
- [ ] Notificacao enviada
- [ ] Resolucao registrada

---

## Testes de Bloqueios Automaticos (UC06)

### TC-BE-28 - Bloquear usuario automaticamente

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-28 |
| **Cenario** | CN-BE-26 |
| **Massa** | MT-USER-01, MT-REGRA-BRUTE-FORCE |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Detectar anomalia critica | 7 logins falhados | Anomalia criada |
| 2 | Acao automatica disparada | - | Usuario bloqueado |
| 3 | Verificar bloqueio | GET /api/usuarios/{id} | status=BLOQUEADO |
| 4 | Tentar login | - | HTTP 403 Forbidden |
| 5 | Verificar sessoes | - | Todas invalidadas |

#### Criterios de Aprovacao
- [ ] Usuario bloqueado automaticamente
- [ ] Duracao: 15 minutos
- [ ] Sessoes ativas invalidadas
- [ ] Notificacao ao usuario e admin
- [ ] Registro de bloqueio criado

---

### TC-BE-29 - Bloquear IP automaticamente

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-29 |
| **Cenario** | CN-BE-27 |
| **Massa** | MT-ANOMALIA-IP-SUSPEITO |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request de Login Bloqueado

```http
POST /auth/login
X-Forwarded-For: 192.168.1.100
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "SenhaQualquer"
}
```

#### Response Esperado

```http
HTTP/1.1 403 Forbidden

{
  "error": "forbidden",
  "message": "IP bloqueado por motivo de seguranca"
}
```

#### Criterios de Aprovacao
- [ ] IP adicionado a blocklist
- [ ] Proximas tentativas rejeitadas
- [ ] Duracao do bloqueio definida
- [ ] Log de bloqueio registrado

---

### TC-BE-30 - Requerer MFA em comportamento suspeito

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-30 |
| **Cenario** | CN-BE-28 |
| **Massa** | MT-USER-01, MT-ANOMALIA-UNUSUAL-IP |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Login de IP incomum | Russia | Anomalia detectada |
| 2 | Acao automatica | REQUERER_MFA | Flag MFA ativada |
| 3 | Proximo login | - | MFA solicitado |
| 4 | Verificar usuario | GET /api/usuarios/{id} | mfa_required=true |

#### Criterios de Aprovacao
- [ ] Flag MFA_REQUIRED ativada
- [ ] Proximo login exige verificacao
- [ ] Notificacao enviada ao usuario
- [ ] Validade: 24 horas

---

## Testes de Seguranca

### TC-BE-33 - Isolamento multi-tenant em deteccoes

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-33 |
| **Cenario** | CN-BE-38 |
| **Massa** | MT-USER-TENANT-A, MT-ANOMALIAS-AMBOS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/anomalias
Authorization: Bearer {token-tenant-a}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "items": [
    {"id": "uuid-1", "tenant_id": "uuid-tenant-a"},
    {"id": "uuid-2", "tenant_id": "uuid-tenant-a"}
  ],
  "totalCount": 2
}
```

#### Criterios de Aprovacao
- [ ] Apenas anomalias do Tenant A retornadas
- [ ] Nenhuma anomalia do Tenant B visivel
- [ ] Filtro WHERE tenant_id aplicado
- [ ] Isolamento garantido

---

### TC-BE-34 - Acessar anomalia de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-34 |
| **Cenario** | CN-BE-33 |
| **Massa** | MT-USER-TENANT-A, MT-ANOMALIA-TENANT-B |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/anomalias/{uuid-anomalia-tenant-b}
Authorization: Bearer {token-tenant-a}
```

#### Response Esperado

```http
HTTP/1.1 404 Not Found
```

#### Criterios de Aprovacao
- [ ] HTTP 404 retornado
- [ ] Nenhum dado exposto
- [ ] Log de seguranca CRITICO registrado

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC | Prioridade |
|---------------|---------|-------|----|------------|
| TC-BE-01 | CN-BE-01 | MT-USER-ADMIN, MT-REGRA-01 | UC01 | Alta |
| TC-BE-07 | CN-BE-06 | MT-USER-01, MT-REGRA-BRUTE-FORCE | UC02 | Critica |
| TC-BE-14 | CN-BE-13 | MT-USER-TENANT-A, MT-LIVRO-TENANT-B | UC02 | Critica |
| TC-BE-19 | CN-BE-16 | MT-ANOMALIA-CRITICA, MT-ADMIN-EMAIL | UC03 | Critica |
| TC-BE-24 | CN-BE-20 | MT-USER-ADMIN, MT-ANOMALIA-01 | UC04 | Alta |
| TC-BE-28 | CN-BE-26 | MT-USER-01, MT-REGRA-BRUTE-FORCE | UC06 | Critica |
| TC-BE-33 | CN-BE-38 | MT-USER-TENANT-A, MT-ANOMALIAS-AMBOS | UC02 | Critica |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
