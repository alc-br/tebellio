# Casos de Uso - RF004

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF004 - Configuracao de Numeracao
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Configurar Numeracao da Competencia | Admin define regras de numeracao |
| UC02 | Configurar Numeracao por Serie | Admin define numeracao especifica por serie |
| UC03 | Gerar Proximo Numero | Sistema gera numero automatico |
| UC04 | Reservar Faixa de Numeros | Admin reserva numeros para uso offline |
| UC05 | Corrigir Numeracao | Admin ajusta sequencia em caso de erro |
| UC06 | Visualizar Historico de Numeracao | Admin consulta numeros gerados |

---

## UC01 - Configurar Numeracao da Competencia

### Descricao
Administrador define as regras de numeracao para uma competencia especifica do cartorio.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario logado com permissao de configuracao
- Competencia existe e esta ativa
- Tenant ativo

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa "Configuracoes > Competencia > Numeracao" | - |
| 2 | - | Carrega configuracao atual |
| 3 | - | Exibe formulario de configuracao |
| 4 | Seleciona tipo de numeracao | - |
| 5 | - | Exibe campos especificos do tipo |
| 6 | Preenche parametros | - |
| 7 | - | Exibe preview do formato |
| 8 | Clica em "Salvar" | - |
| 9 | - | Valida configuracao |
| 10 | - | Salva alteracoes |
| 11 | - | Exibe mensagem de sucesso |

### Tipos de Numeracao

| Tipo | Descricao | Exemplo |
|------|-----------|---------|
| SEQUENCIAL_SIMPLES | Numero sequencial continuo | 1, 2, 3, 4... |
| SEQUENCIAL_ANO | Reinicia todo ano | 2025/0001, 2025/0002... |
| POR_LIVRO | Sequencia independente por livro | Livro-A/001, Livro-B/001 |
| POR_TIPO_ATO | Sequencia por tipo de ato | ESC-001, PROC-001 |
| MANUAL | Usuario informa o numero | Qualquer |

### Campos do Formulario

| Campo | Tipo | Obrigatorio | Descricao |
|-------|------|-------------|-----------|
| Tipo Numeracao | Select | Sim | Tipo de numeracao |
| Prefixo | Texto | Nao | Texto antes do numero |
| Sufixo | Texto | Nao | Texto apos o numero |
| Digitos | Numero | Sim | Qtd minima de digitos (1-10) |
| Separador | Select | Nao | /, -, . ou nenhum |
| Incluir Ano | Checkbox | Condicional | Adicionar ano no formato |
| Formato Ano | Select | Condicional | YYYY ou YY |
| Proximo Numero | Numero | Sim | Proximo numero a usar |

### Preview do Formato

```
Configuracao:
- Tipo: Sequencial por Ano
- Prefixo: "ESC"
- Digitos: 5
- Separador: "/"
- Incluir Ano: Sim (YYYY)
- Proximo: 1

Preview: ESC/2025/00001
```

### Fluxos Alternativos

**FA01 - Numeracao Manual**
- **Condicao:** Tipo MANUAL selecionado
- **Acao:** Sistema oculta campos de formato automatico

**FA02 - Importar Configuracao**
- **Condicao:** Admin clica em "Importar de outra competencia"
- **Acao:** Sistema copia configuracao selecionada

### Excecoes

**EX01 - Numero Invalido**
- **Condicao:** Proximo numero menor que ultimo gerado
- **Acao:** Sistema exibe "Proximo numero deve ser maior que [ultimo]"

**EX02 - Configuracao em Uso**
- **Condicao:** Ja existem atos com numeracao atual
- **Acao:** Sistema alerta sobre impacto de mudanca

### Pos-condicoes
- Configuracao de numeracao salva
- Proximos atos usarao nova configuracao
- Log de auditoria registrado

### Regras de Negocio Aplicaveis
- RN-004.1: Numeracao configuravel por competencia
- RN-004.2: Formato customizavel com prefixo/sufixo

---

## UC02 - Configurar Numeracao por Serie

### Descricao
Administrador define configuracao de numeracao especifica para uma serie (livro) da competencia.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Tipo de numeracao da competencia e "POR_LIVRO"
- Serie (livro) existe na competencia
- Usuario com permissao de configuracao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa "Configuracoes > Series" | - |
| 2 | Seleciona serie para configurar | - |
| 3 | - | Exibe aba "Numeracao" |
| 4 | Define proximo numero da serie | - |
| 5 | Opcionalmente define prefixo especifico | - |
| 6 | Clica em "Salvar" | - |
| 7 | - | Valida e salva |

### Campos Especificos da Serie

| Campo | Tipo | Obrigatorio | Descricao |
|-------|------|-------------|-----------|
| Proximo Numero | Numero | Sim | Proximo numero nesta serie |
| Prefixo Serie | Texto | Nao | Prefixo especifico (sobrescreve default) |
| Usar Config Competencia | Checkbox | Nao | Herda config da competencia |

### Exemplo de Numeracao por Serie

```
Competencia: NOTAS
Formato Base: {SERIE}/{ANO}/{NUM}

Serie: Livro de Notas
- Proximo: 523
- Resultado: LN/2025/00523

Serie: Livro de Procuracoes
- Proximo: 89
- Resultado: LP/2025/00089
```

### Fluxos Alternativos

**FA01 - Usar Configuracao da Competencia**
- **Condicao:** Admin marca checkbox "Usar Config Competencia"
- **Acao:** Campos especificos desabilitados, herda configuracao

### Excecoes

**EX01 - Serie sem Numeracao Propria**
- **Condicao:** Tipo de numeracao nao e POR_LIVRO
- **Acao:** Sistema nao exibe configuracao por serie

### Pos-condicoes
- Numeracao especifica da serie configurada
- Log registrado

### Regras de Negocio Aplicaveis
- RN-004.1: Numeracao independente por serie

---

## UC03 - Gerar Proximo Numero

### Descricao
Sistema gera automaticamente o proximo numero de ato conforme configuracao.

### Atores
- Sistema (automatico)
- Usuario (durante lavratura)

### Pre-condicoes
- Configuracao de numeracao existe
- Tipo nao e MANUAL
- Usuario esta lavrando ato

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario inicia lavratura de ato | - |
| 2 | - | Identifica competencia do ato |
| 3 | - | Busca configuracao de numeracao |
| 4 | - | Aplica regra conforme tipo |
| 5 | - | Adquire lock para evitar duplicidade |
| 6 | - | Incrementa contador |
| 7 | - | Formata numero conforme padrao |
| 8 | - | Exibe numero no formulario |
| 9 | Usuario confirma lavratura | - |
| 10 | - | Libera lock e persiste numero |

### Algoritmo por Tipo

#### SEQUENCIAL_SIMPLES
```
1. Busca ultimo_numero da competencia
2. Incrementa: novo = ultimo + 1
3. Formata: {prefixo}{novo:digitos}{sufixo}
4. Atualiza ultimo_numero
```

#### SEQUENCIAL_ANO
```
1. Busca ano_atual e ultimo_numero_ano
2. Se ano mudou: ultimo_numero_ano = 0
3. Incrementa: novo = ultimo_numero_ano + 1
4. Formata: {prefixo}{ano}{sep}{novo:digitos}{sufixo}
5. Atualiza ultimo_numero_ano e ano_atual
```

#### POR_LIVRO
```
1. Identifica serie do ato
2. Busca ultimo_numero da serie
3. Incrementa: novo = ultimo + 1
4. Formata: {prefixo_serie}{ano?}{sep}{novo:digitos}{sufixo}
5. Atualiza ultimo_numero da serie
```

### Fluxos Alternativos

**FA01 - Numeracao Manual**
- **Condicao:** Tipo MANUAL configurado
- **Acao:** Sistema exibe campo para usuario informar numero

**FA02 - Virada de Ano**
- **Condicao:** Primeiro ato do ano com SEQUENCIAL_ANO
- **Acao:** Sistema reinicia contador e usa novo ano

### Excecoes

**EX01 - Lock Timeout**
- **Condicao:** Nao conseguiu adquirir lock em 5 segundos
- **Acao:** Sistema exibe erro "Tente novamente em instantes"

**EX02 - Numero Duplicado**
- **Condicao:** Race condition gerou mesmo numero
- **Acao:** Sistema detecta via constraint, regera numero

### Pos-condicoes
- Numero gerado e reservado
- Contador atualizado
- Numero associado ao ato

### Regras de Negocio Aplicaveis
- RN-004.3: Numeros devem ser unicos e sequenciais

---

## UC04 - Reservar Faixa de Numeros

### Descricao
Administrador reserva uma faixa de numeros para uso em situacoes especiais (ex: trabalho offline).

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario com permissao de administracao
- Competencia com numeracao automatica

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa "Configuracoes > Numeracao > Reservas" | - |
| 2 | Clica em "Nova Reserva" | - |
| 3 | - | Exibe formulario |
| 4 | Informa quantidade de numeros | - |
| 5 | Informa motivo da reserva | - |
| 6 | Clica em "Reservar" | - |
| 7 | - | Valida disponibilidade |
| 8 | - | Marca faixa como reservada |
| 9 | - | Exibe numeros reservados |
| 10 | - | Gera comprovante de reserva |

### Campos do Formulario

| Campo | Tipo | Obrigatorio | Validacao |
|-------|------|-------------|-----------|
| Competencia | Select | Sim | Competencias ativas |
| Serie | Select | Condicional | Se numeracao POR_LIVRO |
| Quantidade | Numero | Sim | 1 a 100 |
| Motivo | Textarea | Sim | Max 200 caracteres |
| Validade | Date | Sim | Data limite para uso |

### Status da Reserva

| Status | Descricao |
|--------|-----------|
| ATIVA | Numeros disponiveis para uso |
| UTILIZADA | Todos numeros foram usados |
| EXPIRADA | Validade passou sem uso completo |
| CANCELADA | Reserva cancelada pelo admin |

### Fluxos Alternativos

**FA01 - Cancelar Reserva**
- **Condicao:** Admin cancela reserva ativa
- **Acao:** Numeros nao usados retornam ao pool

**FA02 - Reserva Expirada**
- **Condicao:** Data de validade passou
- **Acao:** Sistema marca como EXPIRADA, numeros ficam "pulados"

### Excecoes

**EX01 - Quantidade Excede Limite**
- **Condicao:** Quantidade > 100
- **Acao:** Sistema exibe "Maximo 100 numeros por reserva"

### Pos-condicoes
- Faixa de numeros reservada
- Contador avancado
- Log e comprovante gerados

### Regras de Negocio Aplicaveis
- RN-004.3: Numeros reservados sao considerados usados

---

## UC05 - Corrigir Numeracao

### Descricao
Administrador ajusta a sequencia de numeracao em casos excepcionais (ex: erro de configuracao, migracao).

### Atores
- Administrador do Cartorio
- Super Admin (para casos criticos)

### Pre-condicoes
- Usuario com permissao de administracao
- Justificativa valida para alteracao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa "Configuracoes > Numeracao > Correcao" | - |
| 2 | - | Exibe historico de numeracao |
| 3 | - | Destaca inconsistencias |
| 4 | Seleciona tipo de correcao | - |
| 5 | Informa novo valor | - |
| 6 | Informa justificativa detalhada | - |
| 7 | Clica em "Aplicar Correcao" | - |
| 8 | - | Solicita confirmacao dupla |
| 9 | Confirma com senha | - |
| 10 | - | Aplica correcao |
| 11 | - | Registra log de auditoria nivel CRITICO |

### Tipos de Correcao

| Tipo | Descricao | Risco |
|------|-----------|-------|
| Avancar Contador | Pula para numero maior | Baixo |
| Retroceder Contador | Volta para numero menor | ALTO |
| Preencher Lacuna | Marca numeros pulados como "anulados" | Medio |
| Corrigir Duplicidade | Remove numero duplicado | ALTO |

### Campos do Formulario

| Campo | Tipo | Obrigatorio |
|-------|------|-------------|
| Tipo Correcao | Select | Sim |
| Valor Atual | Numero (readonly) | - |
| Novo Valor | Numero | Sim |
| Justificativa | Textarea | Sim |
| Documento Comprobatorio | Upload | Condicional |

### Validacoes de Seguranca

| Validacao | Descricao |
|-----------|-----------|
| Senha Requerida | Usuario confirma com senha |
| Log Critico | Registro detalhado da alteracao |
| Notificacao | Super Admin notificado |
| Backup Automatico | Snapshot antes da correcao |

### Fluxos Alternativos

**FA01 - Aprovacao de Super Admin**
- **Condicao:** Correcao de ALTO risco
- **Acao:** Requer aprovacao de Super Admin

### Excecoes

**EX01 - Senha Incorreta**
- **Condicao:** Senha de confirmacao invalida
- **Acao:** Sistema bloqueia operacao

**EX02 - Correcao Invalida**
- **Condicao:** Novo valor causa inconsistencia
- **Acao:** Sistema exibe erro detalhado

### Pos-condicoes
- Numeracao corrigida
- Log de auditoria nivel CRITICO
- Backup disponivel para rollback

### Regras de Negocio Aplicaveis
- RN-004.3: Correcoes requerem auditoria completa

---

## UC06 - Visualizar Historico de Numeracao

### Descricao
Administrador consulta o historico de numeros gerados, reservas e correcoes.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario com permissao de visualizacao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa "Relatorios > Historico Numeracao" | - |
| 2 | - | Exibe filtros de consulta |
| 3 | Seleciona competencia e periodo | - |
| 4 | Clica em "Consultar" | - |
| 5 | - | Carrega historico |
| 6 | - | Exibe timeline de numeros |

### Filtros Disponiveis

| Filtro | Tipo | Descricao |
|--------|------|-----------|
| Competencia | Select | Filtrar por competencia |
| Serie | Select | Filtrar por serie |
| Periodo | Date Range | Data inicio e fim |
| Tipo Evento | Multi-select | Geracao, Reserva, Correcao |
| Faixa Numeros | Range | Numero inicial e final |

### Informacoes Exibidas

| Campo | Descricao |
|-------|-----------|
| Numero | Numero gerado/reservado |
| Data/Hora | Momento da geracao |
| Tipo | Geracao automatica, Manual, Reserva |
| Usuario | Quem gerou/reservou |
| Ato Vinculado | Link para o ato (se houver) |
| Status | Usado, Reservado, Anulado, Pulado |

### Indicadores de Anomalia

| Indicador | Condicao |
|-----------|----------|
| Lacuna | Numero pulado na sequencia |
| Duplicidade | Mesmo numero em dois atos |
| Correcao | Numero alterado manualmente |
| Reserva Expirada | Reserva nao utilizada |

### Fluxos Alternativos

**FA01 - Exportar Relatorio**
- **Condicao:** Admin clica em "Exportar"
- **Acao:** Sistema gera PDF/Excel com historico

**FA02 - Drill-down em Anomalia**
- **Condicao:** Admin clica em indicador de anomalia
- **Acao:** Sistema exibe detalhes e log de auditoria

### Excecoes

**EX01 - Periodo Muito Longo**
- **Condicao:** Periodo > 1 ano
- **Acao:** Sistema alerta sobre performance e sugere exportacao

### Pos-condicoes
- Nenhuma alteracao no sistema

### Regras de Negocio Aplicaveis
- Nenhuma especifica

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-004.1, RN-004.2 | - | CN01-CN15 |
| UC02 | RN-004.1 | UC01 | CN16-CN22 |
| UC03 | RN-004.3 | UC01 | CN23-CN40 |
| UC04 | RN-004.3 | UC01 | CN41-CN48 |
| UC05 | RN-004.3 | UC01 | CN49-CN55 |
| UC06 | - | UC01 | CN56-CN60 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
