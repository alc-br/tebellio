# Cenários de Teste Backend - RF005

**Versão:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF005 - Gestão de Séries (Acervos)
**Tipo:** Backend API Tests
**Status:** Planejamento

---

## Índice de Cenários

| ID | UC | Nome | Prioridade | Status |
|----|----|----- |------------|--------|
| CN-BE01 | UC01 | Listar séries da competência | Alta | Planejamento |
| CN-BE02 | UC01 | Filtrar séries por status | Média | Planejamento |
| CN-BE03 | UC01 | Buscar série por código/nome | Média | Planejamento |
| CN-BE04 | UC01 | Listar séries sem acesso | Alta | Planejamento |
| CN-BE05 | UC02 | Criar série básica | Alta | Planejamento |
| CN-BE06 | UC02 | Criar série com código duplicado | Alta | Planejamento |
| CN-BE07 | UC02 | Criar série tipo DISTRITO | Média | Planejamento |
| CN-BE08 | UC02 | Criar série tipo INCORPORADO | Média | Planejamento |
| CN-BE09 | UC02 | Marcar série como padrão | Alta | Planejamento |
| CN-BE10 | UC02 | Validar campos obrigatórios | Alta | Planejamento |
| CN-BE11 | UC03 | Editar série existente | Alta | Planejamento |
| CN-BE12 | UC03 | Impedir edição de código | Alta | Planejamento |
| CN-BE13 | UC03 | Alterar série padrão | Média | Planejamento |
| CN-BE14 | UC03 | Editar série inexistente | Média | Planejamento |
| CN-BE15 | UC04 | Desativar série | Alta | Planejamento |
| CN-BE16 | UC04 | Desativar série com livros abertos | Alta | Planejamento |
| CN-BE17 | UC04 | Desativar única série ativa | Alta | Planejamento |
| CN-BE18 | UC04 | Ativar série inativa | Alta | Planejamento |
| CN-BE19 | UC05 | Transferir livros entre séries | Alta | Planejamento |
| CN-BE20 | UC05 | Transferir para série inativa | Alta | Planejamento |
| CN-BE21 | UC05 | Resolver conflito de numeração | Média | Planejamento |
| CN-BE22 | UC05 | Validar rastreabilidade | Alta | Planejamento |
| CN-BE23 | UC06 | Obter série padrão | Alta | Planejamento |
| CN-BE24 | UC06 | Obter série de trabalho do usuário | Média | Planejamento |

---

## CN-BE01: Listar Séries da Competência

### Objetivo
Validar que a API retorna todas as séries da competência selecionada com indicadores corretos.

### UC Relacionado
UC01 - Listar Séries

### Pré-condições
- Competência NOTAS existe com ID `comp-001`
- Competência possui 3 séries cadastradas:
  - SEDE (ativo, padrão, 5 livros)
  - DISTRITO (ativo, 2 livros)
  - ARQUIVO (inativo, 10 livros)
- Usuário autenticado com token válido

### Entrada
```http
GET /api/v1/competencias/comp-001/series
Authorization: Bearer {token}
```

### Processamento Esperado
1. Validar token de autenticação
2. Verificar permissão de acesso à competência
3. Buscar séries da competência no banco
4. Carregar estatísticas de cada série (total de livros, último ato)
5. Ordenar por código
6. Retornar lista completa

### Saída Esperada
**Status:** 200 OK

```json
{
  "success": true,
  "data": [
    {
      "id": "serie-001",
      "codigo": "SEDE",
      "nome": "Série Principal",
      "descricao": "Acervo principal do cartório",
      "tipo": "SEDE",
      "status": "ATIVO",
      "isPadrao": true,
      "cor": "#4CAF50",
      "responsavel": {
        "id": "user-001",
        "nome": "João Silva"
      },
      "estatisticas": {
        "totalLivros": 5,
        "livrosAbertos": 2,
        "ultimoAto": "2025-11-30T14:30:00Z"
      },
      "criadoEm": "2024-01-15T10:00:00Z",
      "atualizadoEm": "2025-11-30T14:30:00Z"
    },
    {
      "id": "serie-002",
      "codigo": "DISTRITO",
      "nome": "Distrito de Vila Nova",
      "descricao": "Acervo do distrito anexado",
      "tipo": "DISTRITO",
      "status": "ATIVO",
      "isPadrao": false,
      "cor": "#2196F3",
      "metadata": {
        "nomeDistrito": "Vila Nova",
        "dataAnexacao": "2010-05-20",
        "portaria": "Portaria 123/2010"
      },
      "estatisticas": {
        "totalLivros": 2,
        "livrosAbertos": 1,
        "ultimoAto": "2025-11-25T09:15:00Z"
      },
      "criadoEm": "2024-03-10T11:00:00Z",
      "atualizadoEm": "2025-11-25T09:15:00Z"
    },
    {
      "id": "serie-003",
      "codigo": "ARQUIVO",
      "nome": "Arquivo Histórico",
      "descricao": "Livros arquivados e findos",
      "tipo": "ARQUIVO",
      "status": "INATIVO",
      "isPadrao": false,
      "cor": "#9E9E9E",
      "estatisticas": {
        "totalLivros": 10,
        "livrosAbertos": 0,
        "ultimoAto": "2020-12-31T23:59:00Z"
      },
      "criadoEm": "2024-01-15T10:30:00Z",
      "atualizadoEm": "2024-12-31T10:00:00Z"
    }
  ],
  "metadata": {
    "total": 3,
    "ativas": 2,
    "inativas": 1,
    "seriePadrao": "serie-001"
  }
}
```

### Validações
- Status code deve ser 200
- Array `data` deve conter 3 elementos
- Primeira série deve ter `isPadrao: true`
- Séries ordenadas por código
- Estatísticas devem estar presentes
- Campos obrigatórios não nulos

### Regras de Negócio
- RN-005.1: Séries isoladas por competência

---

## CN-BE02: Filtrar Séries por Status

### Objetivo
Validar filtro de séries ativas/inativas.

### UC Relacionado
UC01 - Listar Séries

### Pré-condições
- Competência possui 2 séries ativas e 1 inativa
- Usuário autenticado

### Entrada
```http
GET /api/v1/competencias/comp-001/series?status=ATIVO
Authorization: Bearer {token}
```

### Saída Esperada
**Status:** 200 OK

```json
{
  "success": true,
  "data": [
    {
      "id": "serie-001",
      "codigo": "SEDE",
      "status": "ATIVO"
      // ... demais campos
    },
    {
      "id": "serie-002",
      "codigo": "DISTRITO",
      "status": "ATIVO"
      // ... demais campos
    }
  ],
  "metadata": {
    "total": 2,
    "filtro": "ATIVO"
  }
}
```

### Validações
- Retorna apenas séries com status ATIVO
- Séries inativas não aparecem no resultado

---

## CN-BE03: Buscar Série por Código/Nome

### Objetivo
Validar busca textual em séries.

### UC Relacionado
UC01 - Listar Séries

### Pré-condições
- Competência possui múltiplas séries
- Usuário autenticado

### Entrada
```http
GET /api/v1/competencias/comp-001/series?q=distrito
Authorization: Bearer {token}
```

### Saída Esperada
**Status:** 200 OK

```json
{
  "success": true,
  "data": [
    {
      "id": "serie-002",
      "codigo": "DISTRITO",
      "nome": "Distrito de Vila Nova"
      // ... demais campos
    }
  ],
  "metadata": {
    "total": 1,
    "query": "distrito"
  }
}
```

### Validações
- Busca case-insensitive
- Busca em código e nome
- Resultados ordenados por relevância

---

## CN-BE04: Listar Séries Sem Acesso

### Objetivo
Validar que usuário sem permissão não acessa séries.

### UC Relacionado
UC01 - Listar Séries

### Pré-condições
- Usuário autenticado mas sem acesso à competência
- Competência existe

### Entrada
```http
GET /api/v1/competencias/comp-002/series
Authorization: Bearer {token_sem_acesso}
```

### Saída Esperada
**Status:** 403 Forbidden

```json
{
  "success": false,
  "error": {
    "code": "FORBIDDEN",
    "message": "Acesso negado à competência",
    "details": "Usuário não possui permissão para acessar esta competência"
  }
}
```

### Validações
- Status code deve ser 403
- Mensagem de erro clara

---

## CN-BE05: Criar Série Básica

### Objetivo
Validar criação de série com dados básicos.

### UC Relacionado
UC02 - Criar Série

### Pré-condições
- Competência NOTAS existe
- Usuário com permissão de administrador
- Código "SEDE" não existe na competência

### Entrada
```http
POST /api/v1/competencias/comp-001/series
Authorization: Bearer {admin_token}
Content-Type: application/json

{
  "codigo": "SEDE",
  "nome": "Série Principal",
  "descricao": "Acervo principal do cartório",
  "tipo": "SEDE",
  "isPadrao": true,
  "cor": "#4CAF50",
  "responsavel": "user-001"
}
```

### Processamento Esperado
1. Validar token e permissões
2. Validar campos obrigatórios
3. Verificar unicidade do código na competência
4. Criar registro na tabela `series`
5. Se `isPadrao: true`, desmarcar série padrão anterior
6. Registrar log de auditoria
7. Retornar série criada

### Saída Esperada
**Status:** 201 Created

```json
{
  "success": true,
  "data": {
    "id": "serie-001",
    "codigo": "SEDE",
    "nome": "Série Principal",
    "descricao": "Acervo principal do cartório",
    "tipo": "SEDE",
    "status": "ATIVO",
    "isPadrao": true,
    "cor": "#4CAF50",
    "responsavel": {
      "id": "user-001",
      "nome": "João Silva"
    },
    "estatisticas": {
      "totalLivros": 0,
      "livrosAbertos": 0,
      "ultimoAto": null
    },
    "criadoEm": "2025-12-01T10:00:00Z",
    "atualizadoEm": "2025-12-01T10:00:00Z",
    "criadoPor": {
      "id": "user-001",
      "nome": "João Silva"
    }
  },
  "message": "Série criada com sucesso"
}
```

### Validações
- Status code deve ser 201
- Série criada com status ATIVO
- ID gerado automaticamente
- Timestamps preenchidos corretamente
- Log de auditoria registrado

### Regras de Negócio
- RN-005.1: Código único por competência
- RN-005.2: Apenas uma série padrão por competência

---

## CN-BE06: Criar Série com Código Duplicado

### Objetivo
Validar que sistema impede criação de série com código duplicado.

### UC Relacionado
UC02 - Criar Série

### Pré-condições
- Série com código "SEDE" já existe na competência
- Usuário com permissão de administrador

### Entrada
```http
POST /api/v1/competencias/comp-001/series
Authorization: Bearer {admin_token}
Content-Type: application/json

{
  "codigo": "SEDE",
  "nome": "Nova Série",
  "tipo": "SEDE"
}
```

### Saída Esperada
**Status:** 409 Conflict

```json
{
  "success": false,
  "error": {
    "code": "DUPLICATE_CODE",
    "message": "Código já utilizado nesta competência",
    "details": "Já existe uma série com o código 'SEDE' na competência NOTAS",
    "field": "codigo",
    "existingSerieId": "serie-001"
  }
}
```

### Validações
- Status code deve ser 409
- Série não deve ser criada
- Mensagem de erro específica

### Regras de Negócio
- RN-005.1: Código único por competência

---

## CN-BE07: Criar Série Tipo DISTRITO

### Objetivo
Validar criação de série com campos específicos de distrito.

### UC Relacionado
UC02 - Criar Série

### Pré-condições
- Competência existe
- Usuário administrador

### Entrada
```http
POST /api/v1/competencias/comp-001/series
Authorization: Bearer {admin_token}
Content-Type: application/json

{
  "codigo": "DIST-01",
  "nome": "Distrito de Vila Nova",
  "descricao": "Acervo do distrito anexado em 2010",
  "tipo": "DISTRITO",
  "isPadrao": false,
  "cor": "#2196F3",
  "metadata": {
    "nomeDistrito": "Vila Nova",
    "dataAnexacao": "2010-05-20",
    "portaria": "Portaria 123/2010 - CNJ"
  }
}
```

### Saída Esperada
**Status:** 201 Created

```json
{
  "success": true,
  "data": {
    "id": "serie-002",
    "codigo": "DIST-01",
    "nome": "Distrito de Vila Nova",
    "tipo": "DISTRITO",
    "metadata": {
      "nomeDistrito": "Vila Nova",
      "dataAnexacao": "2010-05-20",
      "portaria": "Portaria 123/2010 - CNJ"
    },
    "criadoEm": "2025-12-01T10:05:00Z"
  },
  "message": "Série tipo DISTRITO criada com sucesso"
}
```

### Validações
- Campos específicos do tipo DISTRITO armazenados em `metadata`
- Validação de `dataAnexacao` como data válida

---

## CN-BE08: Criar Série Tipo INCORPORADO

### Objetivo
Validar criação de série de acervo incorporado.

### UC Relacionado
UC02 - Criar Série

### Entrada
```http
POST /api/v1/competencias/comp-001/series
Authorization: Bearer {admin_token}
Content-Type: application/json

{
  "codigo": "INC-2OFICIO",
  "nome": "Incorporação 2º Ofício",
  "descricao": "Acervo incorporado do cartório extinto",
  "tipo": "INCORPORADO",
  "isPadrao": false,
  "metadata": {
    "cartorioOrigem": "2º Ofício de Notas",
    "cnsOrigem": "123456",
    "dataIncorporacao": "2022-08-15",
    "motivo": "Extinção do cartório por aposentadoria"
  }
}
```

### Saída Esperada
**Status:** 201 Created

### Validações
- Campos obrigatórios do tipo INCORPORADO validados
- `dataIncorporacao` e `cartorioOrigem` são obrigatórios

---

## CN-BE09: Marcar Série como Padrão

### Objetivo
Validar que ao marcar série como padrão, a anterior é desmarcada.

### UC Relacionado
UC02 - Criar Série

### Pré-condições
- Série "SEDE" existe e é padrão (`isPadrao: true`)
- Usuário administrador

### Entrada
```http
POST /api/v1/competencias/comp-001/series
Authorization: Bearer {admin_token}
Content-Type: application/json

{
  "codigo": "NOVA-SEDE",
  "nome": "Nova Sede Principal",
  "tipo": "SEDE",
  "isPadrao": true
}
```

### Processamento Esperado
1. Criar nova série
2. Buscar série padrão atual da competência
3. Atualizar série anterior: `isPadrao: false`
4. Marcar nova série: `isPadrao: true`
5. Registrar ambas alterações no log

### Saída Esperada
**Status:** 201 Created

```json
{
  "success": true,
  "data": {
    "id": "serie-004",
    "codigo": "NOVA-SEDE",
    "isPadrao": true
  },
  "message": "Série criada e marcada como padrão. Série anterior 'SEDE' foi desmarcada."
}
```

### Validações
- Nova série tem `isPadrao: true`
- Série anterior tem `isPadrao: false`
- Competência tem exatamente UMA série padrão

### Regras de Negócio
- RN-005.2: Apenas uma série padrão por competência

---

## CN-BE10: Validar Campos Obrigatórios

### Objetivo
Validar que API rejeita criação sem campos obrigatórios.

### UC Relacionado
UC02 - Criar Série

### Entrada
```http
POST /api/v1/competencias/comp-001/series
Authorization: Bearer {admin_token}
Content-Type: application/json

{
  "nome": "Série Sem Código"
}
```

### Saída Esperada
**Status:** 400 Bad Request

```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Dados inválidos",
    "validationErrors": [
      {
        "field": "codigo",
        "message": "Campo obrigatório",
        "constraint": "required"
      },
      {
        "field": "tipo",
        "message": "Campo obrigatório",
        "constraint": "required"
      }
    ]
  }
}
```

### Validações
- Status code 400
- Lista de erros de validação
- Campos específicos identificados

---

## CN-BE11: Editar Série Existente

### Objetivo
Validar atualização de dados da série.

### UC Relacionado
UC03 - Editar Série

### Pré-condições
- Série "SEDE" existe
- Usuário administrador

### Entrada
```http
PUT /api/v1/series/serie-001
Authorization: Bearer {admin_token}
Content-Type: application/json

{
  "nome": "Sede Principal - Atualizado",
  "descricao": "Nova descrição do acervo principal",
  "cor": "#FF5722",
  "responsavel": "user-002"
}
```

### Saída Esperada
**Status:** 200 OK

```json
{
  "success": true,
  "data": {
    "id": "serie-001",
    "codigo": "SEDE",
    "nome": "Sede Principal - Atualizado",
    "descricao": "Nova descrição do acervo principal",
    "cor": "#FF5722",
    "responsavel": {
      "id": "user-002",
      "nome": "Maria Santos"
    },
    "atualizadoEm": "2025-12-01T11:00:00Z",
    "atualizadoPor": {
      "id": "user-001",
      "nome": "João Silva"
    }
  },
  "message": "Série atualizada com sucesso"
}
```

### Validações
- Campos editáveis atualizados
- Campo `codigo` permanece inalterado
- Timestamp `atualizadoEm` atualizado
- Log de auditoria registrado

---

## CN-BE12: Impedir Edição de Código

### Objetivo
Validar que código da série não pode ser alterado.

### UC Relacionado
UC03 - Editar Série

### Pré-condições
- Série existe

### Entrada
```http
PUT /api/v1/series/serie-001
Authorization: Bearer {admin_token}
Content-Type: application/json

{
  "codigo": "NOVO-CODIGO",
  "nome": "Teste"
}
```

### Saída Esperada
**Status:** 400 Bad Request

```json
{
  "success": false,
  "error": {
    "code": "IMMUTABLE_FIELD",
    "message": "Campo 'codigo' não pode ser alterado",
    "field": "codigo"
  }
}
```

### Regras de Negócio
- RN-005.1: Código imutável após criação

---

## CN-BE13: Alterar Série Padrão

### Objetivo
Validar alteração da série padrão via edição.

### UC Relacionado
UC03 - Editar Série

### Pré-condições
- Série "SEDE" é padrão
- Série "DISTRITO" existe e não é padrão

### Entrada
```http
PUT /api/v1/series/serie-002
Authorization: Bearer {admin_token}
Content-Type: application/json

{
  "isPadrao": true
}
```

### Saída Esperada
**Status:** 200 OK

### Validações
- Série "DISTRITO" agora é padrão
- Série "SEDE" não é mais padrão
- Apenas uma série padrão na competência

---

## CN-BE14: Editar Série Inexistente

### Objetivo
Validar erro ao tentar editar série que não existe.

### UC Relacionado
UC03 - Editar Série

### Entrada
```http
PUT /api/v1/series/serie-999
Authorization: Bearer {admin_token}
Content-Type: application/json

{
  "nome": "Teste"
}
```

### Saída Esperada
**Status:** 404 Not Found

```json
{
  "success": false,
  "error": {
    "code": "NOT_FOUND",
    "message": "Série não encontrada",
    "resourceId": "serie-999"
  }
}
```

---

## CN-BE15: Desativar Série

### Objetivo
Validar desativação de série sem restrições.

### UC Relacionado
UC04 - Ativar/Desativar Série

### Pré-condições
- Série "ARQUIVO" existe e está ativa
- Série não possui livros abertos
- Existem outras séries ativas na competência

### Entrada
```http
PATCH /api/v1/series/serie-003/status
Authorization: Bearer {admin_token}
Content-Type: application/json

{
  "status": "INATIVO",
  "motivo": "Série arquivada temporariamente para manutenção"
}
```

### Saída Esperada
**Status:** 200 OK

```json
{
  "success": true,
  "data": {
    "id": "serie-003",
    "codigo": "ARQUIVO",
    "status": "INATIVO",
    "desativadoEm": "2025-12-01T12:00:00Z",
    "desativadoPor": {
      "id": "user-001",
      "nome": "João Silva"
    },
    "motivo": "Série arquivada temporariamente para manutenção"
  },
  "message": "Série desativada com sucesso"
}
```

### Validações
- Status alterado para INATIVO
- Motivo registrado
- Log de auditoria criado

---

## CN-BE16: Desativar Série com Livros Abertos

### Objetivo
Validar que série com livros abertos não pode ser desativada.

### UC Relacionado
UC04 - Ativar/Desativar Série

### Pré-condições
- Série "SEDE" possui 2 livros com status ABERTO

### Entrada
```http
PATCH /api/v1/series/serie-001/status
Authorization: Bearer {admin_token}
Content-Type: application/json

{
  "status": "INATIVO"
}
```

### Saída Esperada
**Status:** 409 Conflict

```json
{
  "success": false,
  "error": {
    "code": "HAS_OPEN_BOOKS",
    "message": "Série possui livros abertos e não pode ser desativada",
    "details": "A série possui 2 livro(s) com status ABERTO",
    "openBooks": [
      {
        "id": "livro-001",
        "numero": "001",
        "tipo": "Notas"
      },
      {
        "id": "livro-002",
        "numero": "002",
        "tipo": "Procurações"
      }
    ],
    "suggestedAction": "Encerre ou transfira os livros antes de desativar a série"
  }
}
```

### Validações
- Série permanece ativa
- Lista de livros abertos retornada
- Mensagem orientativa

---

## CN-BE17: Desativar Única Série Ativa

### Objetivo
Validar que última série ativa não pode ser desativada.

### UC Relacionado
UC04 - Ativar/Desativar Série

### Pré-condições
- Competência possui apenas 1 série ativa
- Demais séries estão inativas

### Entrada
```http
PATCH /api/v1/series/serie-001/status
Authorization: Bearer {admin_token}
Content-Type: application/json

{
  "status": "INATIVO"
}
```

### Saída Esperada
**Status:** 409 Conflict

```json
{
  "success": false,
  "error": {
    "code": "LAST_ACTIVE_SERIE",
    "message": "Competência deve ter ao menos uma série ativa",
    "details": "Esta é a única série ativa da competência NOTAS"
  }
}
```

### Regras de Negócio
- RN-005.3: Pelo menos uma série ativa por competência

---

## CN-BE18: Ativar Série Inativa

### Objetivo
Validar ativação de série desativada.

### UC Relacionado
UC04 - Ativar/Desativar Série

### Pré-condições
- Série "ARQUIVO" está inativa

### Entrada
```http
PATCH /api/v1/series/serie-003/status
Authorization: Bearer {admin_token}
Content-Type: application/json

{
  "status": "ATIVO"
}
```

### Saída Esperada
**Status:** 200 OK

```json
{
  "success": true,
  "data": {
    "id": "serie-003",
    "codigo": "ARQUIVO",
    "status": "ATIVO",
    "reativadoEm": "2025-12-01T13:00:00Z",
    "reativadoPor": {
      "id": "user-001",
      "nome": "João Silva"
    }
  },
  "message": "Série ativada com sucesso"
}
```

---

## CN-BE19: Transferir Livros Entre Séries

### Objetivo
Validar transferência de livros entre séries.

### UC Relacionado
UC05 - Transferir Livros entre Séries

### Pré-condições
- Série ORIGEM possui 5 livros
- Série DESTINO está ativa
- Usuário administrador

### Entrada
```http
POST /api/v1/series/transferencias
Authorization: Bearer {admin_token}
Content-Type: application/json

{
  "serieOrigem": "serie-001",
  "serieDestino": "serie-002",
  "livros": ["livro-001", "livro-002", "livro-003"],
  "motivo": "Reorganização do acervo",
  "opcoes": {
    "manterNumeracao": true,
    "notificarResponsavel": true
  },
  "observacoes": "Livros do antigo distrito transferidos para série principal"
}
```

### Processamento Esperado
1. Validar séries origem e destino
2. Verificar que destino está ativo
3. Validar que livros pertencem à origem
4. Verificar conflitos de numeração
5. Iniciar transação
6. Atualizar `serie_id` dos livros
7. Criar registros de histórico
8. Registrar auditoria
9. Commit da transação

### Saída Esperada
**Status:** 200 OK

```json
{
  "success": true,
  "data": {
    "id": "transf-001",
    "serieOrigem": {
      "id": "serie-001",
      "codigo": "SEDE",
      "nome": "Série Principal"
    },
    "serieDestino": {
      "id": "serie-002",
      "codigo": "DISTRITO",
      "nome": "Distrito de Vila Nova"
    },
    "livrosTransferidos": [
      {
        "id": "livro-001",
        "numero": "001",
        "tipo": "Notas"
      },
      {
        "id": "livro-002",
        "numero": "002",
        "tipo": "Notas"
      },
      {
        "id": "livro-003",
        "numero": "001",
        "tipo": "Procurações"
      }
    ],
    "totalTransferido": 3,
    "motivo": "Reorganização do acervo",
    "realizadoEm": "2025-12-01T14:00:00Z",
    "realizadoPor": {
      "id": "user-001",
      "nome": "João Silva"
    }
  },
  "message": "3 livro(s) transferido(s) com sucesso"
}
```

### Validações
- Livros agora pertencem à série destino
- Histórico de transferência criado
- Auditoria completa registrada
- Numeração mantida ou ajustada conforme opção

### Regras de Negócio
- RN-005.4: Transferências devem manter rastreabilidade

---

## CN-BE20: Transferir para Série Inativa

### Objetivo
Validar que transferência para série inativa é bloqueada.

### UC Relacionado
UC05 - Transferir Livros entre Séries

### Pré-condições
- Série destino está inativa

### Entrada
```http
POST /api/v1/series/transferencias
Authorization: Bearer {admin_token}
Content-Type: application/json

{
  "serieOrigem": "serie-001",
  "serieDestino": "serie-003",
  "livros": ["livro-001"],
  "motivo": "Teste"
}
```

### Saída Esperada
**Status:** 409 Conflict

```json
{
  "success": false,
  "error": {
    "code": "INACTIVE_DESTINATION",
    "message": "Série de destino está inativa",
    "details": "Não é possível transferir livros para série inativa 'ARQUIVO'"
  }
}
```

---

## CN-BE21: Resolver Conflito de Numeração

### Objetivo
Validar tratamento de conflito quando livro com mesmo número já existe no destino.

### UC Relacionado
UC05 - Transferir Livros entre Séries

### Pré-condições
- Série destino já possui Livro de Notas 001
- Tentativa de transferir Livro de Notas 001 da origem

### Entrada
```http
POST /api/v1/series/transferencias
Authorization: Bearer {admin_token}
Content-Type: application/json

{
  "serieOrigem": "serie-001",
  "serieDestino": "serie-002",
  "livros": ["livro-001"],
  "motivo": "Teste",
  "opcoes": {
    "manterNumeracao": true
  }
}
```

### Saída Esperada
**Status:** 409 Conflict

```json
{
  "success": false,
  "error": {
    "code": "NUMBERING_CONFLICT",
    "message": "Conflito de numeração detectado",
    "details": "A série de destino já possui um Livro de Notas com número 001",
    "conflitos": [
      {
        "livroOrigem": "livro-001",
        "numeroOrigem": "001",
        "tipoLivro": "Notas",
        "livroConflitante": "livro-050",
        "sugestoes": [
          "Renumerar automaticamente para 005",
          "Adicionar prefixo 'DIST-001'",
          "Cancelar transferência"
        ]
      }
    ]
  }
}
```

### Validações
- Transferência não realizada
- Conflitos listados claramente
- Sugestões de resolução fornecidas

---

## CN-BE22: Validar Rastreabilidade

### Objetivo
Validar que histórico completo de transferência é mantido.

### UC Relacionado
UC05 - Transferir Livros entre Séries

### Pré-condições
- Transferência foi realizada

### Entrada
```http
GET /api/v1/livros/livro-001/historico
Authorization: Bearer {admin_token}
```

### Saída Esperada
**Status:** 200 OK

```json
{
  "success": true,
  "data": {
    "livro": {
      "id": "livro-001",
      "numero": "001",
      "tipo": "Notas",
      "serieAtual": "serie-002"
    },
    "historico": [
      {
        "tipo": "TRANSFERENCIA",
        "dataHora": "2025-12-01T14:00:00Z",
        "serieOrigem": {
          "id": "serie-001",
          "codigo": "SEDE"
        },
        "serieDestino": {
          "id": "serie-002",
          "codigo": "DISTRITO"
        },
        "motivo": "Reorganização do acervo",
        "realizadoPor": {
          "id": "user-001",
          "nome": "João Silva"
        }
      },
      {
        "tipo": "CRIACAO",
        "dataHora": "2024-01-15T10:00:00Z",
        "serie": {
          "id": "serie-001",
          "codigo": "SEDE"
        },
        "criadoPor": {
          "id": "user-001",
          "nome": "João Silva"
        }
      }
    ]
  }
}
```

### Validações
- Histórico completo de movimentações
- Rastreabilidade total
- Dados de auditoria preservados

### Regras de Negócio
- RN-005.4: Transferências devem manter rastreabilidade

---

## CN-BE23: Obter Série Padrão

### Objetivo
Validar endpoint para obter série padrão da competência.

### UC Relacionado
UC06 - Selecionar Série de Trabalho

### Pré-condições
- Competência possui série padrão definida

### Entrada
```http
GET /api/v1/competencias/comp-001/series/padrao
Authorization: Bearer {token}
```

### Saída Esperada
**Status:** 200 OK

```json
{
  "success": true,
  "data": {
    "id": "serie-001",
    "codigo": "SEDE",
    "nome": "Série Principal",
    "isPadrao": true,
    "status": "ATIVO"
  }
}
```

### Validações
- Retorna a série marcada como padrão
- Erro se não houver série padrão

---

## CN-BE24: Obter Série de Trabalho do Usuário

### Objetivo
Validar preferência de série salva por usuário.

### UC Relacionado
UC06 - Selecionar Série de Trabalho

### Pré-condições
- Usuário definiu preferência de série

### Entrada
```http
GET /api/v1/usuarios/me/preferencias/serie
Authorization: Bearer {token}
```

### Saída Esperada
**Status:** 200 OK

```json
{
  "success": true,
  "data": {
    "seriePreferida": {
      "id": "serie-002",
      "codigo": "DISTRITO",
      "nome": "Distrito de Vila Nova"
    },
    "lembrarEscolha": true,
    "definidoEm": "2025-11-20T10:00:00Z"
  }
}
```

---

## Matriz de Cobertura

| UC | Cenários | Cobertura |
|----|----------|-----------|
| UC01 | CN-BE01 a CN-BE04 | 100% |
| UC02 | CN-BE05 a CN-BE10 | 100% |
| UC03 | CN-BE11 a CN-BE14 | 100% |
| UC04 | CN-BE15 a CN-BE18 | 100% |
| UC05 | CN-BE19 a CN-BE22 | 100% |
| UC06 | CN-BE23 a CN-BE24 | 100% |

---

## Requisitos Não Funcionais

### Performance
- Listagem de séries: < 200ms
- Criação de série: < 500ms
- Transferência de livros: < 2s para até 100 livros

### Segurança
- Autenticação JWT obrigatória
- Validação de permissões por competência
- Auditoria completa de operações

### Confiabilidade
- Transferências devem usar transações ACID
- Rollback automático em caso de erro
- Integridade referencial garantida

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Testing | Versão inicial |
