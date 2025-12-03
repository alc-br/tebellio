# Cenários de Teste E2E - RF005

**Versão:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF005 - Gestão de Séries (Acervos)
**Tipo:** End-to-End Tests
**Framework:** Cypress
**Status:** Planejamento

---

## Índice de Cenários

| ID | Jornada | Nome | Prioridade | Status |
|----|---------|------|------------|--------|
| CN-E2E01 | Gestão Básica | Criar primeira série da competência | Alta | Planejamento |
| CN-E2E02 | Gestão Básica | Criar múltiplas séries | Alta | Planejamento |
| CN-E2E03 | Gestão Básica | Editar série existente | Alta | Planejamento |
| CN-E2E04 | Gestão Básica | Alternar série padrão | Alta | Planejamento |
| CN-E2E05 | Gestão Avançada | Criar série tipo DISTRITO completa | Média | Planejamento |
| CN-E2E06 | Gestão Avançada | Criar série tipo INCORPORADO | Média | Planejamento |
| CN-E2E07 | Ativação/Desativação | Desativar série sem restrições | Alta | Planejamento |
| CN-E2E08 | Ativação/Desativação | Tentar desativar série com livros abertos | Alta | Planejamento |
| CN-E2E09 | Ativação/Desativação | Reativar série inativa | Média | Planejamento |
| CN-E2E10 | Transferência | Transferir livros entre séries | Alta | Planejamento |
| CN-E2E11 | Transferência | Transferir todos os livros | Média | Planejamento |
| CN-E2E12 | Seleção | Selecionar série de trabalho | Alta | Planejamento |
| CN-E2E13 | Busca e Filtros | Filtrar séries por status | Média | Planejamento |
| CN-E2E14 | Busca e Filtros | Buscar série por texto | Média | Planejamento |
| CN-E2E15 | Validações | Validar código duplicado | Alta | Planejamento |
| CN-E2E16 | Validações | Validar campos obrigatórios | Alta | Planejamento |
| CN-E2E17 | Fluxo Completo | Jornada completa de gestão de acervo | Alta | Planejamento |

---

## CN-E2E01: Criar Primeira Série da Competência

### Objetivo
Validar fluxo completo de criação da primeira série em uma competência nova.

### UC Relacionado
UC02 - Criar Série

### Atores
- Administrador do Cartório

### Pré-condições
- Sistema instalado e rodando
- Competência criada sem séries
- Usuário administrador autenticado

### Passos Detalhados

1. **Login no Sistema**
   ```gherkin
   Quando o administrador acessa "/login"
   E preenche email "admin@cartorio.com.br"
   E preenche senha "Admin@123"
   E clica em "Entrar"
   Então é redirecionado para "/dashboard"
   ```

2. **Navegar para Competências**
   ```gherkin
   Quando clica no menu "Competências"
   Então visualiza lista de competências
   E vê competência "NOTAS - Tabelionato de Notas"
   ```

3. **Acessar Gestão de Séries**
   ```gherkin
   Quando clica em "NOTAS - Tabelionato de Notas"
   E clica na aba "Séries"
   Então visualiza página de séries vazia
   E vê mensagem "Nenhuma série cadastrada"
   E vê botão "Criar Primeira Série"
   ```

4. **Abrir Formulário de Criação**
   ```gherkin
   Quando clica em "Criar Primeira Série"
   Então modal de criação abre
   E título é "Nova Série"
   E todos os campos estão vazios
   ```

5. **Preencher Formulário**
   ```gherkin
   Quando preenche "Código" com "SEDE"
   E preenche "Nome" com "Série Principal"
   E preenche "Descrição" com "Acervo principal do cartório"
   E seleciona "Tipo" como "SEDE"
   E marca checkbox "Marcar como série padrão"
   E seleciona cor "#4CAF50"
   ```

6. **Submeter Formulário**
   ```gherkin
   Quando clica em "Salvar"
   Então vê loading "Salvando..."
   E aguarda 1-2 segundos
   E modal fecha
   E vê toast de sucesso "Série criada com sucesso"
   ```

7. **Validar Série Criada**
   ```gherkin
   Então lista de séries exibe 1 item
   E série "SEDE" está visível
   E badge "PADRÃO" está presente
   E badge "Ativo" em verde está presente
   E estatísticas mostram "0 livros"
   ```

### Resultado Esperado
- Série criada com sucesso
- Visível na listagem
- Marcada como padrão
- Status ativo

### Screenshots
- [ ] Tela vazia de séries
- [ ] Modal de criação preenchido
- [ ] Lista com série criada

---

## CN-E2E02: Criar Múltiplas Séries

### Objetivo
Validar criação sequencial de múltiplas séries.

### Passos Resumidos

1. Criar série "SEDE" (padrão)
2. Criar série "DISTRITO"
3. Criar série "ARQUIVO"
4. Validar que todas aparecem na lista
5. Validar contadores: 3 total, 3 ativas, 0 inativas

### Validações Específicas
```gherkin
E lista exibe 3 séries
E contador mostra "3 séries ativas"
E apenas "SEDE" tem badge "PADRÃO"
E todas têm badge "Ativo"
```

---

## CN-E2E03: Editar Série Existente

### Objetivo
Validar edição de dados de uma série.

### Passos

1. **Abrir Edição**
   ```gherkin
   Dado que série "SEDE" existe
   Quando hover em série "SEDE"
   E clica no botão "Editar" (ícone lápis)
   Então modal de edição abre
   E título é "Editar Série"
   E campos estão preenchidos com dados atuais
   ```

2. **Modificar Dados**
   ```gherkin
   Quando altera "Nome" para "Sede Principal - Atualizado"
   E altera "Descrição" para "Nova descrição"
   E altera cor para "#FF5722"
   E campo "Código" está readonly/disabled
   ```

3. **Salvar Alterações**
   ```gherkin
   Quando clica em "Atualizar"
   Então modal fecha
   E toast de sucesso aparece
   E série exibe novo nome "Sede Principal - Atualizado"
   E cor da borda é "#FF5722"
   ```

### Validações
- Código permanece inalterado
- Demais campos atualizados
- Toast de confirmação exibido

---

## CN-E2E04: Alternar Série Padrão

### Objetivo
Validar que ao marcar nova série como padrão, a anterior é desmarcada.

### Passos

1. **Estado Inicial**
   ```gherkin
   Dado que série "SEDE" é padrão
   E série "DISTRITO" não é padrão
   ```

2. **Editar DISTRITO**
   ```gherkin
   Quando edita série "DISTRITO"
   E marca checkbox "Marcar como série padrão"
   E salva
   ```

3. **Validar Mudança**
   ```gherkin
   Então série "DISTRITO" exibe badge "PADRÃO"
   E série "SEDE" não exibe badge "PADRÃO"
   E apenas 1 série tem badge "PADRÃO"
   ```

---

## CN-E2E05: Criar Série Tipo DISTRITO Completa

### Objetivo
Validar criação com campos específicos de DISTRITO.

### Passos

1. **Selecionar Tipo DISTRITO**
   ```gherkin
   Quando cria nova série
   E seleciona tipo "DISTRITO"
   Então campos adicionais aparecem:
     - "Nome do Distrito"
     - "Data de Anexação"
     - "Portaria/Decreto"
   ```

2. **Preencher Campos Específicos**
   ```gherkin
   Quando preenche "Código" com "DIST-VILA-NOVA"
   E preenche "Nome" com "Distrito de Vila Nova"
   E preenche "Nome do Distrito" com "Vila Nova"
   E seleciona "Data de Anexação" como "20/05/2010"
   E preenche "Portaria/Decreto" com "Portaria CNJ 123/2010"
   E salva
   ```

3. **Validar Série Criada**
   ```gherkin
   Então série "DIST-VILA-NOVA" é criada
   E ao visualizar detalhes, campos específicos estão salvos
   ```

---

## CN-E2E06: Criar Série Tipo INCORPORADO

### Objetivo
Validar criação com campos de acervo incorporado.

### Passos

1. **Preencher Dados de Incorporação**
   ```gherkin
   Quando seleciona tipo "INCORPORADO"
   E preenche "Cartório de Origem" com "2º Ofício de Notas"
   E preenche "CNS de Origem" com "654321"
   E seleciona "Data de Incorporação" como "15/08/2022"
   E preenche "Motivo" com "Extinção por aposentadoria"
   ```

### Validações
- Campos obrigatórios validados
- Metadata salva corretamente

---

## CN-E2E07: Desativar Série Sem Restrições

### Objetivo
Validar desativação de série que pode ser desativada.

### Passos

1. **Iniciar Desativação**
   ```gherkin
   Dado que série "ARQUIVO" não tem livros abertos
   E existem outras séries ativas
   Quando hover em série "ARQUIVO"
   E clica em botão "Desativar"
   Então modal de confirmação abre
   ```

2. **Confirmar Desativação**
   ```gherkin
   Quando preenche "Motivo" com "Arquivamento temporário"
   E clica em "Confirmar Desativação"
   Então modal fecha
   E toast "Série desativada com sucesso" aparece
   E série exibe badge "Inativo" (cinza)
   E botão muda para "Ativar"
   ```

---

## CN-E2E08: Tentar Desativar Série com Livros Abertos

### Objetivo
Validar que série com livros abertos não pode ser desativada.

### Pré-condições
- Série "SEDE" possui 2 livros abertos

### Passos

1. **Tentar Desativar**
   ```gherkin
   Quando clica em "Desativar" na série "SEDE"
   E confirma no modal
   Então vê mensagem de erro
   E alert vermelho aparece
   E mensagem diz "Esta série possui 2 livros abertos"
   E lista os livros:
     - Livro de Notas 001
     - Livro de Notas 002
   ```

2. **Validar Bloqueio**
   ```gherkin
   E série permanece ativa
   E botão "Confirmar" está desabilitado
   E tooltip explica "Encerre ou transfira os livros antes"
   ```

---

## CN-E2E09: Reativar Série Inativa

### Objetivo
Validar reativação de série desativada.

### Passos

```gherkin
Dado que série "ARQUIVO" está inativa
Quando clica em "Ativar"
Então modal de confirmação abre (simples)
Quando confirma
Então série é reativada
E badge muda para "Ativo" (verde)
E botão muda para "Desativar"
```

---

## CN-E2E10: Transferir Livros Entre Séries

### Objetivo
Validar fluxo completo de transferência de livros.

### Passos

1. **Acessar Transferência**
   ```gherkin
   Dado que série "SEDE" possui 5 livros
   E série "DISTRITO" possui 2 livros
   Quando acessa menu "Séries > Transferência"
   Então página de transferência abre
   ```

2. **Selecionar Origem**
   ```gherkin
   Quando seleciona "Série de Origem" como "SEDE"
   Então lista de livros da SEDE é exibida
   E vê 5 livros disponíveis
   ```

3. **Selecionar Livros**
   ```gherkin
   Quando marca checkbox do livro "Notas 001"
   E marca checkbox do livro "Notas 002"
   Então contador mostra "2 de 5 livros selecionados"
   ```

4. **Definir Destino**
   ```gherkin
   Quando seleciona "Série de Destino" como "DISTRITO"
   E preenche "Motivo" com "Reorganização do acervo"
   E marca "Manter numeração"
   ```

5. **Revisar e Confirmar**
   ```gherkin
   Quando clica em "Transferir"
   Então modal de resumo aparece
   E mostra:
     - Origem: SEDE
     - Destino: DISTRITO
     - 2 livros
   E lista os livros
   Quando confirma
   Então transferência é executada
   E toast de sucesso aparece
   ```

6. **Validar Resultado**
   ```gherkin
   Quando retorna para lista de séries
   Então série "SEDE" mostra "3 livros" (era 5)
   E série "DISTRITO" mostra "4 livros" (era 2)
   ```

---

## CN-E2E11: Transferir Todos os Livros

### Objetivo
Validar opção de selecionar todos os livros.

### Passos

```gherkin
Quando seleciona origem "DISTRITO"
E clica em checkbox "Selecionar Todos"
Então todos os 4 livros são marcados
E contador mostra "4 de 4 livros selecionados"
```

---

## CN-E2E12: Selecionar Série de Trabalho

### Objetivo
Validar seleção de série para operações.

### Contexto
Usuário vai criar um novo livro e precisa escolher a série.

### Passos

1. **Iniciar Criação de Livro**
   ```gherkin
   Quando acessa "Livros > Novo Livro"
   E competência tem múltiplas séries
   Então seletor de série aparece
   ```

2. **Escolher Série**
   ```gherkin
   Quando dropdown de série é aberto
   Então vê lista de séries ativas:
     - SEDE [PADRÃO]
     - DISTRITO
     - INC-2OFICIO
   E série "SEDE" está pré-selecionada (padrão)
   ```

3. **Selecionar Outra Série**
   ```gherkin
   Quando seleciona "DISTRITO"
   E marca "Lembrar minha escolha"
   E continua criação do livro
   Então livro é criado na série "DISTRITO"
   ```

4. **Validar Preferência Salva**
   ```gherkin
   Quando cria outro livro posteriormente
   Então "DISTRITO" já vem selecionado
   ```

---

## CN-E2E13: Filtrar Séries por Status

### Objetivo
Validar filtros de status.

### Passos

```gherkin
Dado que há 4 séries ativas e 1 inativa
Quando seleciona filtro "Apenas Ativas"
Então exibe 4 séries
E nenhuma série inativa aparece

Quando seleciona filtro "Apenas Inativas"
Então exibe 1 série
E série "ARQUIVO" (inativa) aparece

Quando seleciona filtro "Todas"
Então exibe 5 séries
```

---

## CN-E2E14: Buscar Série por Texto

### Objetivo
Validar busca textual.

### Passos

```gherkin
Quando digita "distrito" no campo de busca
Então apenas série "DISTRITO" aparece
E contador mostra "1 resultado"

Quando digita "vila nova"
Então série "DIST-VILA-NOVA" aparece (busca no nome)

Quando limpa busca
Então todas as séries voltam a aparecer
```

---

## CN-E2E15: Validar Código Duplicado

### Objetivo
Validar erro de código duplicado.

### Passos

```gherkin
Dado que série "SEDE" já existe
Quando tenta criar nova série com código "SEDE"
E preenche demais campos
E clica em "Salvar"
Então erro aparece
E mensagem diz "Código já utilizado nesta competência"
E campo "Código" fica destacado em vermelho
E modal não fecha
```

---

## CN-E2E16: Validar Campos Obrigatórios

### Objetivo
Validar validações de formulário.

### Passos

```gherkin
Quando abre formulário de criação
E clica diretamente em "Salvar" sem preencher
Então 3 campos ficam em vermelho:
  - Código
  - Nome
  - Tipo
E mensagens de erro aparecem abaixo dos campos
E modal não fecha
E botão "Salvar" permanece habilitado

Quando preenche "Código"
Então erro do campo "Código" desaparece
E outros 2 erros permanecem
```

---

## CN-E2E17: Jornada Completa de Gestão de Acervo

### Objetivo
Validar fluxo completo end-to-end de gestão de séries.

### Jornada

1. **Setup Inicial**
   - Login como administrador
   - Criar competência NOTAS

2. **Criar Estrutura de Séries**
   - Criar série SEDE (padrão)
   - Criar série DISTRITO com dados completos
   - Criar série ARQUIVO
   - Validar 3 séries criadas

3. **Criar Livros em Séries Diferentes**
   - Criar 3 livros na SEDE
   - Criar 2 livros no DISTRITO
   - Validar estatísticas atualizadas

4. **Reorganizar Acervo**
   - Transferir 1 livro de SEDE para DISTRITO
   - Validar transferência no histórico
   - Validar estatísticas atualizadas

5. **Desativar Série Antiga**
   - Desativar série ARQUIVO
   - Validar que ficou inativa
   - Validar filtros

6. **Alternar Padrão**
   - Mudar série padrão para DISTRITO
   - Validar que SEDE foi desmarcada

7. **Validação Final**
   - Buscar séries
   - Filtrar por status
   - Validar todos os dados

### Duração Estimada
~5-7 minutos

### Validações Finais
```gherkin
Então competência possui:
  - 2 séries ativas (SEDE, DISTRITO)
  - 1 série inativa (ARQUIVO)
  - DISTRITO é a série padrão
  - Total de 5 livros
  - 1 transferência registrada no histórico
```

---

## Configuração de Ambiente E2E

### Pré-requisitos
- Banco de dados de teste limpo
- Servidor backend rodando
- Servidor frontend rodando
- Seeds de dados básicos carregados

### Reset Entre Testes
```javascript
beforeEach(() => {
  // Limpar banco
  cy.task('db:seed:reset');

  // Limpar local storage
  cy.clearLocalStorage();

  // Limpar cookies
  cy.clearCookies();
});
```

---

## Métricas de Sucesso

### Critérios de Aceitação
- [ ] 100% dos cenários críticos passando
- [ ] Todos os fluxos principais validados
- [ ] Performance adequada (< 3s por operação)
- [ ] Screenshots de evidência capturados
- [ ] Vídeos de falhas gravados

### Performance Esperada
- Criar série: < 2s
- Editar série: < 2s
- Listar séries: < 1s
- Transferir livros: < 3s

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Testing | Versão inicial com 17 cenários E2E |
