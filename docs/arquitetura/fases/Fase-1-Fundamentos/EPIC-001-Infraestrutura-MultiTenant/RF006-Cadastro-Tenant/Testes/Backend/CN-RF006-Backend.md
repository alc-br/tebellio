# Cenarios de Teste Backend - RF006

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF006 - Cadastro de Tenant
**UC Relacionado:** UC-RF006
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Caminho Feliz) | 15 | CN-BE-01 a CN-BE-15 |
| Negativos (Validacoes) | 18 | CN-BE-16 a CN-BE-33 |
| Borda (Limites) | 8 | CN-BE-34 a CN-BE-41 |
| Seguranca | 6 | CN-BE-42 a CN-BE-47 |
| Performance | 3 | CN-BE-48 a CN-BE-50 |
| **TOTAL** | **50** | - |

---

## UC01 - Listar Tenants

### Cenarios Positivos

#### CN-BE-01 - Listar todos os tenants com paginacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Super Admin autenticado, tenants cadastrados
- **Dados de Entrada:** GET /admin/tenants?page=1&pageSize=20
- **Acao:** Listar tenants com paginacao
- **Resultado Esperado:**
  - HTTP 200 OK
  - Array de tenants retornado
  - Campos: id, cns, razao_social, cnpj, plano, status, created_at
  - Paginacao: totalCount, page, pageSize
  - CNPJ formatado (XX.XXX.XXX/XXXX-XX)

---

#### CN-BE-02 - Filtrar tenants por status

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** GET /admin/tenants?status=ACTIVE
- **Acao:** Filtrar por status ativo
- **Resultado Esperado:**
  - HTTP 200 OK
  - Apenas tenants com status=ACTIVE retornados
  - Outros status nao aparecem na lista

---

#### CN-BE-03 - Filtrar tenants por plano

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** GET /admin/tenants?plano=ENTERPRISE
- **Acao:** Filtrar por plano Enterprise
- **Resultado Esperado:**
  - HTTP 200 OK
  - Apenas tenants com plano=ENTERPRISE retornados

---

#### CN-BE-04 - Buscar tenant por CNS

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** GET /admin/tenants?search=CNS123
- **Acao:** Buscar por CNS
- **Resultado Esperado:**
  - HTTP 200 OK
  - Tenant com CNS="CNS123" retornado
  - Busca case-insensitive

---

#### CN-BE-05 - Buscar tenant por CNPJ

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** GET /admin/tenants?search=12.345.678/0001-01
- **Acao:** Buscar por CNPJ formatado
- **Resultado Esperado:**
  - HTTP 200 OK
  - Tenant encontrado mesmo com formatacao
  - Busca funciona com ou sem pontos/barras

---

## UC02 - Criar Tenant

### Cenarios Positivos

#### CN-BE-06 - Criar tenant com dados completos

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** POST /admin/tenants com todos os campos obrigatorios
- **Acao:** Criar novo tenant
- **Resultado Esperado:**
  - HTTP 201 Created
  - Tenant criado com status=PENDING
  - UUID gerado automaticamente
  - Limites aplicados conforme plano
  - Email de ativacao enviado
  - Location header com URL do recurso

---

#### CN-BE-07 - Criar tenant com plano Basic

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** Tenant com plano=BASIC
- **Acao:** Criar tenant
- **Resultado Esperado:**
  - HTTP 201 Created
  - max_storage = 100 GB
  - max_users = 5
  - Limites aplicados corretamente

---

#### CN-BE-08 - Criar tenant com plano Professional

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** Tenant com plano=PROFESSIONAL
- **Acao:** Criar tenant
- **Resultado Esperado:**
  - HTTP 201 Created
  - max_storage = 500 GB
  - max_users = 20

---

#### CN-BE-09 - Criar tenant com plano Enterprise

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** Tenant com plano=ENTERPRISE
- **Acao:** Criar tenant
- **Resultado Esperado:**
  - HTTP 201 Created
  - max_storage = NULL (ilimitado)
  - max_users = NULL (ilimitado)

---

#### CN-BE-10 - Buscar endereco via CEP

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 - FA03 |
| **Prioridade** | Media |

- **Pre-condicao:** Integracao ViaCEP configurada
- **Dados de Entrada:** GET /admin/cep/01310-100
- **Acao:** Consultar CEP
- **Resultado Esperado:**
  - HTTP 200 OK
  - Dados retornados: logradouro, bairro, cidade, uf
  - Campos preenchidos automaticamente

---

### Cenarios Negativos

#### CN-BE-16 - Criar tenant com CNPJ invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-16 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** CNPJ="12.345.678/0001-00" (digito verificador errado)
- **Acao:** Tentar criar tenant
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "CNPJ invalido"
  - Campo: "cnpj"
  - Tenant NAO criado

---

#### CN-BE-17 - Criar tenant com CNS duplicado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-17 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tenant com CNS="CNS123" ja existe
- **Dados de Entrada:** Novo tenant com mesmo CNS="CNS123"
- **Acao:** Tentar criar tenant
- **Resultado Esperado:**
  - HTTP 409 Conflict
  - Mensagem: "CNS ja cadastrado na plataforma"
  - Campo: "cns"

---

#### CN-BE-18 - Criar tenant com CNPJ duplicado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-18 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tenant com CNPJ="12.345.678/0001-01" ja existe
- **Dados de Entrada:** Novo tenant com mesmo CNPJ
- **Acao:** Tentar criar tenant
- **Resultado Esperado:**
  - HTTP 409 Conflict
  - Mensagem: "CNPJ ja cadastrado na plataforma"
  - Campo: "cnpj"

---

#### CN-BE-19 - Criar tenant com email invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-19 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** email="email-invalido"
- **Acao:** Tentar criar tenant
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Email invalido"
  - Campo: "email"

---

#### CN-BE-20 - Criar tenant sem campos obrigatorios

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-20 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** Body sem campo "razao_social"
- **Acao:** Tentar criar tenant
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Campo obrigatorio: razao_social"
  - Array de erros de validacao

---

#### CN-BE-21 - Criar tenant com CNPJ sem digitos

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-21 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** cnpj="12.345.678/0001" (incompleto)
- **Acao:** Tentar criar tenant
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "CNPJ deve conter 14 digitos"

---

#### CN-BE-22 - Criar tenant com plano invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-22 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** plano="PREMIUM" (nao existe)
- **Acao:** Tentar criar tenant
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Plano invalido. Valores aceitos: BASIC, PROFESSIONAL, ENTERPRISE"

---

#### CN-BE-23 - Criar tenant com CEP invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-23 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** cep="123" (formato invalido)
- **Acao:** Tentar criar tenant
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "CEP deve conter 8 digitos"

---

#### CN-BE-24 - Falha no envio de email

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-24 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX05 |
| **Prioridade** | Alta |

- **Pre-condicao:** Servico de email indisponivel
- **Dados de Entrada:** Dados validos de tenant
- **Acao:** Criar tenant
- **Resultado Esperado:**
  - HTTP 201 Created (tenant criado)
  - Tenant com status=PENDING
  - Flag email_pending=true
  - Log de erro registrado
  - Alerta enviado ao Super Admin

---

## UC03 - Visualizar Tenant

### Cenarios Positivos

#### CN-BE-11 - Visualizar detalhes de tenant existente

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-11 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Super Admin autenticado, tenant existe
- **Dados de Entrada:** GET /admin/tenants/{id}
- **Acao:** Buscar tenant por ID
- **Resultado Esperado:**
  - HTTP 200 OK
  - Todos os campos do tenant retornados
  - Campos de auditoria: created_at, created_by, updated_at, updated_by
  - Uso atual: storage_used, users_count
  - Limites: max_storage, max_users

---

#### CN-BE-12 - Visualizar indicadores de uso

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-12 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Tenant com uso proximo ao limite
- **Dados de Entrada:** GET /admin/tenants/{id}
- **Acao:** Buscar tenant
- **Resultado Esperado:**
  - storage_used calculado corretamente
  - storage_percentage > 80 retorna flag warning
  - storage_percentage > 95 retorna flag critical

---

### Cenarios Negativos

#### CN-BE-25 - Visualizar tenant inexistente

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-25 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 - EX01 |
| **Prioridade** | Media |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** GET /admin/tenants/{id-inexistente}
- **Acao:** Buscar tenant
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Mensagem: "Tenant nao encontrado"

---

#### CN-BE-26 - Visualizar tenant com ID invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-26 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** GET /admin/tenants/abc123 (nao e UUID)
- **Acao:** Buscar tenant
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "ID invalido"

---

## UC04 - Editar Tenant

### Cenarios Positivos

#### CN-BE-13 - Atualizar dados cadastrais do tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-13 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Super Admin autenticado, tenant existe
- **Dados de Entrada:** PUT /admin/tenants/{id} com campos editaveis
- **Acao:** Atualizar tenant
- **Resultado Esperado:**
  - HTTP 200 OK
  - Campos atualizados no banco
  - updated_at atualizado
  - updated_by = ID do Super Admin
  - Log de auditoria registrado

---

#### CN-BE-14 - Upgrade de plano

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-14 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 - FA03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tenant com plano=BASIC
- **Dados de Entrada:** plano=PROFESSIONAL
- **Acao:** Atualizar plano
- **Resultado Esperado:**
  - HTTP 200 OK
  - Novos limites aplicados imediatamente
  - max_storage = 500 GB
  - max_users = 20

---

### Cenarios Negativos

#### CN-BE-27 - Tentar editar CNPJ (campo bloqueado)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-27 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tenant existe
- **Dados de Entrada:** PUT com cnpj diferente
- **Acao:** Tentar atualizar CNPJ
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Campo CNPJ nao pode ser alterado"

---

#### CN-BE-28 - Tentar editar CNS (campo bloqueado)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-28 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tenant existe
- **Dados de Entrada:** PUT com cns diferente
- **Acao:** Tentar atualizar CNS
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Campo CNS nao pode ser alterado"

---

#### CN-BE-29 - Downgrade com uso acima do limite

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-29 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 - FA02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tenant PROFESSIONAL com 15 usuarios ativos
- **Dados de Entrada:** plano=BASIC (max 5 usuarios)
- **Acao:** Tentar downgrade
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Uso atual (15 usuarios) excede limite do plano BASIC (5 usuarios)"
  - Sugestao: "Remova usuarios antes do downgrade"

---

#### CN-BE-30 - Atualizar email com formato invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-30 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 - EX01 |
| **Prioridade** | Media |

- **Pre-condicao:** Tenant existe
- **Dados de Entrada:** email="email-invalido"
- **Acao:** Tentar atualizar
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Email invalido"

---

## UC05 - Ativar Tenant

### Cenarios Positivos

#### CN-BE-15 - Ativar tenant com token valido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-15 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tenant com status=PENDING, token valido
- **Dados de Entrada:** POST /tenants/activate/{token} com senha
- **Acao:** Ativar tenant
- **Resultado Esperado:**
  - HTTP 200 OK
  - Tenant status = ACTIVE
  - Usuario Admin criado para o tenant
  - Senha hasheada corretamente
  - Token invalidado
  - Email de confirmacao enviado

---

### Cenarios Negativos

#### CN-BE-31 - Ativar com token expirado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-31 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC05 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Token gerado ha mais de 48 horas
- **Dados de Entrada:** Token expirado
- **Acao:** Tentar ativar
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Link expirado. Solicite reenvio ao suporte."

---

#### CN-BE-32 - Ativar tenant ja ativo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-32 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC05 - EX02 |
| **Prioridade** | Media |

- **Pre-condicao:** Tenant com status=ACTIVE
- **Dados de Entrada:** Token valido, mas tenant ja ativado
- **Acao:** Tentar ativar novamente
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Conta ja ativada. Faca login."

---

#### CN-BE-33 - Ativar com senha fraca

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-33 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC05 - EX03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Token valido
- **Dados de Entrada:** senha="123456" (nao atende requisitos)
- **Acao:** Tentar ativar
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Senha deve conter no minimo 8 caracteres, 1 maiuscula, 1 numero e 1 caractere especial"

---

## UC06 - Reenviar Email Ativacao

### Cenarios Positivos

#### CN-BE-10 - Reenviar email com sucesso

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC06 |
| **Prioridade** | Alta |

- **Pre-condicao:** Super Admin autenticado, tenant PENDING
- **Dados de Entrada:** POST /admin/tenants/{id}/resend-activation
- **Acao:** Reenviar email
- **Resultado Esperado:**
  - HTTP 200 OK
  - Novo token gerado
  - Token anterior invalidado
  - Email enviado
  - Mensagem: "Email reenviado com sucesso"

---

### Cenarios Negativos

#### CN-BE-34 - Reenviar para tenant ja ativo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-34 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC06 - EX01 |
| **Prioridade** | Media |

- **Pre-condicao:** Tenant com status=ACTIVE
- **Dados de Entrada:** POST /admin/tenants/{id}/resend-activation
- **Acao:** Tentar reenviar
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Tenant ja foi ativado"

---

## Cenarios de Borda

#### CN-BE-35 - Razao social com tamanho maximo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-35 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** razao_social com 200 caracteres (limite)
- **Acao:** Criar tenant
- **Resultado Esperado:**
  - HTTP 201 Created
  - Texto completo armazenado

---

#### CN-BE-36 - Razao social acima do limite

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-36 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** razao_social com 201 caracteres
- **Acao:** Tentar criar tenant
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Razao social deve conter no maximo 200 caracteres"

---

#### CN-BE-37 - Observacoes com 1000 caracteres

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-37 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** observacoes com 1000 caracteres (limite)
- **Acao:** Criar tenant
- **Resultado Esperado:**
  - HTTP 201 Created
  - Texto completo armazenado

---

#### CN-BE-38 - CNS com 20 caracteres

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-38 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** cns com 20 caracteres
- **Acao:** Criar tenant
- **Resultado Esperado:**
  - HTTP 201 Created
  - CNS armazenado corretamente

---

#### CN-BE-39 - CNPJ com apenas numeros

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-39 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** cnpj="12345678000101" (sem formatacao)
- **Acao:** Criar tenant
- **Resultado Esperado:**
  - HTTP 201 Created
  - CNPJ validado e armazenado sem formatacao
  - API retorna CNPJ formatado

---

#### CN-BE-40 - Paginacao com pageSize maximo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-40 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** GET /admin/tenants?pageSize=100
- **Acao:** Listar com pageSize maximo
- **Resultado Esperado:**
  - HTTP 200 OK
  - Ate 100 registros retornados
  - Performance aceitavel

---

#### CN-BE-41 - Paginacao com pageSize acima do maximo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-41 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** GET /admin/tenants?pageSize=500
- **Acao:** Tentar listar com pageSize excessivo
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "PageSize maximo: 100"
  - OU: Ajusta automaticamente para 100

---

## Cenarios de Seguranca

#### CN-BE-42 - Criar tenant sem autenticacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-42 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Nenhuma autenticacao
- **Dados de Entrada:** POST /admin/tenants sem token
- **Acao:** Tentar criar tenant
- **Resultado Esperado:**
  - HTTP 401 Unauthorized
  - Mensagem: "Autenticacao necessaria"

---

#### CN-BE-43 - Criar tenant sem permissao de Super Admin

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-43 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario comum autenticado (nao Super Admin)
- **Dados de Entrada:** POST /admin/tenants
- **Acao:** Tentar criar tenant
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem: "Acesso negado. Apenas Super Admin."

---

#### CN-BE-44 - SQL Injection no campo CNS

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-44 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** cns="CNS'; DROP TABLE tenants;--"
- **Acao:** Tentar criar tenant
- **Resultado Esperado:**
  - Query parametrizada previne injection
  - Tenant criado com CNS literal (se valido) ou rejeitado
  - Banco de dados intacto

---

#### CN-BE-45 - XSS no campo razao_social

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-45 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** razao_social="<script>alert('XSS')</script>"
- **Acao:** Criar tenant
- **Resultado Esperado:**
  - HTTP 201 Created
  - Texto armazenado como string literal
  - Frontend sanitiza ao exibir (teste frontend)

---

#### CN-BE-46 - Rate limiting em criacao de tenants

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-46 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** 10 requisicoes de criacao em 1 minuto
- **Acao:** Criar multiplos tenants rapidamente
- **Resultado Esperado:**
  - Primeiras requisicoes: HTTP 201
  - Apos limite: HTTP 429 Too Many Requests
  - Mensagem: "Limite de requisicoes excedido"

---

#### CN-BE-47 - Log de auditoria em todas operacoes

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-47 |
| **Categoria** | Seguranca |
| **UC Relacionado** | Todos |
| **Prioridade** | Alta |

- **Pre-condicao:** Qualquer operacao CRUD em tenant
- **Dados de Entrada:** N/A
- **Acao:** Verificar logs
- **Resultado Esperado:**
  - Log criado com: action, user_id, tenant_id, timestamp
  - Campos alterados registrados (para UPDATE)
  - IP e User-Agent salvos

---

## Cenarios de Performance

#### CN-BE-48 - Tempo de resposta na listagem

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-48 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** 1000 tenants cadastrados
- **Dados de Entrada:** GET /admin/tenants?page=1&pageSize=20
- **Acao:** Listar tenants
- **Resultado Esperado:**
  - Tempo de resposta < 500ms
  - Query usa indices corretos
  - Paginacao eficiente

---

#### CN-BE-49 - Tempo de criacao de tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-49 |
| **Categoria** | Performance |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** Dados completos de tenant
- **Acao:** Criar tenant
- **Resultado Esperado:**
  - Tempo de resposta < 2s
  - Email enviado em background (assíncrono)
  - Resposta retorna antes do envio de email

---

#### CN-BE-50 - Busca com filtros combinados

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-50 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** 1000 tenants cadastrados
- **Dados de Entrada:** GET /admin/tenants?status=ACTIVE&plano=ENTERPRISE&search=Cartorio
- **Acao:** Filtrar com multiplos criterios
- **Resultado Esperado:**
  - Tempo de resposta < 800ms
  - Query otimizada com indices compostos
  - Resultado correto e paginado

---

## Matriz de Rastreabilidade

| Cenario | UC | Regra de Negocio | Prioridade |
|---------|-----|------------------|------------|
| CN-BE-01 a CN-BE-05 | UC01 | - | Alta |
| CN-BE-06 a CN-BE-10 | UC02 | RN-006.1, RN-006.2, RN-006.3, RN-006.4 | Critica |
| CN-BE-11, CN-BE-12 | UC03 | - | Alta |
| CN-BE-13, CN-BE-14 | UC04 | RN-006.4 | Alta |
| CN-BE-15 | UC05 | - | Critica |
| CN-BE-10 | UC06 | RN-006.3 | Alta |
| CN-BE-16 a CN-BE-34 | Negativos | RN-006.1, RN-006.2 | Critica |
| CN-BE-35 a CN-BE-41 | Borda | - | Baixa |
| CN-BE-42 a CN-BE-47 | Seguranca | - | Critica |
| CN-BE-48 a CN-BE-50 | Performance | - | Media |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
