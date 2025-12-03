# Cenarios de Teste Backend - RF062

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF062 - Termo de Abertura
**UC Relacionado:** UC-RF062
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Caminho Feliz) | 12 | CN-BE-01 a CN-BE-12 |
| Negativos (Validacoes) | 10 | CN-BE-13 a CN-BE-22 |
| Borda (Limites) | 5 | CN-BE-23 a CN-BE-27 |
| Seguranca | 8 | CN-BE-28 a CN-BE-35 |
| Performance | 3 | CN-BE-36 a CN-BE-38 |
| **TOTAL** | **38** | - |

---

## UC01 - Gerar Termo de Abertura

### Cenarios Positivos

#### CN-BE-01 - Gerar termo automaticamente ao criar livro

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Modelo de termo configurado para a competencia, livro criado
- **Dados de Entrada:** POST /api/livros, body com dados do livro
- **Acao:** Criar livro e verificar geracao automatica do termo
- **Resultado Esperado:**
  - Livro criado com HTTP 201
  - Termo gerado automaticamente
  - Termo vinculado como pagina 0 do livro
  - Status termo = "PENDENTE_ASSINATURA"
  - PDF do termo criado no storage
  - Variaveis substituidas corretamente

---

#### CN-BE-02 - Gerar PDF do termo com variaveis substituidas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro criado, modelo com variaveis
- **Dados de Entrada:** Dados do livro e tenant
- **Acao:** GET /api/livros/{id}/termo
- **Resultado Esperado:**
  - HTTP 200 OK
  - PDF gerado com variaveis substituidas:
    - {{NUMERO_LIVRO}} = numero do livro
    - {{TIPO_LIVRO}} = tipo do livro
    - {{DATA_ABERTURA}} = data por extenso
    - {{CARTORIO_NOME}} = nome do tenant
    - {{RESPONSAVEL}} = nome do usuario
  - Content-Type: application/pdf
  - PDF valido e legivel

---

#### CN-BE-03 - Buscar termo de um livro

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Termo gerado para o livro
- **Dados de Entrada:** GET /api/livros/{id}/termo
- **Acao:** Buscar termo do livro
- **Resultado Esperado:**
  - HTTP 200 OK
  - JSON com metadados do termo
  - URL para download do PDF
  - Status da assinatura (PENDENTE/ASSINADO)
  - Dados do assinante (se assinado)

---

#### CN-BE-04 - Assinar termo digitalmente com certificado A1

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Critica |

- **Pre-condicao:** Termo gerado, certificado A1 valido, usuario com permissao
- **Dados de Entrada:** POST /api/livros/{id}/termo/assinar, certificado PFX, PIN
- **Acao:** Assinar termo digitalmente
- **Resultado Esperado:**
  - HTTP 200 OK
  - Assinatura aplicada no PDF
  - Status termo = "ASSINADO"
  - Metadados da assinatura gravados:
    - Nome do signatario
    - Data/hora da assinatura
    - Dados do certificado
    - Hash do documento
  - Log de auditoria registrado

---

#### CN-BE-05 - Assinar termo digitalmente com certificado A3

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Critica |

- **Pre-condicao:** Termo gerado, certificado A3 (token/smartcard), usuario com permissao
- **Dados de Entrada:** POST /api/livros/{id}/termo/assinar, token conectado, PIN
- **Acao:** Assinar termo com certificado A3
- **Resultado Esperado:**
  - HTTP 200 OK
  - Assinatura aplicada via token
  - Certificado lido do hardware
  - Assinatura ICP-Brasil valida
  - Termo marcado como assinado

---

#### CN-BE-06 - Validar assinatura digital do termo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Termo assinado digitalmente
- **Dados de Entrada:** GET /api/livros/{id}/termo/validar-assinatura
- **Acao:** Validar assinatura digital
- **Resultado Esperado:**
  - HTTP 200 OK
  - Assinatura valida: true
  - Dados do certificado:
    - Nome do titular
    - Validade do certificado
    - Emissor (AC)
    - Cadeia de certificacao valida
  - Verificacao CRL/OCSP: certificado nao revogado
  - Integridade do documento: hash valido

---

#### CN-BE-07 - Reimprimir termo (gerar nova via)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** Termo assinado
- **Dados de Entrada:** GET /api/livros/{id}/termo/download
- **Acao:** Download do PDF do termo
- **Resultado Esperado:**
  - HTTP 200 OK
  - Content-Type: application/pdf
  - Content-Disposition: attachment
  - PDF com assinatura digital preservada
  - Log de impressao/download registrado

---

#### CN-BE-08 - Listar termos pendentes de assinatura

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 - FA01 |
| **Prioridade** | Media |

- **Pre-condicao:** Varios livros com termos pendentes
- **Dados de Entrada:** GET /api/termos?status=PENDENTE_ASSINATURA
- **Acao:** Listar termos pendentes
- **Resultado Esperado:**
  - HTTP 200 OK
  - Lista com termos filtrados por status
  - Isolamento por tenant aplicado
  - Paginacao funcional
  - Cada item com:
    - ID do livro
    - Numero do livro
    - Data de criacao do termo
    - Link para assinar

---

#### CN-BE-09 - Assinar multiplos termos em lote

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 - FA01 |
| **Prioridade** | Media |

- **Pre-condicao:** Multiplos termos pendentes, certificado valido
- **Dados de Entrada:** POST /api/termos/assinar-lote, array de IDs, certificado
- **Acao:** Assinar varios termos de uma vez
- **Resultado Esperado:**
  - HTTP 200 OK
  - Todos os termos assinados
  - Resposta com status individual de cada assinatura
  - Log de auditoria para cada assinatura
  - Transacao atomica (tudo ou nada, ou rollback parcial)

---

#### CN-BE-10 - Gerar termo com QR Code para validacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01, UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** Termo assinado
- **Dados de Entrada:** GET /api/livros/{id}/termo?incluir_qrcode=true
- **Acao:** Gerar termo com QR Code
- **Resultado Esperado:**
  - HTTP 200 OK
  - PDF com QR Code no rodape
  - QR Code aponta para URL de validacao publica
  - URL: https://sistema.com/validar-termo/{hash}
  - Hash unico do documento incluido

---

#### CN-BE-11 - Buscar historico de assinaturas do termo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-11 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Termo com historico de tentativas de assinatura
- **Dados de Entrada:** GET /api/livros/{id}/termo/historico
- **Acao:** Buscar historico
- **Resultado Esperado:**
  - HTTP 200 OK
  - Lista cronologica de eventos:
    - Geracao do termo
    - Tentativas de assinatura (sucesso/falha)
    - Reimpress oes
    - Validacoes
  - Cada evento com timestamp e usuario

---

#### CN-BE-12 - Gerar termo com delegacao de assinatura

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-12 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 - FA02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Delegacao configurada, substituto autorizado
- **Dados de Entrada:** POST /api/livros/{id}/termo/assinar, certificado do substituto, ID da delegacao
- **Acao:** Assinar com delegacao
- **Resultado Esperado:**
  - HTTP 200 OK
  - Assinatura do substituto aplicada
  - Referencia a delegacao no termo
  - Texto adicional: "Assinado por [Substituto] em nome de [Titular]"
  - Log de auditoria com informacao de delegacao

---

### Cenarios Negativos

#### CN-BE-13 - Tentar gerar termo sem modelo configurado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-13 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Competencia sem modelo de termo
- **Dados de Entrada:** POST /api/livros (criar livro)
- **Acao:** Tentar criar livro sem modelo
- **Resultado Esperado:**
  - HTTP 201 (livro criado)
  - Termo NAO gerado automaticamente
  - Campo "termo" = null na resposta
  - Alerta retornado: "Modelo de termo nao configurado para esta competencia"
  - Usuario pode configurar modelo posteriormente

---

#### CN-BE-14 - Tentar assinar termo ja assinado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-14 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Termo ja assinado
- **Dados de Entrada:** POST /api/livros/{id}/termo/assinar
- **Acao:** Tentar assinar novamente
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Termo ja foi assinado"
  - Assinatura existente preservada
  - Nenhuma alteracao no documento

---

#### CN-BE-15 - Assinar com certificado expirado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-15 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Certificado digital expirado
- **Dados de Entrada:** POST /api/livros/{id}/termo/assinar, certificado expirado
- **Acao:** Tentar assinar com certificado invalido
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Certificado digital expirado"
  - Detalhes: data de validade do certificado
  - Termo permanece pendente
  - Log de tentativa registrado

---

#### CN-BE-16 - Assinar com certificado revogado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-16 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Certificado revogado (verificacao CRL/OCSP)
- **Dados de Entrada:** POST /api/livros/{id}/termo/assinar, certificado revogado
- **Acao:** Tentar assinar
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Certificado revogado pela AC"
  - Assinatura bloqueada
  - Termo permanece pendente

---

#### CN-BE-17 - Assinar sem permissao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-17 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario sem role "ASSINAR_TERMO"
- **Dados de Entrada:** POST /api/livros/{id}/termo/assinar
- **Acao:** Tentar assinar sem permissao
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem: "Usuario sem permissao para assinar termos"
  - Termo permanece pendente

---

#### CN-BE-18 - PIN do certificado incorreto

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-18 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 - EX02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Certificado valido, PIN errado
- **Dados de Entrada:** POST /api/livros/{id}/termo/assinar, PIN incorreto
- **Acao:** Tentar assinar com PIN errado
- **Resultado Esperado:**
  - HTTP 401 Unauthorized
  - Mensagem: "PIN do certificado incorreto"
  - Contador de tentativas incrementado
  - Apos 3 tentativas: certificado bloqueado temporariamente

---

#### CN-BE-19 - Tentar acessar termo de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-19 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A, livro do Tenant B
- **Dados de Entrada:** GET /api/livros/{id-tenant-b}/termo
- **Acao:** Tentar acessar termo cross-tenant
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Mensagem: "Recurso nao encontrado"
  - Nenhum dado do Tenant B exposto
  - Log de seguranca CRITICO registrado

---

#### CN-BE-20 - Falha na geracao do PDF

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-20 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Erro no servico de geracao de PDF
- **Dados de Entrada:** POST /api/livros (criar livro)
- **Acao:** Simular erro na geracao do PDF
- **Resultado Esperado:**
  - HTTP 201 (livro criado)
  - Termo marcado como "ERRO_GERACAO"
  - Mensagem de erro retornada
  - Job de retry agendado
  - Admin notificado do erro

---

#### CN-BE-21 - Tentar baixar termo nao assinado (se houver restricao)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-21 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Termo pendente, configuracao requer assinatura para download
- **Dados de Entrada:** GET /api/livros/{id}/termo/download
- **Acao:** Tentar baixar termo nao assinado
- **Resultado Esperado:**
  - HTTP 400 Bad Request (ou 200 se permitir download)
  - Mensagem: "Termo ainda nao foi assinado"
  - Orientacao: assinar antes de baixar
  - (Ou: download permitido com marca d'agua "NAO ASSINADO")

---

#### CN-BE-22 - Validar assinatura de termo adulterado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-22 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Critica |

- **Pre-condicao:** Termo assinado, PDF modificado apos assinatura
- **Dados de Entrada:** GET /api/livros/{id}/termo/validar-assinatura
- **Acao:** Validar assinatura de documento adulterado
- **Resultado Esperado:**
  - HTTP 200 OK
  - Assinatura valida: false
  - Mensagem: "Documento foi modificado apos a assinatura"
  - Hash do documento nao confere
  - Alerta de seguranca registrado

---

## Cenarios de Borda

#### CN-BE-23 - Gerar termo com variaveis faltantes

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-23 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro sem campo "serie" preenchido, modelo tem {{SERIE}}
- **Dados de Entrada:** Gerar termo com dados incompletos
- **Acao:** Gerar termo
- **Resultado Esperado:**
  - Termo gerado com valor default ou vazio
  - Variavel nao substituida = "[NAO INFORMADO]"
  - Warning no log
  - Termo gerado mesmo assim

---

#### CN-BE-24 - Gerar termo para livro encerrado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-24 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Livro com status ENCERRADO
- **Dados de Entrada:** POST /api/livros/{id}/termo/regerar
- **Acao:** Tentar regerar termo
- **Resultado Esperado:**
  - HTTP 400 Bad Request (se nao permitir)
  - Ou HTTP 200 com warning (se permitir)
  - Mensagem: "Livro ja encerrado, termo nao pode ser alterado"

---

#### CN-BE-25 - Assinar termo com certificado prestes a expirar

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-25 |
| **Categoria** | Borda |
| **UC Relacionado** | UC04 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Certificado valido mas expira em < 30 dias
- **Dados de Entrada:** POST /api/livros/{id}/termo/assinar
- **Acao:** Assinar com certificado proximo do vencimento
- **Resultado Esperado:**
  - HTTP 200 OK
  - Assinatura realizada
  - Warning retornado: "Certificado expira em X dias"
  - Notificacao ao usuario para renovar

---

#### CN-BE-26 - Gerar termo com caracteres especiais no nome

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-26 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Cartorio com acentos, cedilha: "1º Ofício de Taubaté"
- **Dados de Entrada:** Gerar termo
- **Acao:** Verificar encoding
- **Resultado Esperado:**
  - PDF gerado corretamente
  - Caracteres especiais renderizados sem erro
  - UTF-8 preservado
  - Acentos e cedilha visiveis

---

#### CN-BE-27 - Termo muito grande (livro com 5000 folhas)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-27 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Livro com total_folhas = 5000
- **Dados de Entrada:** Gerar termo
- **Acao:** Gerar PDF com numero grande por extenso
- **Resultado Esperado:**
  - Termo gerado
  - "cinco mil folhas" escrito corretamente por extenso
  - PDF nao quebrado

---

## Cenarios de Seguranca

#### CN-BE-28 - Isolamento multi-tenant na geracao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-28 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A, modelo do Tenant B
- **Dados de Entrada:** Gerar termo
- **Acao:** Verificar isolamento
- **Resultado Esperado:**
  - Termo usa APENAS modelo do Tenant A
  - Variaveis do Tenant A substituidas
  - Nenhum dado do Tenant B vazado
  - tenant_id aplicado corretamente

---

#### CN-BE-29 - Validar permissoes de download

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-29 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario sem role "VISUALIZAR_TERMO"
- **Dados de Entrada:** GET /api/livros/{id}/termo/download
- **Acao:** Tentar download sem permissao
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem: "Sem permissao para visualizar termo"

---

#### CN-BE-30 - Proteger endpoint de validacao contra scraping

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-30 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |

- **Pre-condicao:** Endpoint publico de validacao
- **Dados de Entrada:** 100+ requisicoes em 1 minuto do mesmo IP
- **Acao:** Validar rate limit
- **Resultado Esperado:**
  - Primeiras 10 requisicoes: HTTP 200
  - Apos limite: HTTP 429 Too Many Requests
  - Retry-After header presente
  - IP bloqueado temporariamente

---

#### CN-BE-31 - Prevenir SQL Injection no modelo de termo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-31 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Admin malicioso tenta injetar SQL no template
- **Dados de Entrada:** Modelo com: "{{NUMERO_LIVRO}}'; DROP TABLE livros;--"
- **Acao:** Salvar modelo e gerar termo
- **Resultado Esperado:**
  - Texto tratado como string literal
  - Query parametrizada protege
  - Nenhum comando SQL executado
  - Tabelas intactas

---

#### CN-BE-32 - Prevenir XSS no template do termo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-32 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Template com script malicioso
- **Dados de Entrada:** Modelo com: "<script>alert('XSS')</script>"
- **Acao:** Gerar PDF
- **Resultado Esperado:**
  - Script escapado/sanitizado
  - PDF gerado sem executar codigo
  - Caracteres < > convertidos para entidades HTML
  - Nenhum JavaScript no PDF

---

#### CN-BE-33 - Log de auditoria de assinaturas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-33 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Termo assinado
- **Dados de Entrada:** N/A
- **Acao:** Verificar log
- **Resultado Esperado:**
  - Log de auditoria registrado
  - Campos obrigatorios:
    - user_id
    - tenant_id
    - livro_id
    - termo_id
    - acao: "TERMO_ASSINADO"
    - certificado_serial
    - ip_address
    - timestamp

---

#### CN-BE-34 - Validar integridade do PDF apos assinatura

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-34 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC04 |
| **Prioridade** | Critica |

- **Pre-condicao:** Termo assinado
- **Dados de Entrada:** N/A
- **Acao:** Verificar integridade
- **Resultado Esperado:**
  - Hash SHA-256 do PDF armazenado
  - Qualquer modificacao invalida o hash
  - Assinatura digital preserva integridade
  - Verificacao criptografica funcional

---

#### CN-BE-35 - Proteger storage de PDFs

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-35 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01, UC05 |
| **Prioridade** | Alta |

- **Pre-condicao:** PDF armazenado em storage (S3/filesystem)
- **Dados de Entrada:** Tentativa de acesso direto ao arquivo
- **Acao:** Acessar URL direta do storage
- **Resultado Esperado:**
  - Acesso direto bloqueado
  - Apenas via API autenticada
  - Signed URLs com expiracao (se S3)
  - Permissoes de filesystem restritivas

---

## Cenarios de Performance

#### CN-BE-36 - Geracao de PDF em tempo aceitavel

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-36 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Modelo de termo padrao
- **Dados de Entrada:** Gerar termo
- **Acao:** Medir tempo de geracao
- **Resultado Esperado:**
  - Geracao do PDF < 3 segundos
  - Processamento assincrono se > 5s
  - Job queue se demora muito
  - Usuario notificado quando concluir

---

#### CN-BE-37 - Assinatura digital em tempo aceitavel

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-37 |
| **Categoria** | Performance |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |

- **Pre-condicao:** Certificado A3 em token
- **Dados de Entrada:** Assinar termo
- **Acao:** Medir tempo
- **Resultado Esperado:**
  - Assinatura < 10 segundos
  - Comunicacao com token otimizada
  - Feedback de progresso ao usuario
  - Timeout configurado para 30s

---

#### CN-BE-38 - Assinatura em lote de 50 termos

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-38 |
| **Categoria** | Performance |
| **UC Relacionado** | UC04 - FA01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** 50 termos pendentes
- **Dados de Entrada:** POST /api/termos/assinar-lote, array de 50 IDs
- **Acao:** Assinar em lote
- **Resultado Esperado:**
  - Processamento assincrono via job queue
  - Resposta imediata: HTTP 202 Accepted
  - Job ID retornado para acompanhamento
  - Tempo total < 5 minutos
  - WebSocket para notificar conclusao

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | RN Aplicavel |
|---------|-----|-----------|------------|--------------|
| CN-BE-01 | UC01 | Positivo | Critica | RN-062.1 |
| CN-BE-02 | UC01 | Positivo | Critica | RN-062.2, RN-062.3 |
| CN-BE-03 | UC03 | Positivo | Alta | - |
| CN-BE-04 | UC04 | Positivo | Critica | RN-062.4 |
| CN-BE-05 | UC04 | Positivo | Critica | RN-062.4 |
| CN-BE-06 | UC04 | Positivo | Alta | RN-062.4 |
| CN-BE-07 | UC05 | Positivo | Media | - |
| CN-BE-08 | UC04 | Positivo | Media | - |
| CN-BE-09 | UC04 | Positivo | Media | RN-062.4 |
| CN-BE-10 | UC01, UC05 | Positivo | Media | - |
| CN-BE-11 | UC04 | Positivo | Baixa | - |
| CN-BE-12 | UC04 | Positivo | Baixa | RN-062.4 |
| CN-BE-13 | UC01 | Negativo | Alta | RN-062.2 |
| CN-BE-14 | UC04 | Negativo | Alta | RN-062.4 |
| CN-BE-15 | UC04 | Negativo | Critica | RN-062.4 |
| CN-BE-16 | UC04 | Negativo | Critica | RN-062.4 |
| CN-BE-17 | UC04 | Negativo | Alta | - |
| CN-BE-18 | UC04 | Negativo | Alta | RN-062.4 |
| CN-BE-19 | UC03 | Negativo | Critica | RN-001.2 |
| CN-BE-20 | UC01 | Negativo | Alta | - |
| CN-BE-21 | UC05 | Negativo | Baixa | - |
| CN-BE-22 | UC04 | Negativo | Critica | RN-062.4 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
