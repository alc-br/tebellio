# Casos de Teste Backend - RF093

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF093 - Endpoint GetPagesByRange (Smart Retrieval)
**CN Relacionado:** CN-RF093-Backend
**MT Relacionado:** MT-RF093-Backend
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Operacoes Principais | 8 | TC-BE-01 a TC-BE-08 |
| Validacoes | 10 | TC-BE-09 a TC-BE-18 |
| Seguranca | 6 | TC-BE-19 a TC-BE-24 |
| Performance | 3 | TC-BE-25 a TC-BE-27 |
| **TOTAL** | **27** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 27 |
| Passou | 0 |
| Falhou | 0 |

---

## Testes Principais

### TC-BE-01 - Operacao principal do Endpoint GetPagesByRange (Smart Retrieval)

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-01 |
| **Cenario** | CN-BE-01 |
| **Massa** | MT-TENANT-01, MT-JWT-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- API rodando
- Usuario autenticado
- Dados de teste carregados

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Autenticar | MT-JWT-01 | Token valido |
| 2 | Executar operacao | Payload valido | HTTP 200/201 |
| 3 | Verificar response | - | Dados corretos |
| 4 | Validar banco | - | Dados persistidos |

#### Request

```http
[Metodo HTTP] [Endpoint]
Authorization: Bearer {MT-JWT-01}
Content-Type: application/json

{
  "campo1": "valor1",
  "campo2": "valor2"
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": "uuid",
  "campo1": "valor1",
  "created_at": "2025-12-01T10:00:00Z"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200/201 retornado
- [ ] Response conforme schema
- [ ] Dados persistidos corretamente
- [ ] Auditoria registrada
- [ ] Tempo < 500ms

---

### TC-BE-02 a TC-BE-08 - [Casos de teste adicionais]

_Casos de teste cobrindo diferentes aspectos da funcionalidade_

---

## Testes de Validacao

### TC-BE-09 - Validar payload invalido

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-09 |
| **Cenario** | CN-BE-11 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
[Metodo HTTP] [Endpoint]
Authorization: Bearer {MT-JWT-01}
Content-Type: application/json

{
  "campo_invalido": "valor"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "validation_error",
  "message": "Campos obrigatorios ausentes",
  "errors": [
    {
      "field": "campo1",
      "message": "Campo obrigatorio"
    }
  ]
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Mensagens de erro descritivas
- [ ] Nenhuma alteracao no banco

---

## Testes de Seguranca

### TC-BE-19 - Isolamento multi-tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-19 |
| **Cenario** | CN-BE-29 |
| **Massa** | MT-TENANT-01, MT-TENANT-02 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Criterios de Aprovacao
- [ ] Apenas dados do tenant correto acessados
- [ ] WHERE tenant_id aplicado
- [ ] Log de seguranca se tentativa cross-tenant

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC |
|---------------|---------|-------|----|
| TC-BE-01 | CN-BE-01 | MT-TENANT-01 | UC01 |
| TC-BE-09 | CN-BE-11 | MT-TENANT-01 | UC01 |
| TC-BE-19 | CN-BE-29 | MT-TENANT-01, MT-TENANT-02 | UC01 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial - Script automatizado |
