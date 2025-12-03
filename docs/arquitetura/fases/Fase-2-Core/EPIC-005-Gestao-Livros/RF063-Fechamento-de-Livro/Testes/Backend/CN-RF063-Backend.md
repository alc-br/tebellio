# Cenarios de Teste Backend - RF063

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF063 - Fechamento de Livro
**UC Relacionado:** UC-RF063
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

## UC01 - Fechar Livro

### Cenarios Positivos

#### CN-BE-01 - Fechar livro com sucesso

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro com status ABERTO, sem pendencias, usuario com permissao
- **Dados de Entrada:** livro_id, motivo="ENCERRAMENTO_ANUAL", observacao="Fechamento de 2024"
- **Acao:** POST /api/livros/{id}/fechar
- **Resultado Esperado:**
  - HTTP 200 OK
  - Livro com status FECHADO
  - Data de encerramento registrada
  - Motivo do fechamento armazenado
  - Evento de auditoria criado
  - tenant_id mantido e validado

---

#### CN-BE-02 - Gerar termo de encerramento automaticamente

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro sendo fechado
- **Dados de Entrada:** N/A (automatico)
- **Acao:** Sistema gera termo apos fechamento
- **Resultado Esperado:**
  - HTTP 200 OK
  - Documento PDF do termo criado
  - Termo vinculado ao livro
  - Variaveis substituidas corretamente (data, numero, total_atos)
  - Status do termo = PENDENTE_ASSINATURA
  - tenant_id do livro no termo

---

#### CN-BE-03 - Fechar livro com motivo LIMITE_FOLHAS

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro atingiu limite de folhas
- **Dados de Entrada:** motivo="LIMITE_FOLHAS"
- **Acao:** POST /api/livros/{id}/fechar
- **Resultado Esperado:**
  - HTTP 200 OK
  - Status FECHADO
  - Motivo registrado corretamente
  - Termo indica limite de folhas atingido

---

#### CN-BE-04 - Validar estatisticas do livro antes do fechamento

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro com multiplos atos
- **Dados de Entrada:** livro_id
- **Acao:** GET /api/livros/{id}/resumo-fechamento
- **Resultado Esperado:**
  - HTTP 200 OK
  - primeiro_ato com numero e data
  - ultimo_ato com numero e data
  - total_atos correto
  - folhas_utilizadas
  - folhas_em_branco
  - pendencias (lista vazia se nenhuma)

---

#### CN-BE-05 - Bloquear novas insercoes apos fechamento

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro com status FECHADO
- **Dados de Entrada:** Tentativa de criar novo ato
- **Acao:** POST /api/atos com livro_id do livro fechado
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Livro fechado. Novas insercoes nao permitidas"
  - Ato NAO criado
  - Log de tentativa registrado

---

#### CN-BE-06 - Permitir retificacao em livro fechado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro fechado, ato existe
- **Dados de Entrada:** ato_id, tipo_retificacao="ADMINISTRATIVA", descricao, fundamento
- **Acao:** POST /api/atos/{id}/retificar
- **Resultado Esperado:**
  - HTTP 201 Created
  - Retificacao criada e vinculada ao ato original
  - Livro permanece FECHADO
  - Retificacao com tenant_id validado
  - Evento de auditoria registrado

---

#### CN-BE-07 - Reabrir livro com autorizacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro fechado, usuario com permissao, autorizacao aprovada
- **Dados de Entrada:** livro_id, justificativa, motivo="ERRO_FECHAMENTO", autorizacao_id
- **Acao:** POST /api/livros/{id}/reabrir
- **Resultado Esperado:**
  - HTTP 200 OK
  - Livro com status ABERTO
  - Termo de encerramento invalidado
  - Justificativa e motivo armazenados
  - Evento de auditoria CRITICO registrado
  - tenant_id validado

---

#### CN-BE-08 - Arquivar livro fechado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro com status FECHADO, prazo minimo decorrido
- **Dados de Entrada:** livro_id
- **Acao:** POST /api/livros/{id}/arquivar
- **Resultado Esperado:**
  - HTTP 200 OK
  - Livro com status ARQUIVADO
  - Data de arquivamento registrada
  - Consulta ainda permitida
  - Retificacao ainda permitida
  - Reabertura bloqueada

---

#### CN-BE-09 - Listar livros fechados com filtro

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Multiplos livros (abertos e fechados)
- **Dados de Entrada:** GET /api/livros?status=FECHADO
- **Acao:** Listar livros
- **Resultado Esperado:**
  - HTTP 200 OK
  - Lista contem APENAS livros fechados
  - Filtro por tenant_id aplicado
  - Paginacao funcional
  - Total count correto

---

#### CN-BE-10 - Verificar pendencias antes do fechamento

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro com atos pendentes
- **Dados de Entrada:** livro_id
- **Acao:** GET /api/livros/{id}/verificar-pendencias
- **Resultado Esperado:**
  - HTTP 200 OK
  - Lista de pendencias retornada
  - atos_rascunho: lista de IDs
  - atos_sem_assinatura: lista se configurado
  - pode_fechar: false se pendencias bloqueantes

---

#### CN-BE-11 - Fechar livro com observacoes adicionais

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-11 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA02 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro sem pendencias
- **Dados de Entrada:** motivo, observacao="Livro fechado antecipadamente por determinacao judicial"
- **Acao:** POST /api/livros/{id}/fechar
- **Resultado Esperado:**
  - HTTP 200 OK
  - Observacao armazenada
  - Observacao incluida no termo de encerramento
  - Status FECHADO

---

#### CN-BE-12 - Consultar historico de fechamentos

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-12 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Livro fechado e reaberto multiplas vezes
- **Dados de Entrada:** livro_id
- **Acao:** GET /api/livros/{id}/historico-fechamentos
- **Resultado Esperado:**
  - HTTP 200 OK
  - Lista de eventos de fechamento e reabertura
  - Cada evento com data, usuario, motivo, status

---

### Cenarios Negativos

#### CN-BE-13 - Tentar fechar livro com atos pendentes

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-13 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro com atos em status RASCUNHO
- **Dados de Entrada:** livro_id, motivo
- **Acao:** POST /api/livros/{id}/fechar
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Finalize os atos pendentes antes de fechar"
  - Lista de atos pendentes retornada
  - Livro NAO fechado

---

#### CN-BE-14 - Tentar fechar livro ja fechado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-14 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro com status FECHADO
- **Dados de Entrada:** livro_id
- **Acao:** POST /api/livros/{id}/fechar
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Livro ja esta fechado"
  - Status atual retornado
  - Data do fechamento anterior informada

---

#### CN-BE-15 - Fechar livro sem motivo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-15 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro ABERTO
- **Dados de Entrada:** livro_id (sem motivo)
- **Acao:** POST /api/livros/{id}/fechar
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Motivo do fechamento e obrigatorio"
  - Campo obrigatorio indicado

---

#### CN-BE-16 - Tentar fechar livro sem permissao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-16 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario sem role de Admin
- **Dados de Entrada:** Token de usuario sem permissao
- **Acao:** POST /api/livros/{id}/fechar
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Permissao negada. Apenas administradores podem fechar livros"
  - Livro NAO fechado

---

#### CN-BE-17 - Reabrir livro sem justificativa

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-17 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro fechado
- **Dados de Entrada:** livro_id (sem justificativa)
- **Acao:** POST /api/livros/{id}/reabrir
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Justificativa obrigatoria para reabertura"
  - Livro permanece FECHADO

---

#### CN-BE-18 - Reabrir livro sem autorizacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-18 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro fechado, configuracao requer autorizacao
- **Dados de Entrada:** justificativa, sem autorizacao_id
- **Acao:** POST /api/livros/{id}/reabrir
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Autorizacao de nivel superior necessaria"
  - Livro permanece FECHADO

---

#### CN-BE-19 - Tentar arquivar livro aberto

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-19 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC05 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro com status ABERTO
- **Dados de Entrada:** livro_id
- **Acao:** POST /api/livros/{id}/arquivar
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Apenas livros fechados podem ser arquivados"
  - Status atual retornado

---

#### CN-BE-20 - Arquivar livro antes do prazo minimo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-20 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC05 - EX01 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro fechado ha menos de 1 ano (configuravel)
- **Dados de Entrada:** livro_id
- **Acao:** POST /api/livros/{id}/arquivar
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Prazo minimo para arquivamento nao atingido"
  - Data minima informada

---

#### CN-BE-21 - Reabrir livro arquivado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-21 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro com status ARQUIVADO
- **Dados de Entrada:** livro_id, justificativa
- **Acao:** POST /api/livros/{id}/reabrir
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Livros arquivados nao podem ser reabertos"
  - Status ARQUIVADO mantido

---

#### CN-BE-22 - Criar novo ato em livro fechado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-22 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro FECHADO
- **Dados de Entrada:** livro_id, dados do ato
- **Acao:** POST /api/atos
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Livro fechado. Novas insercoes nao permitidas"
  - Ato NAO criado
  - Log de tentativa registrado

---

## Cenarios de Borda

#### CN-BE-23 - Fechar livro vazio (sem atos)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-23 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro ABERTO sem nenhum ato
- **Dados de Entrada:** motivo="SUBSTITUICAO"
- **Acao:** POST /api/livros/{id}/fechar
- **Resultado Esperado:**
  - HTTP 200 OK (ou 400 se configurado)
  - Se permitido: Livro fechado, termo com totais zerados
  - Se bloqueado: Mensagem "Livro sem atos nao pode ser fechado"

---

#### CN-BE-24 - Fechar livro com apenas 1 ato

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-24 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Livro com exatamente 1 ato finalizado
- **Dados de Entrada:** motivo valido
- **Acao:** POST /api/livros/{id}/fechar
- **Resultado Esperado:**
  - HTTP 200 OK
  - Termo com primeiro_ato = ultimo_ato
  - total_atos = 1

---

#### CN-BE-25 - Fechar livro com limite de folhas exato

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-25 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro com folhas_utilizadas = total_folhas (ex: 500/500)
- **Dados de Entrada:** motivo="LIMITE_FOLHAS"
- **Acao:** POST /api/livros/{id}/fechar
- **Resultado Esperado:**
  - HTTP 200 OK
  - folhas_em_branco = 0
  - Termo indica limite atingido

---

#### CN-BE-26 - Multiplas retificacoes no mesmo ato de livro fechado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-26 |
| **Categoria** | Borda |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro fechado, ato com 3 retificacoes
- **Dados de Entrada:** 4a retificacao
- **Acao:** POST /api/atos/{id}/retificar
- **Resultado Esperado:**
  - HTTP 201 Created (ou limite se configurado)
  - Retificacao criada
  - Todas as retificacoes vinculadas corretamente

---

#### CN-BE-27 - Observacao muito longa no fechamento

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-27 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Livro ABERTO
- **Dados de Entrada:** observacao com 5000 caracteres (limite)
- **Acao:** POST /api/livros/{id}/fechar
- **Resultado Esperado:**
  - HTTP 200 OK se <= limite
  - HTTP 400 se > limite com mensagem de validacao

---

## Cenarios de Seguranca

#### CN-BE-28 - Tentar fechar livro de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-28 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A, livro do Tenant B
- **Dados de Entrada:** livro_id do Tenant B
- **Acao:** POST /api/livros/{id-tenant-b}/fechar
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Nenhum dado do Tenant B exposto
  - Log de seguranca CRITICO registrado
  - Livro do Tenant B NAO fechado

---

#### CN-BE-29 - Tentar reabrir livro de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-29 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A, livro fechado do Tenant B
- **Dados de Entrada:** livro_id do Tenant B, justificativa
- **Acao:** POST /api/livros/{id-tenant-b}/reabrir
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Log de seguranca registrado
  - Livro do Tenant B permanece fechado

---

#### CN-BE-30 - Validar isolamento no termo de encerramento

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-30 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro fechado, termo gerado
- **Dados de Entrada:** termo_id
- **Acao:** GET /api/termos/{id}
- **Resultado Esperado:**
  - HTTP 200 OK se mesmo tenant
  - HTTP 404 se outro tenant
  - tenant_id validado
  - Nenhum dado cross-tenant

---

#### CN-BE-31 - Validar autorizacao com tenant_id

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-31 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Autorizacao de reabertura criada
- **Dados de Entrada:** autorizacao_id
- **Acao:** Verificar tenant_id da autorizacao
- **Resultado Esperado:**
  - Autorizacao possui tenant_id
  - Apenas usuarios do mesmo tenant podem usar
  - Tentativa cross-tenant bloqueada

---

#### CN-BE-32 - Log de auditoria em todas as operacoes

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-32 |
| **Categoria** | Seguranca |
| **UC Relacionado** | Todos |
| **Prioridade** | Alta |

- **Pre-condicao:** Qualquer operacao de fechamento/reabertura
- **Dados de Entrada:** N/A
- **Acao:** Verificar tabela audit_logs
- **Resultado Esperado:**
  - Log criado com event_type correto
  - user_id registrado
  - tenant_id registrado
  - before/after state capturado
  - timestamp preciso

---

#### CN-BE-33 - Retificacao isolada por tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-33 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC04 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario Tenant A, ato do Tenant B
- **Dados de Entrada:** ato_id do Tenant B
- **Acao:** POST /api/atos/{id-tenant-b}/retificar
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Retificacao NAO criada
  - Log de tentativa cross-tenant

---

#### CN-BE-34 - Arquivamento isolado por tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-34 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario Tenant A, livro fechado Tenant B
- **Dados de Entrada:** livro_id do Tenant B
- **Acao:** POST /api/livros/{id-tenant-b}/arquivar
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Livro do Tenant B NAO arquivado
  - tenant_id validado

---

#### CN-BE-35 - Verificar tenant_id no termo gerado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-35 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro fechado, termo gerado
- **Dados de Entrada:** N/A
- **Acao:** Consultar banco: SELECT tenant_id FROM termos_encerramento
- **Resultado Esperado:**
  - tenant_id presente na tabela
  - tenant_id = tenant_id do livro
  - Indice em tenant_id para performance

---

## Cenarios de Performance

#### CN-BE-36 - Fechamento de livro com muitos atos

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-36 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro com 10.000 atos
- **Dados de Entrada:** motivo valido
- **Acao:** POST /api/livros/{id}/fechar
- **Resultado Esperado:**
  - Tempo de resposta < 3s
  - Estatisticas calculadas corretamente
  - Query otimizada com indices
  - Sem timeout

---

#### CN-BE-37 - Listagem de livros fechados com paginacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-37 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** 1000 livros fechados no tenant
- **Dados de Entrada:** GET /api/livros?status=FECHADO&page=1&pageSize=20
- **Acao:** Listar livros
- **Resultado Esperado:**
  - Tempo de resposta < 500ms
  - Apenas 20 itens retornados
  - Total count correto
  - Query usa indices de status e tenant_id

---

#### CN-BE-38 - Geracao de termo de encerramento

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-38 |
| **Categoria** | Performance |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro sendo fechado
- **Dados de Entrada:** N/A
- **Acao:** Sistema gera PDF do termo
- **Resultado Esperado:**
  - Geracao de PDF < 2s
  - PDF armazenado corretamente
  - Tamanho do arquivo < 500KB
  - Processamento assincrono se demorar muito

---

## Matriz de Rastreabilidade

| Cenario | UC | Regra de Negocio | Prioridade |
|---------|-----|------------------|-----------|
| CN-BE-01 | UC01 | RN-063.1 | Critica |
| CN-BE-02 | UC02 | RN-063.3, RN-063.4 | Critica |
| CN-BE-03 | UC01 | RN-063.1 | Alta |
| CN-BE-05 | UC01 | RN-063.1 | Critica |
| CN-BE-06 | UC04 | RN-063.2 | Alta |
| CN-BE-07 | UC03 | RN-063.5 | Alta |
| CN-BE-13 | UC01 | RN-063.1 | Critica |
| CN-BE-22 | UC01 | RN-063.1 | Critica |
| CN-BE-28 | UC01 | Multi-tenant | Critica |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
