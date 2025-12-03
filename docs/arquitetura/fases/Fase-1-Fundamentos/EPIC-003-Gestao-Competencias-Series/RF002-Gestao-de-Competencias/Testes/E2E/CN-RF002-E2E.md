# Cenarios de Teste E2E - RF002

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF002 - Gestao de Competencias
**UC Relacionado:** UC-RF002
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Happy Path | 6 | CN-E2E-01 a CN-E2E-06 |
| Fluxos Criticos | 4 | CN-E2E-07 a CN-E2E-10 |
| Seguranca | 2 | CN-E2E-11, CN-E2E-12 |
| **TOTAL** | **12** | - |

---

## Principio E2E

> **E2E testa o FLUXO COMPLETO, de ponta a ponta.**
> Integracao real: Frontend + Backend + Banco de Dados.
> Nao mocka nada - usa ambiente real (ou staging).

---

## Happy Path

### CN-E2E-01 - Fluxo completo: Criar competencia NOTAS

**Fluxo:**
1. Login como admin
2. Navegar para "Configuracoes > Competencias"
3. Clicar em "Adicionar Competencia"
4. Selecionar tipo "NOTAS"
5. Preencher campos obrigatorios
6. Clicar em "Salvar"
7. Verificar toast de sucesso
8. Verificar nova competencia na lista

**Resultado Esperado:**
- Competencia criada no banco
- tenant_id correto
- Status = ATIVO
- Aparece na listagem

---

### CN-E2E-02 - Fluxo completo: Editar competencia

**Fluxo:**
1. Login como admin
2. Abrir listagem de competencias
3. Clicar em "Editar" em uma competencia
4. Alterar nome personalizado
5. Alterar responsavel
6. Salvar
7. Verificar atualizacao na lista

**Resultado Esperado:**
- Dados atualizados no banco
- Card reflete alteracoes
- Log de auditoria registrado

---

### CN-E2E-03 - Fluxo completo: Desativar competencia

**Fluxo:**
1. Login como admin
2. Tenant possui 2+ competencias ativas
3. Clicar em "Desativar" em uma
4. Confirmar no modal
5. Verificar status alterado
6. Tentar criar novo livro na competencia
7. Verificar bloqueio

**Resultado Esperado:**
- Status = INATIVO no banco
- Novos atos bloqueados
- Consulta de atos existentes permitida

---

### CN-E2E-04 - Fluxo completo: Configurar numeracao

**Fluxo:**
1. Login como admin
2. Abrir competencia
3. Clicar em "Configurar"
4. Aba "Numeracao"
5. Definir formato SEQUENCIAL
6. Definir prefixo "NOT"
7. Salvar
8. Criar novo ato
9. Verificar numero gerado

**Resultado Esperado:**
- Configuracao salva
- Numero gerado: NOT-0001
- Proximo: NOT-0002

---

### CN-E2E-05 - Fluxo: Listagem filtra por tenant

**Fluxo:**
1. Login como admin Tenant A
2. Abrir listagem de competencias
3. Contar competencias visiveis
4. Logout
5. Login como admin Tenant B
6. Abrir listagem
7. Contar competencias

**Resultado Esperado:**
- Tenant A ve apenas suas competencias
- Tenant B ve apenas suas competencias
- Nenhum vazamento entre tenants

---

### CN-E2E-06 - Fluxo: Criar todas 5 competencias

**Fluxo:**
1. Login como admin
2. Criar NOTAS
3. Criar CIVIL
4. Criar RTD
5. Criar PROTESTO
6. Criar IMOVEIS
7. Tentar criar 6a competencia

**Resultado Esperado:**
- 5 competencias criadas
- Botao "Adicionar" desabilitado
- Tooltip explica limite atingido

---

## Fluxos Criticos

### CN-E2E-07 - Bloquear desativacao da ultima competencia

**Fluxo:**
1. Login como admin
2. Tenant possui apenas 1 competencia ativa
3. Tentar desativar
4. Ver mensagem de erro

**Resultado Esperado:**
- Erro: "Cartorio deve ter ao menos uma competencia ativa"
- Status permanece ATIVO
- Desativacao bloqueada

---

### CN-E2E-08 - Validar configuracao antes de ativar

**Fluxo:**
1. Login como admin
2. Competencia inativa sem configuracao completa
3. Tentar ativar
4. Ver mensagem de erro com campos pendentes

**Resultado Esperado:**
- Erro lista campos obrigatorios
- Status permanece INATIVO
- Ativacao bloqueada

---

### CN-E2E-09 - Impedir criacao de competencia duplicada

**Fluxo:**
1. Login como admin
2. Tenant ja possui competencia NOTAS
3. Tentar criar outra NOTAS
4. Ver erro

**Resultado Esperado:**
- Erro 409: "Esta competencia ja existe"
- Competencia NAO criada
- Formulario permanece aberto

---

### CN-E2E-10 - Usuario sem permissao nao acessa gestao

**Fluxo:**
1. Login como operador (sem permissao)
2. Tentar acessar menu "Configuracoes > Competencias"
3. Verificar redirecionamento ou erro

**Resultado Esperado:**
- Menu nao visivel OU
- Acesso negado com 403

---

## Seguranca

### CN-E2E-11 - Bloquear acesso cross-tenant

**Fluxo:**
1. Login como admin Tenant A
2. Obter ID de competencia do Tenant B (via DB)
3. Tentar acessar URL: /competencias/{id-tenant-b}
4. Verificar bloqueio

**Resultado Esperado:**
- Erro 404 ou pagina nao encontrada
- Nenhum dado do Tenant B exibido
- Log de seguranca CRITICO

---

### CN-E2E-12 - Validar isolamento em todas operacoes

**Fluxo:**
1. Login Tenant A
2. Criar competencia
3. Listar competencias
4. Editar competencia
5. Verificar tenant_id em cada operacao (via logs/DB)

**Resultado Esperado:**
- Todas as queries incluem WHERE tenant_id = X
- Nenhum vazamento de dados

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Ferramenta Sugerida |
|---------|-----|-----------|---------------------|
| CN-E2E-01 | UC02 | Happy Path | Cypress |
| CN-E2E-02 | UC03 | Happy Path | Cypress |
| CN-E2E-03 | UC04 | Happy Path | Cypress |
| CN-E2E-07 | UC04 | Critico | Cypress |
| CN-E2E-11 | UC01 | Seguranca | Cypress |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
