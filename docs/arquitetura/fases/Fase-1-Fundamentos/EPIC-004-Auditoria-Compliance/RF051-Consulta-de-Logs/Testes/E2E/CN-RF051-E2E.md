# Cenarios de Teste E2E - RF051

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF051 - Consulta de Logs
**Framework:** Cypress
**Casos de Uso:** UC01, UC02, UC03, UC04, UC05

---

## Indice

- [Fluxos Ponta-a-Ponta](#fluxos-ponta-a-ponta)
- [Jornadas de Usuario](#jornadas-de-usuario)
- [Integracao Backend-Frontend](#integracao-backend-frontend)
- [Testes de Regressao](#testes-de-regressao)

---

## Fluxos Ponta-a-Ponta

### CN-E2E-001: Jornada Completa de Consulta
**UC Relacionado:** UC01
**Prioridade:** Alta
**Tipo:** Happy Path

**Pre-condicoes:**
- Sistema em execucao (backend + frontend)
- Usuario admin cadastrado
- Banco com logs de teste

**Passos:**
1. Usuario acessa /login
2. Faz login com credenciais validas
3. Navega para /auditoria/logs
4. Sistema exibe tela de consulta
5. Logs das ultimas 24h carregados automaticamente
6. Tabela exibe 20 registros
7. Paginacao funcional

**Resultado Esperado:**
- Login bem-sucedido
- Redirecionamento correto
- Tela carregada sem erros
- Dados exibidos corretamente
- Interacoes respondem adequadamente

**Dados de Teste:**
- Usuario: admin@cartorio.com
- Senha: Admin@123

---

### CN-E2E-002: Aplicar Filtros e Visualizar Resultado
**UC Relacionado:** UC01
**Prioridade:** Alta
**Tipo:** Funcional

**Pre-condicoes:**
- Usuario logado
- Na tela de logs

**Passos:**
1. Usuario seleciona "Status: ERROR" no filtro
2. Clica em "Pesquisar"
3. Sistema exibe loading overlay
4. Tabela atualizada com apenas logs de erro
5. Badge mostra "1 filtro ativo"
6. URL atualizada com query param ?status=ERROR

**Resultado Esperado:**
- Filtro aplicado corretamente
- Apenas logs com status ERROR exibidos
- UI reflete estado dos filtros
- Deep linking funcional

**Validacoes:**
- Verificar que todos os registros tem badge "ERROR"
- Contagem de registros coerente
- Paginacao recalculada

---

### CN-E2E-003: Visualizar Detalhe do Log
**UC Relacionado:** UC02
**Prioridade:** Alta
**Tipo:** Funcional

**Pre-condicoes:**
- Usuario na tela de logs
- Logs carregados

**Passos:**
1. Usuario clica na primeira linha da tabela
2. Modal de detalhe abre
3. Todas as secoes exibidas:
   - Cabecalho com timestamp e status
   - Usuario e Sessao
   - Acao e Recurso
   - Dados Alterados (tabs)
   - Metadados
4. Usuario alterna entre tabs de visualizacao
5. Usuario clica em "Proximo"
6. Modal atualiza para proximo log
7. Usuario fecha modal com ESC

**Resultado Esperado:**
- Modal abre suavemente
- Dados completos exibidos
- Tabs funcionam corretamente
- Navegacao entre logs funcional
- Modal fecha ao pressionar ESC

---

### CN-E2E-004: Exportar Logs em CSV
**UC Relacionado:** UC03
**Prioridade:** Alta
**Tipo:** Funcional

**Pre-condicoes:**
- Usuario logado com permissao AUDIT_EXPORT
- Logs disponiveis

**Passos:**
1. Usuario clica em "Exportar"
2. Dialog de exportacao abre
3. Usuario seleciona formato "CSV"
4. Usuario seleciona campos: timestamp, user, action, status
5. Usuario clica em "Exportar"
6. Dialog fecha
7. Toast "Exportacao iniciada" exibido
8. Aguarda processamento (simular delay)
9. Toast "Exportacao concluida. Clique para baixar"
10. Usuario clica no toast
11. Arquivo CSV baixado

**Resultado Esperado:**
- Dialog funcional
- Exportacao processada
- Arquivo baixado corretamente
- Nome do arquivo: logs-export-[timestamp].csv
- Conteudo CSV valido

**Validacoes:**
- Arquivo existe no diretorio de downloads
- Header CSV correto
- Numero de linhas = numero de registros exportados
- Dados coerentes com filtros aplicados

---

### CN-E2E-005: Busca Rapida por Usuario
**UC Relacionado:** UC01 - FA01
**Prioridade:** Media
**Tipo:** Funcional

**Pre-condicoes:**
- Usuario logado
- Logs carregados

**Passos:**
1. Usuario digita "Joao" no campo de busca rapida
2. Sistema aguarda debounce (500ms)
3. Request enviado com search=Joao
4. Tabela atualizada
5. Apenas logs de "Joao Silva" exibidos
6. Usuario clica no "X" para limpar busca
7. Tabela volta ao estado inicial

**Resultado Esperado:**
- Debounce funcional
- Busca retorna resultados corretos
- Limpar busca restaura estado

---

### CN-E2E-006: Salvar e Aplicar Filtro
**UC Relacionado:** UC05
**Prioridade:** Media
**Tipo:** Funcional

**Pre-condicoes:**
- Usuario logado
- Filtros configurados

**Passos:**
1. Usuario seleciona filtros:
   - Status: ERROR
   - Acao: UPDATE, DELETE
2. Usuario clica em "Salvar Filtro"
3. Dialog abre
4. Usuario preenche:
   - Nome: "Erros em Atualizacoes"
   - Descricao: "Logs de erro em updates e deletes"
   - Cor: Vermelho (#FF0000)
5. Usuario clica em "Salvar"
6. Toast "Filtro salvo com sucesso"
7. Usuario limpa filtros
8. Usuario abre menu "Filtros Salvos"
9. Usuario seleciona "Erros em Atualizacoes"
10. Filtros aplicados automaticamente
11. Tabela atualizada

**Resultado Esperado:**
- Filtro salvo no banco
- Disponivel no menu
- Reaplicacao funcional
- Filtros restaurados corretamente

---

### CN-E2E-007: Visualizar Historico de Recurso
**UC Relacionado:** UC04
**Prioridade:** Media
**Tipo:** Funcional

**Pre-condicoes:**
- Usuario logado
- Log de um recurso aberto no modal

**Passos:**
1. Usuario clica em "Ver Historico" no modal de detalhe
2. Sistema redireciona para /auditoria/historico/livro/[id]
3. Timeline de alteracoes exibida
4. Eventos ordenados cronologicamente (mais antigo no topo)
5. Usuario clica em duas versoes para comparar
6. Diff visual exibido
7. Campos alterados destacados

**Resultado Esperado:**
- Redirecionamento correto
- Timeline carregada
- Comparacao funcional
- Diff visual claro

---

### CN-E2E-008: Paginacao Completa
**UC Relacionado:** UC01
**Prioridade:** Media
**Tipo:** Funcional

**Pre-condicoes:**
- Usuario logado
- > 20 logs disponiveis

**Passos:**
1. Usuario na primeira pagina
2. Botao "Anterior" desabilitado
3. Usuario clica em "Proxima"
4. Pagina 2 carregada
5. URL atualizada ?page=2
6. Botao "Anterior" habilitado
7. Usuario seleciona page_size=50
8. Tabela recarrega com 50 registros
9. Numero de paginas recalculado
10. Usuario clica em "Ultima"
11. Ultima pagina carregada
12. Botao "Proxima" desabilitado

**Resultado Esperado:**
- Navegacao fluida entre paginas
- Botoes habilitados/desabilitados corretamente
- URL sempre sincronizada
- Page size funcional
- Scroll para topo ao mudar pagina

---

### CN-E2E-009: Ordenacao de Colunas
**UC Relacionado:** UC01
**Prioridade:** Media
**Tipo:** Funcional

**Pre-condicoes:**
- Usuario logado
- Logs carregados

**Passos:**
1. Usuario clica no header "Usuario"
2. Icone de ordenacao muda para ASC (↑)
3. Tabela reordenada alfabeticamente
4. URL atualizada ?sort_by=user_name&sort_order=asc
5. Usuario clica novamente em "Usuario"
6. Icone muda para DESC (↓)
7. Tabela reordenada inversamente
8. Usuario clica terceira vez
9. Ordenacao removida
10. Tabela volta ao default (timestamp DESC)

**Resultado Esperado:**
- Ciclo de ordenacao funcional (none -> asc -> desc -> none)
- Dados reordenados corretamente
- UI reflete estado de ordenacao
- URL sincronizada

---

## Jornadas de Usuario

### CN-E2E-010: Jornada do Auditor - Investigacao de Erro
**UC Relacionado:** UC01, UC02, UC04
**Prioridade:** Alta
**Tipo:** Jornada Completa

**Historia:**
Auditor recebeu notificacao de erros no sistema e precisa investigar.

**Passos:**
1. Auditor faz login
2. Navega para logs
3. Aplica filtro rapido "Erros Hoje"
4. Identifica erro recorrente no usuario "Pedro Costa"
5. Clica no log de erro
6. Analisa detalhes:
   - Erro: "Falha ao atualizar livro"
   - Recurso: Livro 002
   - Timestamp: 2 horas atras
7. Clica em "Ver Historico"
8. Analisa timeline do Livro 002
9. Identifica que erro ocorre sempre que Pedro tenta fechar livro
10. Copia JSON do log
11. Abre ticket de suporte com informacoes

**Resultado Esperado:**
- Auditor consegue investigar problema de ponta a ponta
- Todas as informacoes necessarias disponiveis
- Fluxo fluido sem interrupcoes

**Metricas:**
- Tempo total < 5 minutos
- Nenhum erro de UI
- Todos os dados carregados corretamente

---

### CN-E2E-011: Jornada do Admin - Auditoria Mensal
**UC Relacionado:** UC01, UC03, UC05
**Prioridade:** Alta
**Tipo:** Jornada Completa

**Historia:**
Admin precisa gerar relatorio mensal de auditoria.

**Passos:**
1. Admin faz login
2. Navega para logs
3. Configura filtros:
   - Periodo: 01/11/2025 a 30/11/2025 (30 dias)
   - Acoes: CREATE, UPDATE, DELETE
   - Severidade: WARNING, ERROR, CRITICAL
4. Clica em "Salvar Filtro"
5. Nomeia: "Relatorio Mensal - Alteracoes Criticas"
6. Marca como compartilhado
7. Clica em "Exportar"
8. Seleciona:
   - Formato: CSV
   - Campos: Todos
   - Incluir dados alterados: Sim
9. Confirma exportacao
10. Aguarda notificacao (pode demorar)
11. Faz download do arquivo
12. Abre arquivo no Excel
13. Valida dados
14. Anexa em relatorio mensal

**Resultado Esperado:**
- Filtros aplicados corretamente
- Filtro salvo e compartilhado
- Exportacao completa sem erros
- Arquivo CSV valido
- Dados coerentes e completos

**Validacoes:**
- Arquivo contem apenas periodo solicitado
- Apenas acoes especificadas
- Todos os campos presentes
- Dados alterados incluidos

---

### CN-E2E-012: Jornada do Tabeliao - Verificacao de Ato
**UC Relacionado:** UC01, UC04
**Prioridade:** Media
**Tipo:** Jornada Especifica

**Historia:**
Tabeliao recebe questao sobre ato e precisa verificar historico.

**Passos:**
1. Tabeliao faz login
2. Navega para logs
3. Usa busca rapida: "Ato 001/2025"
4. Log de criacao do ato encontrado
5. Clica no log
6. Verifica dados iniciais
7. Clica em "Ver Historico"
8. Analisa timeline completa:
   - Criacao por Maria em 15/11
   - Atualizacao por Joao em 20/11
   - Correcao por Admin em 25/11
9. Compara versao inicial vs atual
10. Identifica mudancas no campo "valor"
11. Confirma que alteracao foi legitima
12. Fecha investigacao

**Resultado Esperado:**
- Busca encontra ato rapidamente
- Historico completo e preciso
- Comparacao de versoes clara
- Tabeliao consegue responder questao

---

## Integracao Backend-Frontend

### CN-E2E-013: Sincronizacao de Estado
**Prioridade:** Alta
**Tipo:** Integracao

**Cenarios:**
1. **Filtros na URL**
   - Acessar /auditoria/logs?status=ERROR
   - Filtro status=ERROR deve estar pre-selecionado
   - Tabela carregada com filtro aplicado

2. **Deep Linking**
   - Acessar /auditoria/logs/[log-id]
   - Modal de detalhe abre automaticamente
   - Log correto carregado

3. **Refresh de Pagina**
   - Aplicar filtros complexos
   - Dar refresh (F5)
   - Filtros preservados
   - Tabela no mesmo estado

4. **Navegacao Back/Forward**
   - Navegar: Logs -> Detalhe -> Historico
   - Clicar Back
   - Voltar para Detalhe
   - Estado preservado

---

### CN-E2E-014: Tratamento de Erros E2E
**Prioridade:** Alta
**Tipo:** Resiliencia

**Cenarios:**

1. **API Indisponivel**
   - Derrubar backend
   - Usuario tenta acessar logs
   - Mensagem "Erro ao conectar ao servidor"
   - Botao "Tentar Novamente"
   - Subir backend
   - Clicar em "Tentar Novamente"
   - Logs carregados com sucesso

2. **Token Expirado**
   - Usuario logado
   - Expirar token manualmente
   - Fazer acao que requer API
   - Redirecionar para login
   - Mensagem "Sessao expirada"

3. **Timeout de Request**
   - Simular request lento (>30s)
   - Exibir loading prolongado
   - Timeout ocorre
   - Mensagem "Requisicao excedeu tempo limite"
   - Oferecer retry

---

### CN-E2E-015: Performance E2E
**Prioridade:** Media
**Tipo:** Performance

**Metricas:**

1. **Page Load**
   - Tempo de carregamento inicial < 3s
   - First Contentful Paint < 1.5s
   - Time to Interactive < 3s

2. **Filtros**
   - Aplicacao de filtro < 1s
   - Debounce de busca = 500ms
   - Transicoes suaves (60fps)

3. **Paginacao**
   - Mudanca de pagina < 800ms
   - Scroll suave
   - Sem flicker

4. **Modal**
   - Abertura de modal < 200ms
   - Animacao fluida
   - Fechamento instantaneo

---

## Testes de Regressao

### CN-E2E-016: Suite de Regressao Basica
**Prioridade:** Alta
**Tipo:** Smoke Test

**Casos Incluidos:**
1. Login funcional
2. Listagem de logs carregada
3. Filtro basico funciona
4. Detalhe do log abre
5. Exportacao inicia
6. Filtros salvos carregam
7. Paginacao funciona
8. Busca rapida funciona

**Tempo Estimado:** 5-7 minutos

**Criterio de Sucesso:** 100% dos casos passam

---

### CN-E2E-017: Suite de Regressao Completa
**Prioridade:** Media
**Tipo:** Regression Test

**Casos Incluidos:**
- Todos os CN-E2E-001 a CN-E2E-012
- Casos de erro
- Casos de borda
- Casos de integracao

**Tempo Estimado:** 30-40 minutos

**Criterio de Sucesso:** >= 95% dos casos passam

---

### CN-E2E-018: Teste Cross-Browser
**Prioridade:** Media
**Tipo:** Compatibilidade

**Browsers:**
- Chrome (latest)
- Firefox (latest)
- Edge (latest)
- Safari (latest)

**Casos:**
- Login e navegacao basica
- Aplicacao de filtros
- Visualizacao de detalhe
- Exportacao

**Criterio de Sucesso:** Funcional em todos os browsers

---

### CN-E2E-019: Teste de Responsividade
**Prioridade:** Baixa
**Tipo:** Mobile/Tablet

**Viewports:**
- Mobile: 375x667 (iPhone)
- Tablet: 768x1024 (iPad)
- Desktop: 1920x1080

**Casos:**
- Layout adaptado corretamente
- Filtros acessiveis
- Tabela/lista renderizada
- Modal ocupa tela adequadamente
- Touch interactions funcionam

---

### CN-E2E-020: Teste de Acessibilidade E2E
**Prioridade:** Media
**Tipo:** A11y

**Validacoes:**
- Navegacao por teclado completa
- Foco visivel
- Labels em todos os inputs
- Roles semanticos
- Contraste adequado
- Screen reader friendly

**Ferramentas:**
- axe-core
- cypress-axe

**Criterio de Sucesso:** 0 violacoes criticas

---

## Matriz de Cobertura E2E

| UC | Cenarios | Prioridade Alta | Prioridade Media | Prioridade Baixa |
|----|----------|----------------|------------------|------------------|
| UC01 | CN-E2E-001, 002, 005, 008, 009 | 3 | 2 | 0 |
| UC02 | CN-E2E-003, 007 | 1 | 1 | 0 |
| UC03 | CN-E2E-004 | 1 | 0 | 0 |
| UC04 | CN-E2E-007 | 0 | 1 | 0 |
| UC05 | CN-E2E-006 | 0 | 1 | 0 |
| Jornadas | CN-E2E-010, 011, 012 | 2 | 1 | 0 |
| Integracao | CN-E2E-013, 014, 015 | 2 | 1 | 0 |
| Regressao | CN-E2E-016, 017, 018, 019, 020 | 1 | 3 | 1 |
| **TOTAL** | **20** | **10** | **10** | **1** |

---

## Execucao dos Testes

### Ambiente

```bash
# Desenvolvimento
npm run test:e2e

# CI/CD
npm run test:e2e:ci

# Headless
npm run test:e2e:headless

# Browser especifico
npm run test:e2e:chrome
npm run test:e2e:firefox
```

### Configuracao de Ambiente

```env
# .env.e2e
BASE_URL=http://localhost:3000
API_URL=http://localhost:3001
TEST_USER_EMAIL=admin@cartorio.com
TEST_USER_PASSWORD=Admin@123
CYPRESS_VIDEO=false
CYPRESS_SCREENSHOT=true
```

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial - 20 cenarios E2E |
