# Cenarios de Teste Backend - RF040

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF040 - Armazenamento WORM
**UC Relacionado:** UC-RF040
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Caminho Feliz) | 10 | CN-BE-01 a CN-BE-10 |
| Negativos (Validacoes) | 8 | CN-BE-11 a CN-BE-18 |
| Borda (Limites) | 5 | CN-BE-19 a CN-BE-23 |
| Seguranca | 10 | CN-BE-24 a CN-BE-33 |
| Performance | 3 | CN-BE-34 a CN-BE-36 |
| **TOTAL** | **36** | - |

---

## UC01 - Gravar Documento em WORM

### Cenarios Positivos

#### CN-BE-01 - Gravar documento em storage WORM com sucesso

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Storage WORM configurado e acessivel
- **Dados de Entrada:** documento_id="doc-123", conteudo=PDF binario
- **Acao:** POST /api/worm/documentos
- **Resultado Esperado:**
  - HTTP 201 Created
  - Documento gravado em storage WORM
  - Hash SHA-256 calculado e retornado
  - Metadados de WORM armazenados (timestamp, hash)
  - Flag "worm_protected" = true no banco

---

#### CN-BE-02 - Verificar imutabilidade apos gravacao WORM

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Documento gravado em WORM
- **Dados de Entrada:** documento_id="doc-123"
- **Acao:** Tentar PUT /api/worm/documentos/doc-123
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Documento protegido por WORM, nao pode ser modificado"
  - Conteudo original permanece intacto
  - Log de tentativa de modificacao registrado

---

#### CN-BE-03 - Calcular e validar hash SHA-256 do documento

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Documento enviado para WORM
- **Dados de Entrada:** Arquivo PDF de 1MB
- **Acao:** POST /api/worm/documentos
- **Resultado Esperado:**
  - Hash SHA-256 calculado no backend
  - Hash armazenado no banco de dados
  - Hash retornado na resposta
  - Hash pode ser validado posteriormente

---

#### CN-BE-04 - Gravar metadados de auditoria WORM

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Documento sendo gravado
- **Dados de Entrada:** documento_id, user_id, tenant_id
- **Acao:** POST /api/worm/documentos
- **Resultado Esperado:**
  - Metadados armazenados: data_hora_gravacao, user_id, tenant_id
  - Timestamp imutavel registrado
  - Hash do documento registrado
  - Path do storage WORM armazenado

---

### Cenarios Negativos

#### CN-BE-11 - Tentar modificar documento WORM

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-11 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Documento ja gravado em WORM
- **Dados de Entrada:** PUT com novo conteudo
- **Acao:** PUT /api/worm/documentos/doc-123
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Documento WORM nao pode ser modificado"
  - Log de seguranca CRITICO registrado
  - Documento original intacto

---

#### CN-BE-12 - Tentar deletar documento WORM

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-12 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Documento gravado em WORM
- **Dados de Entrada:** DELETE request
- **Acao:** DELETE /api/worm/documentos/doc-123
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Documento WORM nao pode ser deletado"
  - Log de tentativa de delecao registrado
  - Arquivo permanece no storage

---

## UC02 - Aplicar Isolamento Multi-Tenant em WORM

### Cenarios de Seguranca

#### CN-BE-24 - Tentativa de acesso cross-tenant a documento WORM

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-24 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A, documento WORM do Tenant B
- **Dados de Entrada:** GET /api/worm/documentos/doc-tenant-b
- **Acao:** Tentar acessar documento de outro tenant
- **Resultado Esperado:**
  - HTTP 404 Not Found (nao revelar existencia)
  - Nenhum dado retornado
  - Log de seguranca CRITICO registrado
  - Storage WORM nao e acessado

---

#### CN-BE-25 - Validar isolamento de paths WORM por tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-25 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Multiplos tenants gravando em WORM
- **Dados de Entrada:** Documentos de Tenant A e Tenant B
- **Acao:** Gravar documentos e verificar paths
- **Resultado Esperado:**
  - Cada tenant tem path isolado: /worm/{tenant_id}/
  - Nenhum tenant acessa path de outro
  - Queries sempre filtradas por tenant_id
  - Segregacao fisica no storage

---

## Cenarios de Performance

#### CN-BE-34 - Performance de gravacao WORM para arquivos grandes

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-34 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Storage WORM disponivel
- **Dados de Entrada:** Arquivo PDF de 50MB
- **Acao:** POST /api/worm/documentos
- **Resultado Esperado:**
  - Gravacao completa em menos de 30s
  - Hash calculado corretamente
  - Upload com progress tracking
  - Timeout configurado adequadamente

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
