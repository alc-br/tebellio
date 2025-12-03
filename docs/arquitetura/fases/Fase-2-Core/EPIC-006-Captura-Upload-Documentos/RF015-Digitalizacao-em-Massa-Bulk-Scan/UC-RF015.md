# Casos de Uso - RF015

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF015 - Digitalizacao em Massa (Bulk Scan)
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Enviar PDF de Livro Completo | Usuario envia PDF multipaginas |
| UC02 | Dividir PDF em Paginas | Sistema faz split automatico |
| UC03 | Revisar Divisao de Paginas | Usuario revisa resultado do split |
| UC04 | Numerar Paginas Sequencialmente | Sistema atribui numeracao |
| UC05 | Processar Lote em Background | Sistema processa upload grande |

---

## UC01 - Enviar PDF de Livro Completo

### Descricao
Usuario envia PDF unico contendo livro completo para digitalizacao em massa.

### Atores
- Operador/Escrevente

### Pre-condicoes
- Livro destino existe e esta aberto
- Usuario com permissao de upload em massa
- PDF com todas as paginas do livro

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa "Upload em Massa" | - |
| 2 | Seleciona livro destino | - |
| 3 | - | Exibe configuracoes de bulk |
| 4 | Usuario configura opcoes | - |
| 5 | Usuario seleciona arquivo PDF | - |
| 6 | - | Valida arquivo |
| 7 | - | Exibe resumo (X paginas detectadas) |
| 8 | Usuario confirma | - |
| 9 | - | Inicia processamento |

### Configuracoes de Upload em Massa

| Opcao | Tipo | Descricao |
|-------|------|-----------|
| Livro Destino | Select | Livro para receber paginas |
| Pagina Inicial | Numero | Primeira pagina a numerar |
| Modo Paginacao | Select | Simplex/Duplex |
| Auto-rotacionar | Checkbox | Corrigir orientacao |
| Remover Paginas Brancas | Checkbox | Detectar e remover |
| Qualidade OCR | Select | Normal/Alta/Ultra |

### Limites de Bulk Upload

| Parametro | Valor |
|-----------|-------|
| Tamanho Maximo PDF | 500 MB |
| Paginas Maximas | 2000 |
| Timeout | 30 minutos |

### Fluxos Alternativos

**FA01 - Upload de Multiplos PDFs**
- **Condicao:** Usuario envia varios arquivos
- **Acao:** Sistema concatena em ordem

**FA02 - Upload Parcial**
- **Condicao:** PDF com parte do livro
- **Acao:** Usuario define intervalo de paginas

### Excecoes

**EX01 - PDF Muito Grande**
- **Condicao:** Arquivo > 500MB
- **Acao:** Sistema sugere dividir arquivo

**EX02 - PDF Corrompido**
- **Condicao:** Paginas nao podem ser extraidas
- **Acao:** Sistema indica paginas problematicas

### Pos-condicoes
- Upload aceito
- Processamento iniciado

### Regras de Negocio Aplicaveis
- RN-015.1: Aceita PDF unico com livro completo

---

## UC02 - Dividir PDF em Paginas

### Descricao
Sistema divide automaticamente PDF em paginas individuais.

### Atores
- Sistema (automatico)

### Pre-condicoes
- PDF recebido e validado
- Processamento iniciado

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Abre PDF com biblioteca |
| 2 | - | Conta total de paginas |
| 3 | - | Para cada pagina: |
| 4 | - | - Extrai pagina como imagem |
| 5 | - | - Gera thumbnail |
| 6 | - | - Aplica correcoes (se configurado) |
| 7 | - | - Calcula hash individual |
| 8 | - | - Armazena temporariamente |
| 9 | - | Gera relatorio de processamento |
| 10 | - | Notifica usuario |

### Pipeline de Split

```
[PDF] -> [Extracao] -> [Conversao] -> [Correcao] -> [Armazenamento]
            |              |              |
            v              v              v
        Pagina 1       PNG/TIFF     Rotacao/Corte
        Pagina 2
        ...
        Pagina N
```

### Correcoes Automaticas

| Correcao | Descricao | Configuravel |
|----------|-----------|--------------|
| Rotacao | Corrige orientacao | Sim |
| Deskew | Corrige inclinacao | Sim |
| Crop | Remove margens excessivas | Sim |
| Contraste | Melhora legibilidade | Sim |
| Despeckling | Remove ruidos | Sim |

### Fluxos Alternativos

**FA01 - PDF Protegido**
- **Condicao:** PDF com senha
- **Acao:** Sistema solicita senha

**FA02 - Paginas Problematicas**
- **Condicao:** Algumas paginas falham
- **Acao:** Sistema continua, marca como pendentes

### Excecoes

**EX01 - Memoria Insuficiente**
- **Condicao:** PDF muito grande para memoria
- **Acao:** Sistema processa em lotes menores

### Pos-condicoes
- Paginas extraidas individualmente
- Thumbnails gerados
- Pronto para revisao

### Regras de Negocio Aplicaveis
- RN-015.2: Split automatico em paginas

---

## UC03 - Revisar Divisao de Paginas

### Descricao
Usuario revisa resultado do split e pode fazer ajustes antes de confirmar.

### Atores
- Operador/Escrevente

### Pre-condicoes
- Split concluido
- Paginas aguardando revisao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario acessa revisao | - |
| 2 | - | Exibe grid de thumbnails |
| 3 | - | Exibe numeracao proposta |
| 4 | Usuario revisa cada pagina | - |
| 5 | Usuario pode reordenar | Sistema atualiza numeracao |
| 6 | Usuario pode excluir paginas | Sistema remove da lista |
| 7 | Usuario pode rotacionar | Sistema aplica rotacao |
| 8 | Usuario confirma | - |
| 9 | - | Aplica numeracao final |
| 10 | - | Vincula ao livro |

### Interface de Revisao

```
┌─────────────────────────────────────────────────────┐
│ Revisao de Paginas - Livro A-001                    │
│                                                     │
│ ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐           │
│ │  1  │ │  2  │ │  3  │ │  4  │ │  5  │  ...      │
│ │[img]│ │[img]│ │[img]│ │[img]│ │[img]│           │
│ │ P.1 │ │ P.2 │ │ P.3 │ │ P.4 │ │ P.5 │           │
│ └─────┘ └─────┘ └─────┘ └─────┘ └─────┘           │
│                                                     │
│ [Selecionar Todas] [Rotacionar] [Excluir] [Mover]  │
│                                                     │
│ Total: 150 paginas | Inicio: 1 | Fim: 150          │
│                                                     │
│        [Cancelar]                   [Confirmar]    │
└─────────────────────────────────────────────────────┘
```

### Acoes Disponiveis

| Acao | Descricao |
|------|-----------|
| Reordenar | Arrastar e soltar para mudar ordem |
| Rotacionar | 90, 180, 270 graus |
| Excluir | Remove pagina do lote |
| Dividir | Divide uma pagina em duas |
| Mesclar | Une duas paginas em uma |
| Preview | Amplia para visualizacao |

### Fluxos Alternativos

**FA01 - Reprocessar Pagina**
- **Condicao:** Pagina com problema
- **Acao:** Sistema permite re-upload individual

**FA02 - Inserir Pagina**
- **Condicao:** Pagina faltando
- **Acao:** Usuario pode inserir na posicao

### Excecoes

**EX01 - Timeout de Sessao**
- **Condicao:** Usuario demora muito
- **Acao:** Sistema salva estado, permite continuar

### Pos-condicoes
- Paginas revisadas e confirmadas
- Ordem e numeracao definidas

### Regras de Negocio Aplicaveis
- RN-015.3: Revisao antes de confirmacao

---

## UC04 - Numerar Paginas Sequencialmente

### Descricao
Sistema atribui numeracao sequencial as paginas extraidas.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Paginas extraidas
- Revisao confirmada

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Recebe lista de paginas ordenadas |
| 2 | - | Busca ultima pagina do livro |
| 3 | - | Calcula proxima numeracao |
| 4 | - | Aplica modo de paginacao |
| 5 | - | Atribui numero a cada pagina |
| 6 | - | Valida sequencia |
| 7 | - | Persiste vinculacao |

### Calculo de Numeracao

#### Modo Simplex
```
Pagina Inicial: 51
Paginas: [A, B, C, D, E]

Resultado:
A -> Pagina 51
B -> Pagina 52
C -> Pagina 53
D -> Pagina 54
E -> Pagina 55
```

#### Modo Duplex
```
Pagina Inicial: 51 (impar = frente)
Paginas: [A, B, C, D, E, F]

Resultado:
A -> Pagina 51 (Folha 26, Frente)
B -> Pagina 52 (Folha 26, Verso)
C -> Pagina 53 (Folha 27, Frente)
D -> Pagina 54 (Folha 27, Verso)
E -> Pagina 55 (Folha 28, Frente)
F -> Pagina 56 (Folha 28, Verso)
```

### Fluxos Alternativos

**FA01 - Numeracao com Lacunas**
- **Condicao:** Usuario pulou paginas
- **Acao:** Sistema marca lacunas

### Excecoes

**EX01 - Conflito de Numeracao**
- **Condicao:** Paginas ja existem
- **Acao:** Sistema solicita acao (sobrescrever, renumerar)

### Pos-condicoes
- Paginas numeradas
- Vinculadas ao livro

### Regras de Negocio Aplicaveis
- RN-015.4: Numeracao sequencial automatica

---

## UC05 - Processar Lote em Background

### Descricao
Sistema processa upload grande em background com notificacao ao usuario.

### Atores
- Sistema (job em background)
- Usuario (notificado)

### Pre-condicoes
- Upload iniciado
- Arquivo grande (> 50MB ou > 100 paginas)

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Detecta upload grande |
| 2 | - | Cria job de processamento |
| 3 | - | Retorna ID do job ao usuario |
| 4 | - | Processa em background |
| 5 | - | Atualiza progresso periodicamente |
| 6 | - | Conclui processamento |
| 7 | - | Notifica usuario (email/push) |
| 8 | Usuario acessa resultado | - |

### Status do Job

| Status | Descricao |
|--------|-----------|
| QUEUED | Aguardando na fila |
| PROCESSING | Em processamento |
| SPLITTING | Dividindo paginas |
| REVIEWING | Aguardando revisao |
| COMPLETED | Concluido |
| FAILED | Falhou |

### Monitoramento de Progresso

```
Job: bulk-upload-12345
Status: PROCESSING
Progresso: 65%
Paginas: 98 de 150

[=================>        ] 65%

Tempo Estimado: 3 minutos
```

### Notificacoes

| Evento | Canal | Mensagem |
|--------|-------|----------|
| Iniciado | Push | "Processamento iniciado" |
| 50% | Push | "Metade concluida" |
| Concluido | Email + Push | "Upload concluido, revise" |
| Falha | Email + Push | "Erro no processamento" |

### Fluxos Alternativos

**FA01 - Cancelar Job**
- **Condicao:** Usuario cancela processamento
- **Acao:** Sistema interrompe e limpa

**FA02 - Retomar Job**
- **Condicao:** Job falhou parcialmente
- **Acao:** Sistema permite retomar de onde parou

### Excecoes

**EX01 - Job Timeout**
- **Condicao:** Processamento excede tempo
- **Acao:** Sistema notifica e salva progresso

### Pos-condicoes
- Processamento concluido
- Usuario notificado
- Paginas prontas para revisao

### Regras de Negocio Aplicaveis
- RN-015.5: Processamento assincrono

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-015.1 | RF061 | CN01-CN12 |
| UC02 | RN-015.2 | UC01 | CN13-CN22 |
| UC03 | RN-015.3 | UC02 | CN23-CN35 |
| UC04 | RN-015.4 | UC03 | CN36-CN45 |
| UC05 | RN-015.5 | UC01 | CN46-CN55 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
