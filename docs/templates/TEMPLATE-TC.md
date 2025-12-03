# Casos de Teste - RF###

**Versao:** 1.0
**Data:** YYYY-MM-DD
**RF Relacionado:** [RF### - Nome do Requisito]
**CN Relacionado:** CN-RF###
**MT Relacionado:** MT-RF###

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Backend (API) | X | TC-API-01 a TC-API-XX |
| Frontend (E2E) | X | TC-E2E-01 a TC-E2E-XX |
| Integracao | X | TC-INT-01 a TC-INT-XX |
| **TOTAL** | **XX** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | X |
| Passou | X |
| Falhou | X |
| Bloqueado | X |

---

## Testes de Backend (API)

### TC-API-01 - Criar [entidade] via POST

| Campo | Valor |
|-------|-------|
| **ID** | TC-API-01 |
| **Cenario** | CN01 |
| **Massa** | MT01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- API rodando
- Usuario autenticado (token valido)
- Tenant configurado

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Obter token de autenticacao | MT-USER01 | Token JWT retornado |
| 2 | Enviar POST /api/[entidade] | MT01 | HTTP 201 Created |
| 3 | Verificar response body | - | ID do registro retornado |
| 4 | Enviar GET /api/[entidade]/{id} | ID retornado | HTTP 200, dados corretos |

#### Request

```http
POST /api/[entidade]
Authorization: Bearer {token}
Content-Type: application/json

{
  "campo1": "Valor Valido",
  "campo2": "email@exemplo.com",
  "campo3": 100
}
```

#### Response Esperado

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "id": "uuid-gerado",
  "campo1": "Valor Valido",
  "campo2": "email@exemplo.com",
  "campo3": 100,
  "createdAt": "2025-01-15T10:30:00Z"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 retornado
- [ ] ID valido no response
- [ ] Dados persistidos no banco
- [ ] Tempo de resposta < 500ms

---

### TC-API-02 - Listar [entidades] via GET

| Campo | Valor |
|-------|-------|
| **ID** | TC-API-02 |
| **Cenario** | CN02 |
| **Massa** | MT03 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- API rodando
- Usuario autenticado
- Massa MT03 carregada (5 registros)

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Obter token de autenticacao | MT-USER01 | Token JWT retornado |
| 2 | Enviar GET /api/[entidade] | - | HTTP 200, lista retornada |
| 3 | Verificar quantidade | - | 5 registros (ou conforme paginacao) |
| 4 | Verificar campos | - | Campos corretos em cada item |

#### Request

```http
GET /api/[entidade]?page=1&pageSize=10
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "items": [...],
  "totalCount": 5,
  "page": 1,
  "pageSize": 10
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Lista com itens corretos
- [ ] Paginacao funcionando
- [ ] Tempo de resposta < 1000ms

---

### TC-API-03 - Criar sem campos obrigatorios (validacao)

| Campo | Valor |
|-------|-------|
| **ID** | TC-API-03 |
| **Cenario** | CN10 |
| **Massa** | MT10 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Obter token | MT-USER01 | Token retornado |
| 2 | Enviar POST com campo1 vazio | MT10 | HTTP 400 Bad Request |
| 3 | Verificar mensagem de erro | - | "campo1 e obrigatorio" |

#### Request

```http
POST /api/[entidade]
Authorization: Bearer {token}
Content-Type: application/json

{
  "campo1": "",
  "campo2": "email@exemplo.com"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json

{
  "errors": [
    {
      "field": "campo1",
      "message": "campo1 e obrigatorio"
    }
  ]
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Mensagem de erro clara
- [ ] Registro NAO criado no banco

---

### TC-API-04 - Acesso a dados de outro tenant (seguranca)

| Campo | Valor |
|-------|-------|
| **ID** | TC-API-04 |
| **Cenario** | CN32 |
| **Massa** | MT-USER04 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Registro existe no Tenant A
- Usuario autenticado pertence ao Tenant B

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Obter token do Tenant B | MT-USER04 | Token retornado |
| 2 | Tentar GET registro do Tenant A | ID do Tenant A | HTTP 404 Not Found |
| 3 | Verificar que dados NAO vazam | - | Nenhuma info do registro |

#### Request

```http
GET /api/[entidade]/{id-tenant-a}
Authorization: Bearer {token-tenant-b}
```

#### Response Esperado

```http
HTTP/1.1 404 Not Found
```

#### Criterios de Aprovacao
- [ ] HTTP 404 retornado (NAO 200, NAO 403)
- [ ] Nenhum dado do outro tenant exposto
- [ ] Log de seguranca registrado

---

### TC-API-05 - SQL Injection (seguranca)

| Campo | Valor |
|-------|-------|
| **ID** | TC-API-05 |
| **Cenario** | CN33 |
| **Massa** | MT30 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Obter token | MT-USER01 | Token retornado |
| 2 | Enviar POST com SQL malicioso | MT30 | HTTP 201 ou 400 |
| 3 | Verificar que SQL nao executou | - | Banco intacto |
| 4 | Verificar se dado foi sanitizado | - | Armazenado como texto |

#### Request

```http
POST /api/[entidade]
Authorization: Bearer {token}
Content-Type: application/json

{
  "campo1": "'; DROP TABLE users; --",
  "campo2": "email@teste.com"
}
```

#### Criterios de Aprovacao
- [ ] Banco de dados intacto
- [ ] Tabelas nao deletadas
- [ ] Valor tratado como texto literal

---

## Testes de Frontend (E2E)

### TC-E2E-01 - Fluxo completo de criacao

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-01 |
| **Cenario** | CN01 |
| **Massa** | MT01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim (Playwright) |
| **Status** | Pendente |

#### Pre-condicoes
- Aplicacao rodando
- Usuario de teste criado

#### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Acessar pagina de login | Tela de login exibida |
| 2 | Preencher credenciais MT-USER01 | - |
| 3 | Clicar em "Entrar" | Dashboard exibido |
| 4 | Navegar para [entidade] | Listagem exibida |
| 5 | Clicar em "Novo" | Formulario exibido |
| 6 | Preencher campos (MT01) | - |
| 7 | Clicar em "Salvar" | Mensagem de sucesso |
| 8 | Verificar listagem | Novo registro visivel |

#### Script Playwright

```typescript
test('TC-E2E-01 - Criar [entidade]', async ({ page }) => {
  // Login
  await page.goto('/login');
  await page.fill('[name="email"]', 'admin@teste.com');
  await page.fill('[name="password"]', 'Admin@123');
  await page.click('button[type="submit"]');

  // Navegar
  await page.waitForURL('/dashboard');
  await page.click('text=[Entidade]');

  // Criar
  await page.click('text=Novo');
  await page.fill('[name="campo1"]', 'Valor Valido');
  await page.fill('[name="campo2"]', 'email@exemplo.com');
  await page.click('text=Salvar');

  // Verificar
  await expect(page.locator('text=Registro criado')).toBeVisible();
  await expect(page.locator('text=Valor Valido')).toBeVisible();
});
```

#### Criterios de Aprovacao
- [ ] Fluxo completo sem erros
- [ ] Registro visivel na listagem
- [ ] Screenshot de sucesso capturado

---

### TC-E2E-02 - Validacao de campos no formulario

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-02 |
| **Cenario** | CN10, CN11 |
| **Massa** | MT10, MT11 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Login e navegar para formulario | Formulario exibido |
| 2 | Deixar campo1 vazio e clicar Salvar | Erro "campo1 e obrigatorio" |
| 3 | Preencher email invalido | Erro "Email invalido" |
| 4 | Corrigir campos | - |
| 5 | Salvar | Sucesso |

#### Criterios de Aprovacao
- [ ] Mensagens de erro claras
- [ ] Campos destacados em vermelho
- [ ] Formulario NAO submete com erros

---

## Testes de Integracao

### TC-INT-01 - Webhook de criacao

| Campo | Valor |
|-------|-------|
| **ID** | TC-INT-01 |
| **Cenario** | CN40 |
| **Massa** | MT01 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Webhook configurado para receber eventos
- Endpoint de mock configurado

#### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Configurar mock para receber webhook | Mock pronto |
| 2 | Criar registro via API | HTTP 201 |
| 3 | Verificar chamada ao webhook | Webhook recebeu evento |
| 4 | Verificar payload do evento | Dados corretos |

#### Criterios de Aprovacao
- [ ] Webhook chamado
- [ ] Evento "[entidade].created" recebido
- [ ] Payload contem dados do registro

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | Regra de Negocio | UC |
|---------------|---------|-------|------------------|-----|
| TC-API-01 | CN01 | MT01 | RN01, RN02 | UC02 |
| TC-API-02 | CN02 | MT03 | RN01 | UC01 |
| TC-API-03 | CN10 | MT10 | RN03 | UC02 |
| TC-API-04 | CN32 | MT-USER04 | RN-SEC01 | Todos |
| TC-API-05 | CN33 | MT30 | RN-SEC02 | UC02 |
| TC-E2E-01 | CN01 | MT01 | RN01, RN02 | UC02 |
| TC-E2E-02 | CN10, CN11 | MT10, MT11 | RN03 | UC02 |
| TC-INT-01 | CN40 | MT01 | RN-INT01 | UC02 |

---

## Resultados de Execucao

### Execucao: [DATA]

| Caso de Teste | Status | Tempo | Observacao |
|---------------|--------|-------|------------|
| TC-API-01 | - | - | - |
| TC-API-02 | - | - | - |
| TC-API-03 | - | - | - |
| TC-API-04 | - | - | - |
| TC-API-05 | - | - | - |
| TC-E2E-01 | - | - | - |
| TC-E2E-02 | - | - | - |
| TC-INT-01 | - | - | - |

**Resumo:**
- Total: X
- Passou: X
- Falhou: X
- Bloqueado: X

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | YYYY-MM-DD | [Nome] | Versao inicial |
