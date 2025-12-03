# Cenarios de Teste Frontend - RF062

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF062 - Termo de Abertura
**UC Relacionado:** UC-RF062

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Caminho Feliz) | 12 | CN01-CN12 |
| Negativos (Validacoes) | 10 | CN13-CN22 |
| Borda (Limites) | 6 | CN23-CN28 |
| Seguranca | 12 | CN29-CN40 |
| Integracao | 5 | CN41-CN45 |
| **TOTAL** | **45** | - |

---

## Cenarios Positivos (Caminho Feliz)

### CN01 - Visualizar geracao automatica do termo

| Campo | Valor |
|-------|-------|
| **ID** | CN01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario logado, livro recem-criado
- **Dados de Entrada:** N/A
- **Acao:** Sistema gera termo automaticamente apos criacao do livro
- **Resultado Esperado:**
  - Loader exibido durante geracao
  - Mensagem "Termo de abertura gerado com sucesso"
  - Preview do PDF exibido
  - Badge "Pendente de Assinatura" visivel

---

### CN02 - Visualizar termo gerado

| Campo | Valor |
|-------|-------|
| **ID** | CN02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Termo gerado para o livro
- **Dados de Entrada:** Clicar em "Termo de Abertura" na visualizacao do livro
- **Acao:** Acessar visualizador do termo
- **Resultado Esperado:**
  - Visualizador PDF exibido
  - Controles de zoom funcionando
  - Botoes "Download" e "Imprimir" visiveis
  - Status da assinatura exibido

---

### CN03 - Download do termo em PDF

| Campo | Valor |
|-------|-------|
| **ID** | CN03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Termo gerado
- **Dados de Entrada:** Clicar em "Download"
- **Acao:** Baixar termo em PDF
- **Resultado Esperado:**
  - Arquivo PDF baixado
  - Nome do arquivo: "Termo_Abertura_Livro_025.pdf"
  - Conteudo correto no PDF

---

### CN04 - Configurar modelo de termo (Admin)

| Campo | Valor |
|-------|-------|
| **ID** | CN04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario com perfil Admin
- **Dados de Entrada:** Acessar "Configuracoes > Modelos > Termo Abertura"
- **Acao:** Abrir editor de template
- **Resultado Esperado:**
  - Editor WYSIWYG exibido
  - Lista de variaveis disponiveis visivel
  - Modelo atual carregado
  - Botoes "Preview" e "Salvar" visiveis

---

### CN05 - Editar template do termo

| Campo | Valor |
|-------|-------|
| **ID** | CN05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Editor de template aberto
- **Dados de Entrada:** Alterar texto, inserir variavel {{NUMERO_LIVRO}}
- **Acao:** Editar template e salvar
- **Resultado Esperado:**
  - Edicoes refletidas no editor
  - Variaveis destacadas em cor diferente
  - Mensagem "Modelo salvo com sucesso"
  - Preview atualizado

---

### CN06 - Preview do template com dados de exemplo

| Campo | Valor |
|-------|-------|
| **ID** | CN06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Template editado
- **Dados de Entrada:** Clicar em "Preview"
- **Acao:** Visualizar preview
- **Resultado Esperado:**
  - Modal com preview do PDF exibido
  - Variaveis substituidas por dados de exemplo
  - Formatacao correta aplicada

---

### CN07 - Importar modelo padrao CNJ

| Campo | Valor |
|-------|-------|
| **ID** | CN07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Editor de template aberto
- **Dados de Entrada:** Clicar em "Usar Padrao CNJ"
- **Acao:** Importar modelo oficial
- **Resultado Esperado:**
  - Confirmacao "Deseja substituir modelo atual?"
  - Apos confirmar, modelo CNJ carregado
  - Editor exibe novo template

---

### CN08 - Duplicar modelo de outra competencia

| Campo | Valor |
|-------|-------|
| **ID** | CN08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Multiplas competencias configuradas
- **Dados de Entrada:** Selecionar competencia fonte, clicar em "Duplicar"
- **Acao:** Copiar modelo
- **Resultado Esperado:**
  - Modelo copiado para competencia atual
  - Mensagem "Modelo duplicado com sucesso"

---

### CN09 - Iniciar processo de assinatura digital

| Campo | Valor |
|-------|-------|
| **ID** | CN09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Termo pendente, usuario com certificado digital
- **Dados de Entrada:** Clicar em "Assinar Termo"
- **Acao:** Iniciar assinatura
- **Resultado Esperado:**
  - Modal de selecao de certificado exibido
  - Tipos de certificado listados (A1, A3, Cloud)
  - Instrucoes visiveis

---

### CN10 - Assinar termo com certificado A1

| Campo | Valor |
|-------|-------|
| **ID** | CN10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Certificado A1 configurado
- **Dados de Entrada:** Selecionar certificado, informar PIN "123456"
- **Acao:** Confirmar assinatura
- **Resultado Esperado:**
  - Loader "Assinando termo..."
  - Mensagem "Termo assinado com sucesso"
  - Badge atualizado para "Assinado"
  - Dados da assinatura visiveis (nome, data, certificado)

---

### CN11 - Visualizar detalhes da assinatura

| Campo | Valor |
|-------|-------|
| **ID** | CN11 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Termo assinado
- **Dados de Entrada:** Clicar em "Validar Assinatura"
- **Acao:** Visualizar detalhes
- **Resultado Esperado:**
  - Modal com informacoes da assinatura
  - Nome do assinante
  - Data/hora da assinatura
  - Dados do certificado
  - Status de validacao

---

### CN12 - Reimprimir termo

| Campo | Valor |
|-------|-------|
| **ID** | CN12 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** Termo gerado
- **Dados de Entrada:** Clicar em "Imprimir"
- **Acao:** Abrir dialogo de impressao
- **Resultado Esperado:**
  - Opcoes de impressao exibidas
  - Checkbox "Incluir QR Code" visivel
  - Checkbox "Marcar como Segunda Via"
  - Preview de impressao correto

---

## Cenarios Negativos (Validacoes)

### CN13 - Template com variavel invalida

| Campo | Valor |
|-------|-------|
| **ID** | CN13 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Editor de template aberto
- **Dados de Entrada:** Inserir "{{VARIAVEL_INEXISTENTE}}"
- **Acao:** Tentar salvar template
- **Resultado Esperado:**
  - Template NAO salvo
  - Variavel destacada em vermelho no editor
  - Mensagem de erro "Variavel invalida: {{VARIAVEL_INEXISTENTE}}"
  - Sugestao de variaveis validas exibida

---

### CN14 - Template sem variaveis obrigatorias

| Campo | Valor |
|-------|-------|
| **ID** | CN14 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Editor de template aberto
- **Dados de Entrada:** Remover todas as variaveis do template
- **Acao:** Tentar salvar
- **Resultado Esperado:**
  - Template NAO salvo
  - Alerta "Template deve conter ao menos {{NUMERO_LIVRO}} e {{DATA_ABERTURA}}"

---

### CN15 - Gerar termo sem modelo configurado

| Campo | Valor |
|-------|-------|
| **ID** | CN15 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Competencia sem modelo configurado
- **Dados de Entrada:** Criar novo livro
- **Acao:** Sistema tenta gerar termo
- **Resultado Esperado:**
  - Loader exibido
  - API retorna erro mockado
  - Alerta exibido: "Modelo de termo nao configurado para esta competencia"
  - Botao "Configurar Modelo" visivel

---

### CN16 - Erro na geracao do PDF

| Campo | Valor |
|-------|-------|
| **ID** | CN16 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Mock configurado para retornar erro
- **Dados de Entrada:** Tentar gerar termo
- **Acao:** API falha na geracao
- **Resultado Esperado:**
  - Loader removido
  - Mensagem de erro "Erro ao gerar termo. Tente novamente"
  - Botao "Tentar Novamente" exibido
  - Log do erro registrado no console

---

### CN17 - Assinar sem certificado configurado

| Campo | Valor |
|-------|-------|
| **ID** | CN17 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario sem certificado digital
- **Dados de Entrada:** Clicar em "Assinar Termo"
- **Acao:** Tentar assinar
- **Resultado Esperado:**
  - Modal exibido
  - Mensagem "Nenhum certificado digital encontrado"
  - Link "Como configurar certificado?" exibido

---

### CN18 - Certificado expirado

| Campo | Valor |
|-------|-------|
| **ID** | CN18 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Mock configurado para retornar certificado expirado
- **Dados de Entrada:** Selecionar certificado, tentar assinar
- **Acao:** Validacao do certificado
- **Resultado Esperado:**
  - Assinatura bloqueada
  - Erro "Certificado expirado em 01/11/2025"
  - Sugestao "Renove seu certificado digital"

---

### CN19 - PIN incorreto do certificado

| Campo | Valor |
|-------|-------|
| **ID** | CN19 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Mock configurado para retornar erro de PIN
- **Dados de Entrada:** Informar PIN incorreto "000000"
- **Acao:** Tentar assinar
- **Resultado Esperado:**
  - Assinatura nao realizada
  - Erro "PIN incorreto. Tentativas restantes: 2"
  - Campo PIN limpo para nova tentativa

---

### CN20 - PIN bloqueado (3 tentativas)

| Campo | Valor |
|-------|-------|
| **ID** | CN20 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** 3 tentativas erradas de PIN (mockado)
- **Dados de Entrada:** Terceiro PIN incorreto
- **Acao:** Tentar assinar
- **Resultado Esperado:**
  - Modal de assinatura fechado
  - Alerta critico "Certificado bloqueado apos 3 tentativas"
  - Instrucoes de desbloqueio exibidas

---

### CN21 - Acesso sem permissao de configuracao

| Campo | Valor |
|-------|-------|
| **ID** | CN21 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario sem perfil Admin
- **Dados de Entrada:** Tentar acessar "Configuracoes > Modelos"
- **Acao:** Acessar URL diretamente
- **Resultado Esperado:**
  - Menu "Configuracoes" nao visivel OU
  - Redirecionamento para dashboard
  - Mensagem "Acesso negado"

---

### CN22 - Acesso sem permissao de assinatura

| Campo | Valor |
|-------|-------|
| **ID** | CN22 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario sem perfil "Responsavel"
- **Dados de Entrada:** Tentar acessar termo para assinar
- **Acao:** Clicar em "Assinar Termo"
- **Resultado Esperado:**
  - Botao "Assinar Termo" NAO visivel OU
  - Mensagem "Apenas o responsavel pode assinar termos"

---

## Cenarios de Borda (Limites)

### CN23 - Template com tamanho maximo

| Campo | Valor |
|-------|-------|
| **ID** | CN23 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Editor de template aberto
- **Dados de Entrada:** Template com 10.000 caracteres (limite)
- **Acao:** Salvar template
- **Resultado Esperado:**
  - Template salvo com sucesso
  - Contador de caracteres mostra "10000/10000"

---

### CN24 - Template excedendo tamanho

| Campo | Valor |
|-------|-------|
| **ID** | CN24 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Editor de template aberto
- **Dados de Entrada:** Template com 10.001 caracteres
- **Acao:** Tentar salvar
- **Resultado Esperado:**
  - Template NAO salvo
  - Erro "Template excede limite de 10.000 caracteres"
  - Contador em vermelho "10001/10000"

---

### CN25 - Visualizar termo muito longo

| Campo | Valor |
|-------|-------|
| **ID** | CN25 |
| **Categoria** | Borda |
| **UC Relacionado** | UC03 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Termo gerado com template maximo
- **Dados de Entrada:** Abrir visualizador
- **Acao:** Visualizar PDF
- **Resultado Esperado:**
  - PDF renderizado corretamente
  - Scroll funcionando
  - Zoom funcionando

---

### CN26 - Nome de arquivo muito longo no download

| Campo | Valor |
|-------|-------|
| **ID** | CN26 |
| **Categoria** | Borda |
| **UC Relacionado** | UC03 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Livro com nome muito longo
- **Dados de Entrada:** Fazer download do termo
- **Acao:** Baixar PDF
- **Resultado Esperado:**
  - Nome truncado adequadamente
  - Arquivo baixado sem erros
  - Extensao .pdf preservada

---

### CN27 - Multiplas variaveis no template

| Campo | Valor |
|-------|-------|
| **ID** | CN27 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Editor de template aberto
- **Dados de Entrada:** Inserir todas as 15 variaveis disponiveis
- **Acao:** Salvar e gerar preview
- **Resultado Esperado:**
  - Todas as variaveis substituidas corretamente
  - Preview renderizado sem erros

---

### CN28 - Variavel repetida multiplas vezes

| Campo | Valor |
|-------|-------|
| **ID** | CN28 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Editor de template aberto
- **Dados de Entrada:** Inserir {{NUMERO_LIVRO}} 10 vezes no template
- **Acao:** Gerar preview
- **Resultado Esperado:**
  - Todas as ocorrencias substituidas
  - Mesmo valor em todas

---

## Cenarios de Seguranca

### CN29 - Acesso sem autenticacao

| Campo | Valor |
|-------|-------|
| **ID** | CN29 |
| **Categoria** | Seguranca |
| **UC Relacionado** | Todos |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario NAO logado
- **Dados de Entrada:** URL direta "/livros/123/termo"
- **Acao:** Tentar acessar termo
- **Resultado Esperado:**
  - Redirecionamento para "/login"
  - Mensagem "Faca login para continuar"

---

### CN30 - Acesso a termo de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN30 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A logado
- **Dados de Entrada:** ID de termo do Tenant B
- **Acao:** Tentar acessar termo
- **Resultado Esperado:**
  - Mock retorna 404
  - Mensagem "Termo nao encontrado"
  - Nenhum dado exibido

---

### CN31 - XSS no template (script injection)

| Campo | Valor |
|-------|-------|
| **ID** | CN31 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Editor de template aberto
- **Dados de Entrada:** Template com "<script>alert('XSS')</script>"
- **Acao:** Salvar e visualizar preview
- **Resultado Esperado:**
  - Script NAO executado
  - Exibido como texto escapado
  - Preview renderiza sem executar JS

---

### CN32 - HTML injection no template

| Campo | Valor |
|-------|-------|
| **ID** | CN32 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Editor de template aberto
- **Dados de Entrada:** Template com "<img src=x onerror=alert(1)>"
- **Acao:** Salvar e visualizar preview
- **Resultado Esperado:**
  - HTML tratado como texto
  - Nao renderizado como tag
  - Preview seguro

---

### CN33 - Path traversal no download

| Campo | Valor |
|-------|-------|
| **ID** | CN33 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tentativa de explorar caminho de arquivo
- **Dados de Entrada:** URL manipulada com "../../../etc/passwd"
- **Acao:** Tentar baixar arquivo
- **Resultado Esperado:**
  - Mock retorna 404
  - Nenhum arquivo baixado
  - Caminho sanitizado

---

### CN34 - Manipulacao de ID no frontend

| Campo | Valor |
|-------|-------|
| **ID** | CN34 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** DevTools aberto
- **Dados de Entrada:** Alterar ID do termo no DOM
- **Acao:** Tentar carregar termo com ID alterado
- **Resultado Esperado:**
  - Mock retorna 404 para ID invalido
  - Mensagem de erro apropriada
  - Nenhum dado vazado

---

### CN35 - Token expirado durante assinatura

| Campo | Valor |
|-------|-------|
| **ID** | CN35 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Mock configurado para retornar 401
- **Dados de Entrada:** Tentar assinar com token expirado
- **Acao:** Submeter assinatura
- **Resultado Esperado:**
  - Interceptor detecta 401
  - Usuario redirecionado para login
  - Mensagem "Sessao expirada. Faca login novamente"

---

### CN36 - CORS violation (mock)

| Campo | Valor |
|-------|-------|
| **ID** | CN36 |
| **Categoria** | Seguranca |
| **UC Relacionado** | Todos |
| **Prioridade** | Media |

- **Pre-condicao:** MSW configurado para bloquear origem
- **Dados de Entrada:** Request de origem nao autorizada
- **Acao:** Fazer chamada API
- **Resultado Esperado:**
  - Request bloqueado
  - Erro de CORS no console
  - UI exibe mensagem generica de erro

---

### CN37 - SQL Injection no campo de busca (frontend)

| Campo | Valor |
|-------|-------|
| **ID** | CN37 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Campo de busca de templates
- **Dados de Entrada:** Buscar por "'; DROP TABLE termos; --"
- **Acao:** Executar busca
- **Resultado Esperado:**
  - Valor tratado como texto literal
  - Mock retorna resultados seguros
  - Nenhum comportamento inesperado

---

### CN38 - Click-jacking protection

| Campo | Valor |
|-------|-------|
| **ID** | CN38 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |

- **Pre-condicao:** Modal de assinatura aberto
- **Dados de Entrada:** Overlay transparente sobre botao "Assinar"
- **Acao:** Tentar clicar
- **Resultado Esperado:**
  - Botao protegido contra click-jacking
  - z-index adequado
  - Modal nao pode ser embutido em iframe

---

### CN39 - Validacao de certificado no frontend

| Campo | Valor |
|-------|-------|
| **ID** | CN39 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Mock configurado para validacao
- **Dados de Entrada:** Certificado com dados invalidos
- **Acao:** Tentar usar certificado
- **Resultado Esperado:**
  - Frontend valida formato basico
  - Mock retorna detalhes de invalidade
  - Mensagens de erro claras

---

### CN40 - Rate limiting na UI

| Campo | Valor |
|-------|-------|
| **ID** | CN40 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario tenta gerar termo multiplas vezes
- **Dados de Entrada:** Clicar 10x em "Gerar Termo"
- **Acao:** Requests repetidos
- **Resultado Esperado:**
  - Botao desabilitado apos primeiro clique
  - Loader impede multiplos requests
  - Mock pode retornar 429 (too many requests)

---

## Cenarios de Integracao

### CN41 - Notificacao apos geracao do termo

| Campo | Valor |
|-------|-------|
| **ID** | CN41 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Mock configurado para emitir evento
- **Dados de Entrada:** Gerar termo
- **Acao:** Observar notificacao
- **Resultado Esperado:**
  - Toast "Termo gerado com sucesso" exibido
  - Badge do livro atualizado
  - Estado global atualizado (Redux/Signal)

---

### CN42 - Atualizar lista de termos pendentes

| Campo | Valor |
|-------|-------|
| **ID** | CN42 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |

- **Pre-condicao:** Lista de termos pendentes exibida
- **Dados de Entrada:** Assinar termo
- **Acao:** Observar atualizacao
- **Resultado Esperado:**
  - Lista atualizada automaticamente
  - Termo removido de "Pendentes"
  - Contador decrementado

---

### CN43 - Sincronizacao entre abas (BroadcastChannel)

| Campo | Valor |
|-------|-------|
| **ID** | CN43 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC04 |
| **Prioridade** | Baixa |

- **Pre-condicao:** App aberto em 2 abas
- **Dados de Entrada:** Assinar termo na aba 1
- **Acao:** Observar aba 2
- **Resultado Esperado:**
  - Aba 2 atualizada automaticamente
  - Status sincronizado
  - Nenhum reload necessario

---

### CN44 - Exportar historico de termos

| Campo | Valor |
|-------|-------|
| **ID** | CN44 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC03 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Multiplos termos gerados
- **Dados de Entrada:** Clicar em "Exportar Relatorio"
- **Acao:** Gerar relatorio
- **Resultado Esperado:**
  - Mock retorna CSV/Excel
  - Arquivo baixado
  - Dados corretos no arquivo

---

### CN45 - Integrar com sistema de auditoria

| Campo | Valor |
|-------|-------|
| **ID** | CN45 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |

- **Pre-condicao:** Mock configurado para log de auditoria
- **Dados de Entrada:** Assinar termo
- **Acao:** Observar log
- **Resultado Esperado:**
  - Evento de auditoria registrado (via mock)
  - Console.log exibe "Auditoria: termo assinado"
  - Request para /api/audit interceptado pelo MSW

---

## Matriz de Rastreabilidade

| Caso de Uso | Cenarios | Regras de Negocio | Prioridade |
|-------------|----------|-------------------|------------|
| UC01 - Gerar Termo | CN01, CN15, CN16 | RN-062.1, RN-062.2 | Alta |
| UC02 - Configurar Modelo | CN04-CN08, CN13-CN14, CN23-CN28 | RN-062.2, RN-062.3 | Alta |
| UC03 - Visualizar Termo | CN02-CN03, CN11, CN25-CN26 | - | Alta |
| UC04 - Assinar Termo | CN09-CN10, CN17-CN20, CN35 | RN-062.4 | Critica |
| UC05 - Reimprimir Termo | CN12 | - | Media |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
