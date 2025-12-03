# Casos de Teste Backend - RF063

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF063 - Fechamento de Livro
**CN Relacionado:** CN-RF063-Backend
**MT Relacionado:** MT-RF063-Backend
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Fechamento de Livro | 8 | TC-BE-01 a TC-BE-08 |
| Termo de Encerramento | 4 | TC-BE-09 a TC-BE-12 |
| Reabertura | 4 | TC-BE-13 a TC-BE-16 |
| Retificacao | 3 | TC-BE-17 a TC-BE-19 |
| Arquivamento | 3 | TC-BE-20 a TC-BE-22 |
| Seguranca Cross-Tenant | 5 | TC-BE-23 a TC-BE-27 |
| **TOTAL** | **27** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 27 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de Fechamento de Livro (UC01)

### TC-BE-01 - Fechar livro com sucesso

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-01 |
| **Cenario** | CN-BE-01 |
| **Massa** | MT-LIVRO-01, MT-USER-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- API rodando
- Livro MT-LIVRO-01 com status ABERTO
- Usuario MT-USER-01 com role Admin
- Livro sem atos pendentes

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Obter token | MT-USER-01 | Token valido |
| 2 | POST /api/livros/{id}/fechar | motivo, observacao | HTTP 200 OK |
| 3 | Verificar status | - | status = FECHADO |
| 4 | Verificar data_encerramento | - | Data preenchida |
| 5 | Verificar auditoria | - | Evento registrado |

#### Request

```http
POST /api/livros/550e8400-e29b-41d4-a716-446655440100/fechar
Authorization: Bearer {token}
Content-Type: application/json

{
  "motivo": "ENCERRAMENTO_ANUAL",
  "observacao": "Fechamento do livro de 2024"
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": "550e8400-e29b-41d4-a716-446655440100",
  "numero": 1,
  "status": "FECHADO",
  "data_encerramento": "2025-12-01T10:00:00Z",
  "motivo_fechamento": "ENCERRAMENTO_ANUAL",
  "observacao_fechamento": "Fechamento do livro de 2024",
  "usuario_fechamento": "550e8400-e29b-41d4-a716-446655440010",
  "termo_encerramento_id": "550e8400-e29b-41d4-a716-446655440200"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Status alterado para FECHADO
- [ ] Data de encerramento registrada
- [ ] Motivo armazenado
- [ ] Termo de encerramento gerado
- [ ] Evento de auditoria criado
- [ ] Tempo de resposta < 2s

---

### TC-BE-02 - Bloquear insercao em livro fechado

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-02 |
| **Cenario** | CN-BE-05, CN-BE-22 |
| **Massa** | MT-LIVRO-FECHADO, MT-USER-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/atos
Authorization: Bearer {token}
Content-Type: application/json

{
  "livro_id": "550e8400-e29b-41d4-a716-446655440101",
  "tipo": "ESCRITURA",
  "numero": 123
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "bad_request",
  "message": "Livro fechado. Novas insercoes nao permitidas",
  "code": "LIVRO_FECHADO"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Mensagem clara
- [ ] Ato NAO criado
- [ ] Log de tentativa registrado

---

### TC-BE-03 - Validar pendencias antes de fechar

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-03 |
| **Cenario** | CN-BE-13 |
| **Massa** | MT-LIVRO-COM-PENDENCIAS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Livro com 2 atos em status RASCUNHO

#### Request

```http
POST /api/livros/{id}/fechar
Authorization: Bearer {token}

{
  "motivo": "ENCERRAMENTO_ANUAL"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "validation_error",
  "message": "Finalize os atos pendentes antes de fechar",
  "pendencias": {
    "atos_rascunho": ["uuid-ato-1", "uuid-ato-2"]
  }
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Lista de pendencias retornada
- [ ] Livro NAO fechado

---

### TC-BE-04 - Obter resumo antes do fechamento

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-04 |
| **Cenario** | CN-BE-04 |
| **Massa** | MT-LIVRO-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/livros/{id}/resumo-fechamento
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "livro_id": "550e8400-e29b-41d4-a716-446655440100",
  "primeiro_ato": {
    "numero": 1,
    "data": "2024-01-15"
  },
  "ultimo_ato": {
    "numero": 500,
    "data": "2024-12-01"
  },
  "total_atos": 500,
  "folhas_utilizadas": 450,
  "folhas_em_branco": 50,
  "pendencias": []
}
```

#### Criterios de Aprovacao
- [ ] Estatisticas corretas
- [ ] Datas formatadas
- [ ] Pendencias listadas

---

## Testes de Termo de Encerramento (UC02)

### TC-BE-09 - Gerar termo automaticamente

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-09 |
| **Cenario** | CN-BE-02 |
| **Massa** | MT-LIVRO-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Livro sendo fechado
- Modelo de termo configurado

#### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Fechar livro | HTTP 200 |
| 2 | Verificar termo_encerramento_id | ID retornado |
| 3 | GET /api/termos/{id} | Termo existe |
| 4 | Verificar variaveis | Substituidas corretamente |
| 5 | Verificar PDF | Documento gerado |

#### Criterios de Aprovacao
- [ ] Termo criado automaticamente
- [ ] Variaveis substituidas
- [ ] PDF gerado
- [ ] Status PENDENTE_ASSINATURA
- [ ] tenant_id correto

---

## Testes de Reabertura (UC03)

### TC-BE-13 - Reabrir livro com autorizacao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-13 |
| **Cenario** | CN-BE-07 |
| **Massa** | MT-LIVRO-FECHADO, MT-AUTORIZACAO-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/livros/{id}/reabrir
Authorization: Bearer {token}

{
  "motivo": "ERRO_FECHAMENTO",
  "justificativa": "Livro fechado por engano",
  "autorizacao_id": "550e8400-e29b-41d4-a716-446655440300"
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "id": "550e8400-e29b-41d4-a716-446655440101",
  "status": "ABERTO",
  "data_reabertura": "2025-12-01T11:00:00Z",
  "motivo_reabertura": "ERRO_FECHAMENTO",
  "termo_encerramento_invalidado": true
}
```

#### Criterios de Aprovacao
- [ ] Status alterado para ABERTO
- [ ] Termo invalidado
- [ ] Log de auditoria CRITICO

---

### TC-BE-14 - Bloquear reabertura sem justificativa

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-14 |
| **Cenario** | CN-BE-17 |
| **Massa** | MT-LIVRO-FECHADO |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/livros/{id}/reabrir
Authorization: Bearer {token}

{
  "motivo": "ERRO_FECHAMENTO"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "validation_error",
  "message": "Justificativa obrigatoria para reabertura",
  "field": "justificativa"
}
```

---

## Testes de Retificacao (UC04)

### TC-BE-17 - Criar retificacao em livro fechado

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-17 |
| **Cenario** | CN-BE-06 |
| **Massa** | MT-LIVRO-FECHADO, MT-ATO-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/atos/{id}/retificar
Authorization: Bearer {token}

{
  "tipo_retificacao": "ADMINISTRATIVA",
  "fundamento_legal": "Art. 213 LRP",
  "descricao": "Correcao de erro material",
  "valor_anterior": "Joao da Silva",
  "valor_corrigido": "Joao de Silva"
}
```

#### Response Esperado

```http
HTTP/1.1 201 Created

{
  "id": "550e8400-e29b-41d4-a716-446655440400",
  "ato_id": "550e8400-e29b-41d4-a716-446655440150",
  "tipo": "ADMINISTRATIVA",
  "data_retificacao": "2025-12-01T12:00:00Z",
  "usuario_id": "550e8400-e29b-41d4-a716-446655440010"
}
```

#### Criterios de Aprovacao
- [ ] Retificacao criada
- [ ] Vinculada ao ato
- [ ] Livro permanece FECHADO
- [ ] tenant_id validado

---

## Testes de Arquivamento (UC05)

### TC-BE-20 - Arquivar livro fechado

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-20 |
| **Cenario** | CN-BE-08 |
| **Massa** | MT-LIVRO-FECHADO-ANTIGO |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/livros/{id}/arquivar
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "id": "550e8400-e29b-41d4-a716-446655440102",
  "status": "ARQUIVADO",
  "data_arquivamento": "2025-12-01T13:00:00Z"
}
```

---

## Testes de Seguranca Cross-Tenant

### TC-BE-23 - Bloquear fechamento cross-tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-23 |
| **Cenario** | CN-BE-28 |
| **Massa** | MT-USER-01, MT-LIVRO-TENANT-B |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Usuario do Tenant A
- Livro do Tenant B

#### Request

```http
POST /api/livros/{id-tenant-b}/fechar
Authorization: Bearer {token-tenant-a}

{
  "motivo": "ENCERRAMENTO_ANUAL"
}
```

#### Response Esperado

```http
HTTP/1.1 404 Not Found

{
  "error": "not_found",
  "message": "Recurso nao encontrado"
}
```

#### Log Esperado

```json
{
  "event_type": "CROSS_TENANT_ACCESS",
  "severity": "CRITICO",
  "user_id": "uuid-user-tenant-a",
  "tenant_id_token": "uuid-tenant-a",
  "tenant_id_recurso": "uuid-tenant-b",
  "recurso_tipo": "livro",
  "operacao": "fechar"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 404 retornado
- [ ] Livro do Tenant B NAO fechado
- [ ] Log CRITICO registrado
- [ ] Nenhum dado do Tenant B exposto

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | Regra de Negocio | UC |
|---------------|---------|-------|------------------|-----|
| TC-BE-01 | CN-BE-01 | MT-LIVRO-01, MT-USER-01 | RN-063.1 | UC01 |
| TC-BE-02 | CN-BE-05, CN-BE-22 | MT-LIVRO-FECHADO | RN-063.1 | UC01 |
| TC-BE-03 | CN-BE-13 | MT-LIVRO-COM-PENDENCIAS | RN-063.1 | UC01 |
| TC-BE-09 | CN-BE-02 | MT-LIVRO-01 | RN-063.3, RN-063.4 | UC02 |
| TC-BE-13 | CN-BE-07 | MT-LIVRO-FECHADO | RN-063.5 | UC03 |
| TC-BE-17 | CN-BE-06 | MT-ATO-01 | RN-063.2 | UC04 |
| TC-BE-20 | CN-BE-08 | MT-LIVRO-FECHADO-ANTIGO | - | UC05 |
| TC-BE-23 | CN-BE-28 | MT-LIVRO-TENANT-B | Multi-tenant | UC01 |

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
| TC-BE-13 | - | - | - |
| TC-BE-14 | - | - | - |
| TC-BE-17 | - | - | - |
| TC-BE-20 | - | - | - |
| TC-BE-23 | - | - | - |

**Resumo:**
- Total: 27
- Passou: 0
- Falhou: 0
- Bloqueado: 0

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
