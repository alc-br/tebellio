# Cenarios de Teste - RF072 - E2E

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF072 - Validacao de Paginacao
**Camada:** E2E (End-to-End)
**Status:** Planejamento

---

## Informacoes Gerais

### Escopo
Testes de fluxo completo (frontend + backend) para validacao de paginacao em cenarios reais de uso.

### Tecnologias
- Cypress / Playwright
- Ambiente de teste com banco de dados real
- API backend real (nao mockada)

### Estrategia
Simular acoes reais de usuario, validando integracao completa entre UI e API.

---

## UC01 - Validar Insercao Simplex (E2E)

### CN01-E2E - Fluxo Completo de Upload Simplex

**Objetivo:** Validar upload de pagina em livro Simplex do inicio ao fim

**Pre-condicoes:**
- Usuario autenticado como operador
- Livro SIMPLEX "A-001" criado no sistema
- Nenhuma pagina inserida

**Passos:**
1. Acessar URL `/livros/LIV-001`
2. Clicar em botao "Adicionar Pagina"
3. Selecionar arquivo `pagina-001.jpg`
4. Verificar que campo "Tipo" esta como "FRENTE" e desabilitado
5. Clicar em "Enviar"
6. Aguardar upload e processamento
7. Verificar mensagem de sucesso
8. Verificar que pagina 1 aparece na listagem

**Resultado Esperado:**
- Upload concluido em < 5s
- Mensagem: "Pagina 1 inserida com sucesso"
- Tabela atualizada com linha da pagina 1
- Thumbnail da imagem visivel

**Dados de Teste:**
```json
{
  "arquivo": "test-data/pagina-simplex-001.jpg",
  "tamanho": "2MB",
  "formato": "JPEG"
}
```

---

### CN02-E2E - Upload Sequencial de 10 Paginas Simplex

**Objetivo:** Validar insercao de multiplas paginas em sequencia

**Pre-condicoes:**
- Livro SIMPLEX vazio
- 10 imagens preparadas (pagina-001.jpg a pagina-010.jpg)

**Passos:**
1. Loop de 1 a 10:
   - Clicar em "Adicionar Pagina"
   - Selecionar `pagina-00X.jpg`
   - Clicar em "Enviar"
   - Aguardar confirmacao
2. Verificar que todas as 10 paginas estao na listagem
3. Verificar numeracao sequencial (1-10)

**Resultado Esperado:**
- Todas as 10 paginas inseridas
- Numeracao correta (1 a 10)
- Sem lacunas
- Status do livro: "10 paginas"

**Metricas de Performance:**
- Tempo total: < 60s
- Tempo por upload: < 5s

---

### CN03-E2E - Tentativa de Inserir Verso em Simplex (Erro Esperado)

**Objetivo:** Validar que sistema bloqueia verso em livro Simplex

**Pre-condicoes:**
- Livro SIMPLEX

**Passos:**
1. Acessar livro
2. Tentar manipular DOM ou requisicao para forcar tipo "VERSO"
3. Enviar requisicao

**Resultado Esperado:**
- API retorna erro 400
- Mensagem: "Livro simplex nao aceita verso"
- Nenhuma pagina criada

**Nota:** Este cenario testa validacao do backend mesmo com UI alterada.

---

### CN04-E2E - Inserir Pagina em Posicao Especifica

**Objetivo:** Preencher lacuna em livro Simplex

**Pre-condicoes:**
- Livro SIMPLEX com paginas: 1, 2, 4, 5
- Pagina 3 faltante

**Passos:**
1. Acessar livro
2. Verificar indicador de lacuna na pagina 3
3. Clicar em "Inserir Pagina 3" (botao ao lado da lacuna)
4. Selecionar `pagina-003.jpg`
5. Verificar que numero esta pre-preenchido com "3"
6. Clicar em "Enviar"
7. Verificar que lacuna foi preenchida

**Resultado Esperado:**
- Pagina 3 inserida
- Sequencia completa: 1, 2, 3, 4, 5
- Indicador de lacuna removido
- Timeline visual atualizada

---

### CN05-E2E - Duplicidade Bloqueada

**Objetivo:** Sistema deve bloquear insercao de numero duplicado

**Pre-condicoes:**
- Livro com pagina 5 ja inserida

**Passos:**
1. Clicar em "Adicionar Pagina"
2. Selecionar imagem
3. Digitar manualmente numero "5" no campo
4. Clicar em "Enviar"
5. Verificar mensagem de erro

**Resultado Esperado:**
- Erro 409 (Conflict)
- Mensagem: "Pagina 5 ja existe"
- Sugestao de sobrescrever ou escolher outro numero
- Pagina original nao modificada

---

## UC02 - Validar Insercao Duplex (E2E)

### CN06-E2E - Fluxo Completo de Upload Duplex (Folha Completa)

**Objetivo:** Inserir frente e verso de uma folha em livro Duplex

**Pre-condicoes:**
- Usuario autenticado
- Livro DUPLEX "B-001" vazio

**Passos:**
1. Acessar livro `/livros/LIV-002`
2. Clicar em "Adicionar Pagina"
3. Selecionar tipo "FRENTE"
4. Selecionar `folha-01-frente.jpg`
5. Clicar em "Enviar"
6. Verificar mensagem "Pagina 1 inserida"
7. Verificar indicador "Folha 1: Verso pendente"
8. Clicar em "Adicionar Verso" no card da folha 1
9. Selecionar `folha-01-verso.jpg`
10. Clicar em "Enviar"
11. Verificar mensagem "Pagina 2 inserida"
12. Verificar card da folha 1 agora mostra "Completa"

**Resultado Esperado:**
- Folha 1 completa (paginas 1 e 2)
- Card visual mostrando frente e verso lado a lado
- Badge "Completa" no card
- Proxima insercao aguarda folha 2 frente

---

### CN07-E2E - Bloqueio de Verso sem Frente

**Objetivo:** Sistema bloqueia verso se frente nao foi inserida

**Pre-condicoes:**
- Livro DUPLEX vazio

**Passos:**
1. Acessar livro
2. Clicar em "Adicionar Pagina"
3. Selecionar tipo "VERSO"
4. Selecionar folha "1"
5. Verificar que botao "Enviar" esta desabilitado
6. Verificar mensagem de erro abaixo do campo

**Resultado Esperado:**
- Botao "Enviar" desabilitado
- Mensagem: "A folha 1 nao possui frente. Insira a frente primeiro."
- Upload nao permitido

---

### CN08-E2E - Marcar Verso como Branco

**Objetivo:** Permitir usuario marcar verso como em branco

**Pre-condicoes:**
- Livro DUPLEX
- Folha 1 com frente ja inserida

**Passos:**
1. Acessar livro
2. Clicar em "Adicionar Verso" no card da folha 1
3. Marcar checkbox "Verso em branco"
4. Verificar que campo de arquivo esta desabilitado
5. Digitar justificativa: "Verso original em branco"
6. Clicar em "Enviar"
7. Verificar que verso foi criado
8. Verificar card da folha exibe "Verso em Branco"

**Resultado Esperado:**
- Pagina 2 criada sem imagem
- Status: EM_BRANCO
- Card visual mostra icone de documento em branco
- Folha 1 marcada como completa

---

### CN09-E2E - Sequencia de 5 Folhas Duplex

**Objetivo:** Validar numeracao correta em multiplas folhas

**Pre-condicoes:**
- Livro DUPLEX vazio
- 10 imagens (5 frentes + 5 versos)

**Passos:**
1. Loop de 1 a 5 (folhas):
   - Inserir FRENTE da folha X
   - Verificar numero calculado correto (impar)
   - Inserir VERSO da folha X
   - Verificar numero calculado correto (par)
2. Verificar listagem completa

**Resultado Esperado:**
- 5 folhas completas
- 10 paginas totais
- Numeracao:
  - Folha 1: paginas 1, 2
  - Folha 2: paginas 3, 4
  - Folha 3: paginas 5, 6
  - Folha 4: paginas 7, 8
  - Folha 5: paginas 9, 10
- Todas folhas com status "COMPLETA"

---

### CN10-E2E - Workflow Misto (Folhas Completas + Verso Branco)

**Objetivo:** Testar combinacao de folhas normais e com verso branco

**Pre-condicoes:**
- Livro DUPLEX vazio

**Passos:**
1. Inserir folha 1 completa (frente + verso)
2. Inserir folha 2: frente + verso branco
3. Inserir folha 3 completa (frente + verso)
4. Verificar estado final

**Resultado Esperado:**
- Folha 1: Completa (pag 1, 2)
- Folha 2: Completa (pag 3, 4 - verso branco)
- Folha 3: Completa (pag 5, 6)
- Total: 3 folhas, 6 paginas
- 1 verso marcado como branco

---

## UC03 - Detectar Lacunas de Paginacao (E2E)

### CN11-E2E - Gerar Relatorio de Integridade

**Objetivo:** Usuario acessa relatorio de integridade e visualiza lacunas

**Pre-condicoes:**
- Livro SIMPLEX com paginas: 1, 2, 4, 5, 7, 8
- Lacunas: 3, 6

**Passos:**
1. Acessar livro
2. Clicar em menu "..." (opcoes)
3. Clicar em "Validar Integridade"
4. Aguardar processamento
5. Verificar dashboard exibido

**Resultado Esperado:**
- Status: "INCONSISTENTE"
- Resumo:
  - Total de paginas: 6
  - Paginas faltantes: 2
- Detalhes:
  - Pagina 3: FALTANTE
  - Pagina 6: FALTANTE
- Botao "Corrigir" disponivel em cada lacuna

**Tempo de Processamento:** < 2s

---

### CN12-E2E - Filtrar Lacunas por Tipo

**Objetivo:** Usuario filtra lacunas no dashboard

**Pre-condicoes:**
- Relatorio de integridade carregado
- Lacunas mistas: 2 faltantes, 1 duplicidade

**Passos:**
1. Verificar que dashboard mostra 3 lacunas
2. Clicar em filtro "Faltantes"
3. Verificar que lista mostra apenas 2 itens
4. Clicar em filtro "Duplicidades"
5. Verificar que lista mostra apenas 1 item
6. Clicar em filtro "Todos"
7. Verificar que lista mostra 3 itens

**Resultado Esperado:**
- Filtro funciona corretamente
- Contadores atualizados
- Transicao suave (animacao)

---

### CN13-E2E - Timeline Visual de Paginacao

**Objetivo:** Visualizar linha do tempo com lacunas destacadas

**Pre-condicoes:**
- Livro com lacunas

**Passos:**
1. Acessar dashboard de integridade
2. Rolar ate secao "Timeline"
3. Verificar visualizacao grafica

**Resultado Esperado:**
```
[1-OK] [2-OK] [3-FALTA] [4-OK] [5-OK] [6-FALTA] [7-OK] [8-OK]
```
- Paginas existentes: verde
- Paginas faltantes: vermelho
- Tooltip ao passar mouse
- Clique em lacuna abre correcao

---

### CN14-E2E - Exportar Relatorio PDF

**Objetivo:** Usuario exporta relatorio de integridade como PDF

**Pre-condicoes:**
- Relatorio de integridade exibido

**Passos:**
1. Clicar em botao "Exportar PDF"
2. Aguardar geracao
3. Verificar download automatico

**Resultado Esperado:**
- Arquivo `integridade-LIV-001.pdf` baixado
- PDF contem:
  - Cabecalho com dados do livro
  - Resumo de integridade
  - Lista de lacunas
  - Data de geracao
- Tamanho: < 500KB

---

### CN15-E2E - Badge de Alerta no Menu

**Objetivo:** Livro com lacunas exibe badge de alerta

**Pre-condicoes:**
- Livro com 3 lacunas detectadas

**Passos:**
1. Acessar pagina inicial
2. Verificar lista de livros
3. Localizar livro "A-001"

**Resultado Esperado:**
- Card do livro exibe icone de alerta
- Badge vermelho com numero "3"
- Tooltip: "3 inconsistencias detectadas"
- Cor diferenciada no card

---

## UC04 - Corrigir Sequencia de Paginas (E2E)

### CN16-E2E - Wizard de Correcao: Inserir Pagina

**Objetivo:** Usuario corrige lacuna inserindo imagem

**Pre-condicoes:**
- Livro com pagina 5 faltante

**Passos:**
1. Acessar dashboard de integridade
2. Clicar em "Corrigir" na lacuna da pagina 5
3. Wizard abre - Passo 1: Tipo de Correcao
4. Selecionar "Inserir imagem da pagina"
5. Clicar em "Proximo"
6. Passo 2: Dados
7. Selecionar `pagina-005-recuperada.jpg`
8. Clicar em "Proximo"
9. Passo 3: Confirmacao
10. Verificar resumo
11. Clicar em "Aplicar Correcao"
12. Aguardar processamento
13. Verificar mensagem de sucesso

**Resultado Esperado:**
- Pagina 5 inserida
- Lacuna removida do relatorio
- Dashboard atualizado automaticamente
- Registro de auditoria criado

---

### CN17-E2E - Wizard de Correcao: Marcar Branco

**Objetivo:** Usuario marca pagina faltante como branco

**Pre-condicoes:**
- Livro DUPLEX com verso da folha 3 faltante

**Passos:**
1. Acessar correcao da lacuna
2. Selecionar "Marcar como pagina em branco"
3. Avancar
4. Digitar justificativa: "Verso sem conteudo no original"
5. Confirmar
6. Aplicar correcao

**Resultado Esperado:**
- Pagina 6 criada com status EM_BRANCO
- Folha 3 marcada como completa
- Lacuna removida
- Auditoria com justificativa registrada

---

### CN18-E2E - Confirmacao de Renumeracao

**Objetivo:** Sistema solicita confirmacao antes de renumerar

**Pre-condicoes:**
- Livro com 20 paginas
- Decisao de remover pagina 10

**Passos:**
1. Iniciar wizard de correcao
2. Selecionar "Renumerar paginas subsequentes"
3. Preencher: a partir de 11, ajuste -1
4. Clicar em "Proximo"
5. Verificar dialog de confirmacao

**Resultado Esperado:**
- Dialog com aviso:
  - "Esta operacao ira renumerar 10 paginas"
  - "Paginas 11-20 serao renumeradas para 10-19"
  - "Esta acao nao pode ser desfeita"
- Botoes: "Cancelar" e "Confirmar Renumeracao"
- Botao confirmar em cor de alerta (vermelho)

---

### CN19-E2E - Historico de Auditorias

**Objetivo:** Usuario visualiza historico de correcoes

**Pre-condicoes:**
- Livro com 3 correcoes auditadas

**Passos:**
1. Acessar livro
2. Clicar em aba "Auditoria"
3. Verificar listagem

**Resultado Esperado:**
- Lista com 3 registros
- Cada registro mostra:
  - Data e hora
  - Usuario responsavel
  - Tipo de correcao
  - Pagina afetada
  - Justificativa
- Ordenado por data (mais recente primeiro)
- Opcao de filtrar por tipo

---

### CN20-E2E - Correcao em Lote

**Objetivo:** Usuario corrige multiplas lacunas de uma vez

**Pre-condicoes:**
- Livro com 5 lacunas

**Passos:**
1. Acessar dashboard de integridade
2. Selecionar checkbox de 3 lacunas
3. Clicar em "Corrigir Selecionadas"
4. Para cada lacuna, definir tipo de correcao
5. Clicar em "Aplicar Todas"
6. Verificar barra de progresso

**Resultado Esperado:**
- Barra de progresso: 0% -> 33% -> 66% -> 100%
- Mensagem: "Corrigindo 1 de 3", "2 de 3", "3 de 3"
- Lista atualizada em tempo real
- Ao final: "3 correcoes aplicadas com sucesso"
- Dashboard atualizado

**Tempo de Processamento:** < 15s para 3 correcoes

---

## Cenarios de Performance

### CN21-E2E - Upload de 50 Paginas (Stress Test)

**Objetivo:** Validar comportamento do sistema com volume alto

**Pre-condicoes:**
- Livro SIMPLEX vazio
- 50 imagens preparadas

**Passos:**
1. Script automatizado para inserir 50 paginas
2. Monitorar tempo de resposta
3. Verificar uso de memoria

**Resultado Esperado:**
- Todas as 50 paginas inseridas
- Tempo medio por upload: < 5s
- Tempo total: < 5min
- Sem erro de timeout
- Memoria do navegador estavel

---

### CN22-E2E - Relatorio de Integridade em Livro Grande

**Objetivo:** Validar performance de analise em livro com 500 paginas

**Pre-condicoes:**
- Livro com 500 paginas e 10 lacunas

**Passos:**
1. Clicar em "Validar Integridade"
2. Medir tempo de processamento
3. Verificar resultado

**Resultado Esperado:**
- Analise concluida em < 10s
- Relatorio correto
- 10 lacunas identificadas
- Interface responsiva durante processamento

---

## Cenarios de Responsividade

### CN23-E2E - Fluxo Mobile (Tablet)

**Objetivo:** Validar funcionamento em tablet (768px)

**Pre-condicoes:**
- Viewport: 768x1024

**Passos:**
1. Acessar sistema via tablet
2. Executar fluxo de upload
3. Executar fluxo de correcao

**Resultado Esperado:**
- Layout adaptado
- Botoes em tamanho touch-friendly
- Formularios funcionais
- Nenhum elemento cortado

---

### CN24-E2E - Fluxo Mobile (Smartphone)

**Objetivo:** Validar funcionamento em smartphone (375px)

**Pre-condicoes:**
- Viewport: 375x667

**Passos:**
1. Acessar via smartphone
2. Realizar upload de 1 pagina
3. Visualizar integridade

**Resultado Esperado:**
- Layout em coluna unica
- Menu hamburger funcional
- Upload funcional
- Timeline com scroll horizontal

---

## Cenarios de Seguranca

### CN25-E2E - Upload sem Autenticacao

**Objetivo:** Validar que upload e bloqueado sem login

**Pre-condicoes:**
- Usuario nao autenticado

**Passos:**
1. Tentar acessar `/livros/LIV-001/upload` diretamente
2. Verificar redirecionamento

**Resultado Esperado:**
- Redirect para `/login`
- Mensagem: "Autenticacao necessaria"
- Upload nao permitido

---

### CN26-E2E - Upload com Permissao Insuficiente

**Objetivo:** Validar restricao por permissao

**Pre-condicoes:**
- Usuario logado como "VISUALIZADOR" (sem permissao de escrita)

**Passos:**
1. Acessar livro
2. Verificar que botao "Adicionar Pagina" nao aparece
3. Tentar POST direto via API

**Resultado Esperado:**
- Botao nao exibido na UI
- API retorna 403 (Forbidden)
- Mensagem: "Permissao negada"

---

## Cenarios de Recuperacao de Erro

### CN27-E2E - Erro de Rede Durante Upload

**Objetivo:** Validar comportamento com falha de conexao

**Pre-condicoes:**
- Simular queda de rede (DevTools offline)

**Passos:**
1. Iniciar upload
2. Durante upload, simular offline
3. Verificar comportamento

**Resultado Esperado:**
- Mensagem de erro clara
- Opcao de "Tentar Novamente"
- Upload nao criado parcialmente
- Estado consistente

---

### CN28-E2E - Arquivo Invalido

**Objetivo:** Validar rejeicao de arquivo nao-imagem

**Pre-condicoes:**
- Arquivo `documento.pdf` preparado

**Passos:**
1. Tentar fazer upload de PDF
2. Verificar validacao

**Resultado Esperado:**
- Upload bloqueado
- Mensagem: "Formato invalido. Aceito: JPG, PNG, TIFF"
- Nenhum dado enviado ao backend

---

## Matriz de Cobertura

| Caso de Uso | Cenarios E2E | Fluxos Testados |
|-------------|--------------|-----------------|
| UC01 | CN01-CN05 | Upload Simplex, validacoes, erros |
| UC02 | CN06-CN10 | Upload Duplex, verso branco, sequencia |
| UC03 | CN11-CN15 | Integridade, filtros, timeline, export |
| UC04 | CN16-CN20 | Wizard correcao, auditoria, lote |
| Performance | CN21-CN22 | Stress test, livro grande |
| Responsivo | CN23-CN24 | Tablet, smartphone |
| Seguranca | CN25-CN26 | Autenticacao, permissao |
| Erro | CN27-CN28 | Rede, arquivo invalido |

**Total:** 28 cenarios E2E

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
