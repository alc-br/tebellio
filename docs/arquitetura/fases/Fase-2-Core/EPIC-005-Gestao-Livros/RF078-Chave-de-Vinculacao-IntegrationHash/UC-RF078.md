# Casos de Uso - RF078

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF078 - Chave de Vinculacao (IntegrationHash)
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Definir IntegrationHash | Sistema/ERP define chave de vinculacao |
| UC02 | Buscar por IntegrationHash | Sistema localiza livro pela chave externa |
| UC03 | Validar Unicidade de Hash | Sistema garante hash unico por tenant |
| UC04 | Sincronizar com ERP | Sistema usa hash para sincronismo |

---

## UC01 - Definir IntegrationHash

### Descricao
Sistema ou ERP externo define chave de vinculacao para sincronismo entre sistemas.

### Atores
- Sistema Externo (ERP)
- Administrador do Cartorio

### Pre-condicoes
- Livro existe ou esta sendo criado
- Hash e UUID valido

### Fluxo Principal - Via API

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | ERP envia requisicao de criacao de livro | - |
| 2 | - | Recebe integration_hash no payload |
| 3 | - | Valida formato UUID |
| 4 | - | Valida unicidade no tenant |
| 5 | - | Associa hash ao livro |
| 6 | - | Retorna confirmacao |

### Fluxo Principal - Via Interface

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Admin abre formulario do livro | - |
| 2 | - | Exibe campo IntegrationHash (opcional) |
| 3 | Admin informa hash externo | - |
| 4 | Admin salva livro | - |
| 5 | - | Valida e associa hash |

### Formato do Hash

| Requisito | Descricao |
|-----------|-----------|
| Tipo | UUID v4 |
| Formato | xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx |
| Origem | Gerado pelo ERP |
| Unicidade | Unico por tenant |

### Exemplo de Payload API

```json
{
  "tipo_livro_id": "uuid-tipo",
  "serie_id": "uuid-serie",
  "numero": "001",
  "integration_hash": "550e8400-e29b-41d4-a716-446655440000"
}
```

### Fluxos Alternativos

**FA01 - Gerar Hash Automatico**
- **Condicao:** Admin solicita geracao automatica
- **Acao:** Sistema gera UUID e preenche

**FA02 - Atualizar Hash**
- **Condicao:** Livro existente sem hash
- **Acao:** Admin pode adicionar hash posteriormente

### Excecoes

**EX01 - Hash Invalido**
- **Condicao:** Hash nao e UUID valido
- **Acao:** Sistema rejeita "Formato de hash invalido"

**EX02 - Hash Duplicado**
- **Condicao:** Hash ja existe no tenant
- **Acao:** Sistema rejeita "Hash ja utilizado"

### Pos-condicoes
- Hash associado ao livro
- Disponivel para consultas externas

### Regras de Negocio Aplicaveis
- RN-078.1: Hash opcional
- RN-078.2: Formato UUID

---

## UC02 - Buscar por IntegrationHash

### Descricao
Sistema localiza livro utilizando a chave de integracao externa.

### Atores
- Sistema Externo (ERP)
- Sistema (interno)

### Pre-condicoes
- Hash foi definido para o livro
- Requisicao autenticada

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | ERP envia busca por hash | - |
| 2 | - | Recebe integration_hash |
| 3 | - | Busca no indice por tenant |
| 4 | - | Localiza livro |
| 5 | - | Retorna dados do livro |

### Endpoint de Busca

```
GET /api/v1/livros/by-hash/{integration_hash}

Resposta:
{
  "id": "uuid-interno",
  "numero": "001",
  "tipo": "Livro A",
  "serie": "SEDE",
  "status": "ABERTO",
  "integration_hash": "550e8400-e29b-41d4-a716-446655440000"
}
```

### Indice de Busca

| Campo | Tipo | Indice |
|-------|------|--------|
| integration_hash | UUID | UNIQUE per tenant |
| tenant_id + integration_hash | Composto | PRIMARY |

### Fluxos Alternativos

**FA01 - Busca com Criacao**
- **Condicao:** Hash nao encontrado, flag create=true
- **Acao:** Sistema cria livro com o hash

### Excecoes

**EX01 - Hash Nao Encontrado**
- **Condicao:** Nenhum livro com o hash
- **Acao:** Sistema retorna 404

**EX02 - Hash Invalido**
- **Condicao:** Hash mal formatado
- **Acao:** Sistema retorna 400

### Pos-condicoes
- Livro localizado ou erro retornado

### Regras de Negocio Aplicaveis
- RN-078.3: Busca indexada

---

## UC03 - Validar Unicidade de Hash

### Descricao
Sistema garante que o IntegrationHash e unico dentro do tenant.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Hash sendo definido ou atualizado

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Recebe hash para validacao |
| 2 | - | Busca hash no tenant |
| 3 | - | Hash nao existe: permite |
| 4 | - | Hash existe: bloqueia |

### Constraint de Unicidade

```sql
ALTER TABLE livros
ADD CONSTRAINT uq_livro_integration_hash
UNIQUE (tenant_id, integration_hash);
```

### Validacao em Camadas

| Camada | Validacao |
|--------|-----------|
| API | Formato UUID |
| Service | Unicidade por tenant |
| Database | Constraint UNIQUE |

### Fluxos Alternativos

**FA01 - Hash Proprio**
- **Condicao:** Hash pertence ao proprio livro sendo editado
- **Acao:** Sistema permite (nao e duplicata)

### Excecoes

**EX01 - Violacao de Constraint**
- **Condicao:** Insert/Update viola unicidade
- **Acao:** Sistema retorna erro claro

### Pos-condicoes
- Unicidade garantida

### Regras de Negocio Aplicaveis
- RN-078.4: Unicidade por tenant

---

## UC04 - Sincronizar com ERP

### Descricao
Sistema utiliza IntegrationHash para manter sincronismo com ERP externo.

### Atores
- Sistema GED
- Sistema ERP
- Job de Sincronizacao

### Pre-condicoes
- Integracao configurada
- Hashes definidos em ambos sistemas

### Fluxo Principal - Sincronizacao de Saida

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Evento no GED (novo ato, etc) |
| 2 | - | Identifica integration_hash do livro |
| 3 | - | Envia webhook para ERP |
| 4 | - | Inclui hash no payload |
| 5 | ERP recebe e localiza registro | - |
| 6 | ERP atualiza dados | - |

### Fluxo Principal - Sincronizacao de Entrada

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | ERP envia atualizacao | - |
| 2 | - | Recebe requisicao com hash |
| 3 | - | Localiza livro pelo hash |
| 4 | - | Aplica atualizacao |
| 5 | - | Confirma sincronismo |

### Payload de Webhook

```json
{
  "event": "ato.created",
  "timestamp": "2025-11-30T14:00:00Z",
  "livro": {
    "integration_hash": "550e8400-e29b-41d4-a716-446655440000",
    "id": "uuid-interno"
  },
  "ato": {
    "numero": "001",
    "tipo": "Nascimento"
  }
}
```

### Mapeamento de Entidades

```
ERP                         GED
------------------------    ------------------------
livro_externo_uuid    <-->  integration_hash
id_interno_erp              id (GED)
```

### Fluxos Alternativos

**FA01 - Sincronizacao em Lote**
- **Condicao:** Job de sincronizacao periodica
- **Acao:** Sistema sincroniza multiplos registros

**FA02 - Conflito de Dados**
- **Condicao:** Dados divergentes
- **Acao:** Sistema aplica regra de resolucao configurada

### Excecoes

**EX01 - Hash Nao Encontrado no Destino**
- **Condicao:** ERP/GED nao tem o registro
- **Acao:** Sistema registra erro, tenta criar

**EX02 - Erro de Comunicacao**
- **Condicao:** Falha no webhook/API
- **Acao:** Sistema enfileira para retry

### Pos-condicoes
- Dados sincronizados
- Log de sincronismo atualizado

### Regras de Negocio Aplicaveis
- RN-078.3: Hash como chave de sincronismo

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-078.1, RN-078.2 | RF061 | CN01-CN12 |
| UC02 | RN-078.3 | UC01 | CN13-CN20 |
| UC03 | RN-078.4 | - | CN21-CN28 |
| UC04 | RN-078.3 | UC01, UC02 | CN29-CN40 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
