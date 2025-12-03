# Cenarios de Teste Frontend - RF002

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF002 - Gestao de Competencias
**UC Relacionado:** UC-RF002
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Estados Visuais) | 10 | CN-FE-01 a CN-FE-10 |
| Negativos (Erros de UI) | 8 | CN-FE-11 a CN-FE-18 |
| Borda (Comportamento Limite) | 4 | CN-FE-19 a CN-FE-22 |
| Acessibilidade | 3 | CN-FE-23 a CN-FE-25 |
| **TOTAL** | **25** | - |

---

## Principio de Separacao

> **Frontend testa a INTERFACE e comportamento visual.**
> As validacoes de regra de negocio e seguranca sao testadas no Backend.
> Aqui testamos: como a tela REAGE as respostas da API (mockadas).

---

## UC01 - Tela de Listagem de Competencias

### CN-FE-01 - Exibicao da lista de competencias
- API mockada retorna 3 competencias
- 3 cards visiveis com icone, nome, status
- Botao "Adicionar Competencia" visivel
- Filtros de status disponiveis

### CN-FE-02 - Icones representativos por tipo
- Cada tipo (NOTAS, CIVIL, IMOVEIS) tem icone diferente
- Cores distintas por tipo
- Icones reconheciveis

### CN-FE-03 - Indicadores visuais
- Check verde para configurada
- Alerta amarelo para pendente
- Badge verde/cinza para ativo/inativo

## UC02 - Formulario de Criacao

### CN-FE-04 - Renderizacao inicial
- Modal abre com formulario
- Select de tipo
- Campos obrigatorios marcados
- Botoes Salvar/Cancelar

### CN-FE-05 - Campos dinamicos por tipo
- Selecionar tipo NOTAS mostra campos especificos
- Labels corretos
- Validacoes aplicadas

### CN-FE-06 - Estado de loading
- Botao desabilitado
- Spinner visivel
- Texto "Salvando..."

### CN-FE-07 - Feedback de sucesso
- Toast de sucesso
- Modal fecha
- Lista atualizada

## UC03 - Edicao

### CN-FE-08 - Carregar dados
- Formulario abre preenchido
- Campo tipo desabilitado
- Demais campos editaveis

### CN-FE-09 - Feedback de atualizacao
- Toast de sucesso
- Modal fecha
- Card atualizado na lista

## UC04 - Desativar

### CN-FE-10 - Modal de confirmacao
- Modal aparece
- Explicacao do impacto
- Lista de usuarios afetados
- Botoes Confirmar/Cancelar

## Cenarios Negativos

### CN-FE-11 - Erro competencia duplicada
- Toast de erro vermelho
- Mensagem clara
- Formulario permanece aberto

### CN-FE-12 - Validacao campos obrigatorios
- Campo destacado em vermelho
- Mensagem de erro
- Formulario nao submetido

### CN-FE-13 - Erro desativar ultima competencia
- Toast de erro
- Mensagem explicativa
- Status permanece ativo

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
