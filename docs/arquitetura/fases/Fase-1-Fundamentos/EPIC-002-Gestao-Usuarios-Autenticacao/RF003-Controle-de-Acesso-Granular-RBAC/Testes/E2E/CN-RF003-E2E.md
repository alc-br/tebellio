# Cenarios de Teste E2E - RF003

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF003 - Controle de Acesso Granular (RBAC)
**UC Relacionado:** UC-RF003
**Tipo:** E2E (Ponta a Ponta)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Fluxos Completos | 8 | CN-E2E-01 a CN-E2E-08 |
| Fluxos de Erro | 4 | CN-E2E-09 a CN-E2E-12 |
| Cenarios de Integracao | 3 | CN-E2E-13 a CN-E2E-15 |
| **TOTAL** | **15** | - |

---

## Principio dos Testes E2E

> **E2E testa o FLUXO COMPLETO do usuario.**
> Simula um usuario real navegando pela aplicacao.
> Testa integracao real entre Frontend e Backend.
> Banco de dados real com dados de teste.

---

## Fluxos Completos de Gestao de Perfis

### CN-E2E-01 - Fluxo completo: Criar perfil customizado

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-01 |
| **Categoria** | Fluxo Completo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

**Historia do Usuario:**
Como administrador, quero criar um perfil customizado para minha equipe de suporte.

#### Pre-condicoes
- Banco de dados limpo com seeds basicos
- Usuario admin logado no sistema
- Tenant ativo com perfis padrao

#### Fluxo de Passos

| Passo | Acao do Usuario | Resultado Esperado |
|-------|----------------|-------------------|
| 1 | Login como admin@cartorio-a.com.br | Dashboard carregado |
| 2 | Navegar para menu "Configuracoes > Perfis" | Lista de perfis exibida |
| 3 | Verificar 5 perfis padrao | Tabela mostra 5 perfis |
| 4 | Clicar em "Novo Perfil" | Modal abre |
| 5 | Preencher nome "Suporte Tecnico" | Campo preenchido |
| 6 | Preencher descricao "Equipe de suporte" | Campo preenchido |
| 7 | Expandir modulo "Livros" | Permissoes visiveis |
| 8 | Marcar "Visualizar livros" | Checkbox marcado |
| 9 | Expandir modulo "Atos" | Permissoes visiveis |
| 10 | Marcar "Visualizar atos" | Checkbox marcado |
| 11 | Expandir modulo "Usuarios" | Permissoes visiveis |
| 12 | Marcar "Visualizar usuarios" | Checkbox marcado |
| 13 | Clicar em "Salvar" | Loading aparece |
| 14 | Aguardar resposta | Modal fecha |
| 15 | Verificar toast de sucesso | Toast verde aparece |
| 16 | Verificar lista atualizada | 6 perfis na tabela |
| 17 | Verificar novo perfil | "Suporte Tecnico" visivel |
| 18 | Verificar badge customizado | Sem badge "Sistema" |

#### Pos-condicoes
- Perfil criado no banco de dados
- Perfil visivel na lista
- Log de auditoria registrado
- Perfil disponivel para atribuicao

#### Dados de Verificacao no Banco

```sql
SELECT * FROM roles
WHERE nome = 'Suporte Tecnico'
AND tenant_id = 'uuid-tenant-a';

SELECT COUNT(*) FROM role_permissions
WHERE role_id = (SELECT id FROM roles WHERE nome = 'Suporte Tecnico');
-- Deve retornar 3
```

---

### CN-E2E-02 - Fluxo completo: Editar perfil existente

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-02 |
| **Categoria** | Fluxo Completo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

**Historia do Usuario:**
Como administrador, quero adicionar novas permissoes a um perfil existente.

#### Pre-condicoes
- Perfil "Suporte Tecnico" criado no CN-E2E-01
- 2 usuarios com este perfil

#### Fluxo de Passos

| Passo | Acao do Usuario | Resultado Esperado |
|-------|----------------|-------------------|
| 1 | Login como admin | Dashboard carregado |
| 2 | Navegar para Perfis | Lista exibida |
| 3 | Encontrar "Suporte Tecnico" | Perfil visivel |
| 4 | Verificar "2 usuarios" | Badge com numero |
| 5 | Clicar em "Editar" | Modal abre |
| 6 | Verificar alerta amarelo | "2 usuarios serao afetados" |
| 7 | Expandir "Documentos" | Permissoes visiveis |
| 8 | Marcar "Upload de documentos" | Checkbox marcado |
| 9 | Marcar "Download de documentos" | Checkbox marcado |
| 10 | Clicar em "Salvar" | Loading aparece |
| 11 | Aguardar resposta | Modal fecha |
| 12 | Verificar toast | "Perfil atualizado" |
| 13 | Fazer logout | Logout bem-sucedido |
| 14 | Login como usuario com este perfil | Login ok |
| 15 | Tentar fazer upload de documento | Acao permitida |
| 16 | Verificar permissao efetiva | Upload funciona |

#### Pos-condicoes
- Perfil atualizado com 5 permissoes
- Usuarios afetados tem novas permissoes
- Cache de permissoes invalidado
- Log de auditoria registrado

---

### CN-E2E-03 - Fluxo completo: Excluir perfil sem usuarios

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-03 |
| **Categoria** | Fluxo Completo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

**Historia do Usuario:**
Como administrador, quero excluir um perfil que nao esta sendo usado.

#### Fluxo de Passos

| Passo | Acao do Usuario | Resultado Esperado |
|-------|----------------|-------------------|
| 1 | Criar perfil "Teste Exclusao" | Perfil criado |
| 2 | Verificar 0 usuarios | Badge "0" |
| 3 | Clicar em "Excluir" | Modal de confirmacao |
| 4 | Ler mensagem de confirmacao | Texto claro |
| 5 | Clicar em "Excluir" vermelho | Loading aparece |
| 6 | Aguardar resposta | Modal fecha |
| 7 | Verificar toast | "Perfil excluido" |
| 8 | Verificar lista | Perfil removido |
| 9 | Recarregar pagina | Perfil ainda removido |

#### Pos-condicoes
- Perfil removido do banco
- Permissoes associadas removidas
- Log de auditoria registrado

---

### CN-E2E-04 - Fluxo completo: Atribuir perfil a usuario em uma competencia

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-04 |
| **Categoria** | Fluxo Completo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Critica |

**Historia do Usuario:**
Como administrador, quero atribuir um perfil de Escrevente a um usuario na competencia NOTAS.

#### Fluxo de Passos

| Passo | Acao do Usuario | Resultado Esperado |
|-------|----------------|-------------------|
| 1 | Login como admin | Dashboard ok |
| 2 | Navegar para "Usuarios" | Lista de usuarios |
| 3 | Clicar em "Novo Usuario" | Formulario abre |
| 4 | Preencher nome "Operador Teste" | Campo preenchido |
| 5 | Preencher email "operador@teste.com" | Campo preenchido |
| 6 | Preencher senha | Senha valida |
| 7 | Scroll para secao "Perfis" | Secao visivel |
| 8 | Verificar competencias | 5 competencias listadas |
| 9 | Em NOTAS, selecionar "Escrevente" | Dropdown atualizado |
| 10 | Verificar badge verde | Badge em NOTAS |
| 11 | Verificar resumo | "1 de 5 competencias" |
| 12 | Clicar em "Salvar" | Usuario criado |
| 13 | Fazer logout | Logout ok |
| 14 | Login como operador@teste.com | Login bem-sucedido |
| 15 | Navegar para Livros (NOTAS) | Acesso permitido |
| 16 | Tentar acessar Livros (CIVIL) | Acesso negado 403 |

#### Pos-condicoes
- Usuario criado com perfil
- Atribuicao em user_roles no banco
- Usuario tem acesso apenas a NOTAS
- Log de auditoria registrado

---

### CN-E2E-05 - Fluxo completo: Atribuir perfis diferentes em multiplas competencias

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-05 |
| **Categoria** | Fluxo Completo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |

**Historia do Usuario:**
Como administrador, quero atribuir perfis diferentes para cada competencia de um usuario.

#### Fluxo de Passos

| Passo | Acao do Usuario | Resultado Esperado |
|-------|----------------|-------------------|
| 1 | Editar usuario criado | Formulario abre |
| 2 | Em NOTAS, manter "Escrevente" | Dropdown ok |
| 3 | Em CIVIL, selecionar "Atendente" | Dropdown ok |
| 4 | Em RTD, selecionar "Consulta" | Dropdown ok |
| 5 | Verificar resumo | "3 de 5 competencias" |
| 6 | Salvar | Atualizado |
| 7 | Fazer logout e relogin | Login como usuario |
| 8 | Tentar lavrar ato em NOTAS | Permitido (Escrevente) |
| 9 | Tentar lavrar ato em CIVIL | Negado (Atendente) |
| 10 | Visualizar ato em CIVIL | Permitido |
| 11 | Visualizar ato em RTD | Permitido (Consulta) |
| 12 | Tentar editar ato em RTD | Negado |

#### Pos-condicoes
- Usuario com 3 perfis diferentes
- Permissoes especificas por competencia
- Verificacao de permissao funcionando

---

### CN-E2E-06 - Fluxo completo: Testar permissao de criar ato

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-06 |
| **Categoria** | Fluxo Completo |
| **UC Relacionado** | UC06 |
| **Prioridade** | Critica |

**Historia do Usuario:**
Como escrevente, quero lavrar um ato e verificar que apenas usuarios com permissao conseguem.

#### Fluxo de Passos

| Passo | Acao do Usuario | Resultado Esperado |
|-------|----------------|-------------------|
| 1 | Login como Escrevente | Dashboard ok |
| 2 | Navegar para "Atos > Novo Ato" | Formulario visivel |
| 3 | Preencher dados do ato | Campos preenchidos |
| 4 | Clicar em "Salvar" | Ato criado |
| 5 | Verificar toast de sucesso | Toast verde |
| 6 | Fazer logout | Logout ok |
| 7 | Login como Consulta | Login ok |
| 8 | Navegar para "Atos" | Lista visivel |
| 9 | Verificar botao "Novo Ato" | Botao OCULTO ou DESABILITADO |
| 10 | Tentar POST /api/atos via console | HTTP 403 Forbidden |
| 11 | Verificar mensagem de erro | "Sem permissao" |

#### Pos-condicoes
- Escrevente consegue criar
- Consulta nao consegue criar
- Middleware de permissao funcionando
- Log de acesso negado registrado

---

### CN-E2E-07 - Fluxo completo: Visualizar minhas permissoes

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-07 |
| **Categoria** | Fluxo Completo |
| **UC Relacionado** | UC07 |
| **Prioridade** | Media |

**Historia do Usuario:**
Como usuario, quero ver minhas permissoes em cada competencia.

#### Fluxo de Passos

| Passo | Acao do Usuario | Resultado Esperado |
|-------|----------------|-------------------|
| 1 | Login como Operador | Login ok |
| 2 | Clicar no avatar (canto superior) | Menu dropdown |
| 3 | Clicar em "Minhas Permissoes" | Pagina carrega |
| 4 | Verificar titulo | "Minhas Permissoes" |
| 5 | Verificar accordion NOTAS | Expandir |
| 6 | Verificar permissoes | Lista com checks |
| 7 | Verificar "Visualizar livros" | Check verde |
| 8 | Verificar "Lavrar atos" | Check verde |
| 9 | Verificar "Cancelar atos" | X vermelho |
| 10 | Expandir CIVIL | Permissoes visiveis |
| 11 | Verificar RTD | "Sem acesso" |

#### Pos-condicoes
- Usuario viu suas permissoes
- Informacao correta e clara

---

### CN-E2E-08 - Fluxo completo: Copiar perfil existente

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-08 |
| **Categoria** | Fluxo Completo |
| **UC Relacionado** | UC02 - FA02 |
| **Prioridade** | Media |

**Historia do Usuario:**
Como administrador, quero criar um perfil baseado em outro existente.

#### Fluxo de Passos

| Passo | Acao do Usuario | Resultado Esperado |
|-------|----------------|-------------------|
| 1 | Navegar para Perfis | Lista exibida |
| 2 | Clicar em "Novo Perfil" | Modal abre |
| 3 | Clicar em "Copiar de..." | Dropdown abre |
| 4 | Selecionar "Escrevente" | Permissoes copiadas |
| 5 | Verificar permissoes marcadas | 9 permissoes marcadas |
| 6 | Alterar nome para "Escrevente Junior" | Nome alterado |
| 7 | Desmarcar "Editar atos" | Checkbox desmarcado |
| 8 | Salvar | Perfil criado |
| 9 | Verificar novo perfil | 8 permissoes |

#### Pos-condicoes
- Perfil criado com base no Escrevente
- Permissoes ajustadas conforme necessidade

---

## Fluxos de Erro

### CN-E2E-09 - Fluxo de erro: Tentar criar perfil com nome duplicado

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-09 |
| **Categoria** | Fluxo de Erro |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Alta |

#### Fluxo de Passos

| Passo | Acao do Usuario | Resultado Esperado |
|-------|----------------|-------------------|
| 1 | Abrir modal "Novo Perfil" | Modal ok |
| 2 | Preencher nome "Escrevente" | Campo preenchido |
| 3 | Selecionar permissoes | Checks marcados |
| 4 | Clicar em "Salvar" | Loading |
| 5 | Aguardar resposta 409 | Modal permanece aberto |
| 6 | Verificar mensagem de erro | "Nome ja existe" |
| 7 | Verificar campo com erro | Borda vermelha |
| 8 | Alterar nome para "Escrevente Novo" | Campo ok |
| 9 | Salvar novamente | Perfil criado |

---

### CN-E2E-10 - Fluxo de erro: Tentar excluir perfil em uso

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-10 |
| **Categoria** | Fluxo de Erro |
| **UC Relacionado** | UC04 - EX02 |
| **Prioridade** | Alta |

#### Fluxo de Passos

| Passo | Acao do Usuario | Resultado Esperado |
|-------|----------------|-------------------|
| 1 | Encontrar perfil com usuarios | Badge "3" visivel |
| 2 | Clicar em "Excluir" | Modal de confirmacao |
| 3 | Confirmar exclusao | Loading |
| 4 | Aguardar resposta 409 | Modal fecha |
| 5 | Verificar toast vermelho | "Perfil em uso" |
| 6 | Verificar mensagem | "3 usuarios vinculados" |
| 7 | Verificar perfil ainda na lista | Perfil presente |

---

### CN-E2E-11 - Fluxo de erro: Tentar editar perfil de sistema

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-11 |
| **Categoria** | Fluxo de Erro |
| **UC Relacionado** | UC03 - EX01 |
| **Prioridade** | Alta |

#### Fluxo de Passos

| Passo | Acao do Usuario | Resultado Esperado |
|-------|----------------|-------------------|
| 1 | Encontrar perfil "Administrador" | Badge "Sistema" |
| 2 | Verificar botao "Editar" | Desabilitado |
| 3 | Hover no botao | Tooltip "Nao editavel" |
| 4 | Tentar clicar | Nada acontece |

---

### CN-E2E-12 - Fluxo de erro: Tentar salvar usuario sem perfis

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-12 |
| **Categoria** | Fluxo de Erro |
| **UC Relacionado** | UC05 - EX01 |
| **Prioridade** | Alta |

#### Fluxo de Passos

| Passo | Acao do Usuario | Resultado Esperado |
|-------|----------------|-------------------|
| 1 | Criar novo usuario | Formulario ok |
| 2 | Preencher dados basicos | Campos ok |
| 3 | Deixar todos perfis em "Sem acesso" | Nenhum selecionado |
| 4 | Tentar salvar | Validacao impede |
| 5 | Verificar mensagem | "Pelo menos 1 competencia" |
| 6 | Verificar botao "Salvar" | Desabilitado |

---

## Cenarios de Integracao

### CN-E2E-13 - Integracao: Permissao revogada durante sessao

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-13 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC06 |
| **Prioridade** | Alta |

**Historia do Usuario:**
Como sistema, quero garantir que permissoes revogadas sejam aplicadas imediatamente.

#### Fluxo de Passos

| Passo | Acao do Usuario | Resultado Esperado |
|-------|----------------|-------------------|
| 1 | Usuario A logado como Escrevente | Dashboard ok |
| 2 | Usuario A acessa "Atos" | Lista visivel |
| 3 | Admin (Usuario B) edita perfil Escrevente | Remove "atos.lavrar" |
| 4 | Usuario A tenta criar novo ato | Aguarda cache expirar |
| 5 | Usuario A faz nova requisicao | HTTP 403 |
| 6 | Usuario A ve mensagem de erro | "Sem permissao" |
| 7 | Usuario A recarrega pagina | Botao "Novo Ato" oculto |

---

### CN-E2E-14 - Integracao: Cross-tenant isolation em perfis

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-14 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC01, UC03 |
| **Prioridade** | Critica |

#### Fluxo de Passos

| Passo | Acao do Usuario | Resultado Esperado |
|-------|----------------|-------------------|
| 1 | Login como Admin Tenant A | Login ok |
| 2 | Navegar para Perfis | Lista do Tenant A |
| 3 | Verificar quantidade | 7 perfis |
| 4 | Logout | Ok |
| 5 | Login como Admin Tenant B | Login ok |
| 6 | Navegar para Perfis | Lista do Tenant B |
| 7 | Verificar quantidade | 5 perfis (diferentes) |
| 8 | Verificar nenhum perfil do Tenant A | Isolamento ok |

---

### CN-E2E-15 - Integracao: Auditoria de alteracoes de perfil

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-15 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC02, UC03 |
| **Prioridade** | Media |

#### Fluxo de Passos

| Passo | Acao do Usuario | Resultado Esperado |
|-------|----------------|-------------------|
| 1 | Criar perfil "Teste Auditoria" | Perfil criado |
| 2 | Verificar log no banco | Registro com event_type="ROLE_CREATED" |
| 3 | Editar perfil (adicionar permissao) | Perfil atualizado |
| 4 | Verificar log no banco | Registro com event_type="ROLE_UPDATED" |
| 5 | Verificar metadata do log | old_permissions e new_permissions |
| 6 | Excluir perfil | Perfil removido |
| 7 | Verificar log no banco | Registro com event_type="ROLE_DELETED" |
| 8 | Verificar user_id nos logs | Admin que fez as acoes |

---

## Matriz de Rastreabilidade

| Caso de Uso | Cenarios E2E | Prioridade |
|-------------|--------------|------------|
| UC01 | CN-E2E-01, CN-E2E-14 | Critica |
| UC02 | CN-E2E-01, CN-E2E-08, CN-E2E-09, CN-E2E-15 | Critica |
| UC03 | CN-E2E-02, CN-E2E-11, CN-E2E-14, CN-E2E-15 | Critica |
| UC04 | CN-E2E-03, CN-E2E-10, CN-E2E-15 | Alta |
| UC05 | CN-E2E-04, CN-E2E-05, CN-E2E-12 | Critica |
| UC06 | CN-E2E-06, CN-E2E-13 | Critica |
| UC07 | CN-E2E-07 | Media |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
