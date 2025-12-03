# Casos de Uso - RF012

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF012 - Migracao de Acervo Legado
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Criar Projeto de Migracao | Administrador configura migracao de acervo |
| UC02 | Importar Arquivos em Lote | Sistema processa arquivos legados |
| UC03 | Mapear Metadados | Operador configura correspondencia de campos |
| UC04 | Validar Migracao | Sistema verifica integridade dos dados migrados |
| UC05 | Gerar Relatorio de Migracao | Sistema produz relatorio de status |

---

## UC01 - Criar Projeto de Migracao

### Descricao
Administrador configura um novo projeto de migracao de acervo legado para o sistema GED.

### Atores
- Administrador
- Tabeliao

### Pre-condicoes
- Tenant ativo no sistema
- Usuario com permissao de migracao
- Competencias cadastradas

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Administrador acessa "Migracao > Novo Projeto" | - |
| 2 | - | Exibe formulario de configuracao |
| 3 | Administrador define nome do projeto | - |
| 4 | Administrador seleciona competencia destino | - |
| 5 | Administrador escolhe serie/livro destino | - |
| 6 | Administrador configura mapeamento inicial | - |
| 7 | Administrador confirma criacao | - |
| 8 | - | Cria projeto de migracao |
| 9 | - | Gera estrutura de diretorios |
| 10 | - | Registra no audit log |

### Interface de Configuracao

```
+-------------------------------------------------------------------------+
| Novo Projeto de Migracao                                                |
+-------------------------------------------------------------------------+
|                                                                         |
| Identificacao do Projeto:                                               |
| +---------------------------------------------------------------------+ |
| | Nome: [Migracao Acervo Notas 2020-2024___________________]          | |
| | Descricao: [Migracao de livros digitalizados do sistema anterior]  | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Destino:                                                                |
| Competencia: [NOTAS v]                                                  |
| Serie: [ESCRITURAS v]                                                   |
| Livro inicial: [45___] (proximo disponivel: 45)                        |
|                                                                         |
| Fonte dos Dados:                                                        |
| [*] Upload de arquivos (ZIP/pasta)                                      |
| [ ] Importacao de diretorio de rede                                    |
| [ ] API de sistema legado                                               |
|                                                                         |
| Formato dos Arquivos:                                                   |
| [x] PDF                                                                 |
| [x] TIFF                                                                |
| [x] JPEG                                                                |
| [ ] Outros: [_________]                                                 |
|                                                                         |
| Opcoes de Processamento:                                                |
| [x] Executar OCR automatico                                            |
| [x] Validar integridade SHA-256                                        |
| [x] Gerar thumbnails                                                    |
| [ ] Manter nomes de arquivo originais                                  |
|                                                                         |
|                                         [Cancelar]  [Criar Projeto]    |
+-------------------------------------------------------------------------+
```

### Modelo de Dados

```json
{
  "projeto_id": "uuid",
  "tenant_id": "uuid",
  "nome": "Migracao Acervo Notas 2020-2024",
  "descricao": "Migracao de livros digitalizados do sistema anterior",
  "destino": {
    "competencia_id": "uuid",
    "serie_id": "uuid",
    "livro_inicial": 45
  },
  "fonte": "UPLOAD",
  "formatos_aceitos": ["PDF", "TIFF", "JPEG"],
  "opcoes": {
    "ocr_automatico": true,
    "validar_integridade": true,
    "gerar_thumbnails": true,
    "manter_nomes_originais": false
  },
  "status": "CRIADO",
  "estatisticas": {
    "arquivos_total": 0,
    "arquivos_processados": 0,
    "arquivos_erro": 0,
    "paginas_migradas": 0
  },
  "criado_por": "usuario_id",
  "criado_em": "2025-11-30T10:00:00Z"
}
```

### Fluxos Alternativos

**FA01 - Importacao de Diretorio de Rede**
- **Condicao:** Fonte e diretorio de rede
- **Acao:** Sistema solicita caminho UNC e credenciais

**FA02 - API de Sistema Legado**
- **Condicao:** Integracao via API
- **Acao:** Sistema solicita endpoint e credenciais

### Excecoes

**EX01 - Competencia Invalida**
- **Condicao:** Competencia nao cadastrada
- **Acao:** Sistema exibe erro e solicita selecao valida

### Pos-condicoes
- Projeto de migracao criado
- Estrutura de processamento preparada
- Audit log atualizado

### Regras de Negocio Aplicaveis
- RN-012.1: Projeto de migracao com rastreabilidade

---

## UC02 - Importar Arquivos em Lote

### Descricao
Sistema processa importacao em lote de arquivos do acervo legado.

### Atores
- Administrador
- Sistema (processamento automatico)

### Pre-condicoes
- Projeto de migracao criado
- Arquivos disponiveis para upload

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Administrador acessa projeto | - |
| 2 | Administrador seleciona arquivos/ZIP | - |
| 3 | - | Inicia upload em background |
| 4 | - | Extrai arquivos se ZIP |
| 5 | - | Valida formato de cada arquivo |
| 6 | - | Calcula hash SHA-256 |
| 7 | - | Enfileira para processamento |
| 8 | - | Processa arquivos em paralelo |
| 9 | - | Atualiza progresso em tempo real |

### Interface de Upload

```
+-------------------------------------------------------------------------+
| Importar Arquivos - Migracao Acervo Notas 2020-2024                     |
+-------------------------------------------------------------------------+
|                                                                         |
| Arraste arquivos aqui ou clique para selecionar                        |
| +---------------------------------------------------------------------+ |
| |                                                                     | |
| |                      [   Icone Upload   ]                           | |
| |                                                                     | |
| |     Formatos aceitos: PDF, TIFF, JPEG                              | |
| |     Tamanho maximo: 2GB por arquivo, 50GB por lote                 | |
| |                                                                     | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Arquivos selecionados: 1.247                                           |
| Tamanho total: 4.8 GB                                                  |
|                                                                         |
| Progresso de Upload:                                                    |
| [=================================>                    ] 68% (3.3GB)   |
|                                                                         |
| Arquivos Enviados:                                                      |
| +---------------------------------------------------------------------+ |
| | # | Arquivo              | Tamanho | Status                        | |
| |---|----------------------|---------|-------------------------------| |
| | 1 | livro_45_fl001.pdf   | 2.3 MB  | OK Processado                 | |
| | 2 | livro_45_fl002.pdf   | 1.8 MB  | OK Processado                 | |
| | 3 | livro_45_fl003.pdf   | 2.1 MB  | >> Em processamento           | |
| | 4 | livro_45_fl004.pdf   | 1.9 MB  | - Aguardando                  | |
| | 5 | livro_45_fl005.tiff  | 8.5 MB  | - Aguardando                  | |
| +---------------------------------------------------------------------+ |
|                                                                         |
|                            [Pausar]  [Cancelar]  [Ver Detalhes]        |
+-------------------------------------------------------------------------+
```

### Pipeline de Processamento

```
+-------------------------------------------------------------------------+
| Pipeline de Processamento de Migracao                                   |
+-------------------------------------------------------------------------+
|                                                                         |
|  [Upload] --> [Extracao] --> [Validacao] --> [OCR] --> [Indexacao]     |
|      |            |              |            |            |            |
|      v            v              v            v            v            |
|  [Fila S3]   [Temp Dir]    [Checksum]    [Tesseract]  [Elastic]        |
|                                 |                          |            |
|                                 v                          v            |
|                          [Postgres]              [Storage WORM]         |
|                                                                         |
+-------------------------------------------------------------------------+
```

### Fluxos Alternativos

**FA01 - Arquivo Corrompido**
- **Condicao:** Arquivo nao pode ser lido
- **Acao:** Sistema marca como erro e continua com proximos

**FA02 - Pausar Processamento**
- **Condicao:** Usuario pausa migracao
- **Acao:** Sistema salva estado e permite retomada

### Excecoes

**EX01 - Espaco Insuficiente**
- **Condicao:** Quota excedida
- **Acao:** Sistema pausa e notifica administrador

### Pos-condicoes
- Arquivos importados
- Hash calculado para cada arquivo
- Fila de processamento populada

### Regras de Negocio Aplicaveis
- RN-012.2: Processamento em lote com retomada
- RN-012.3: Validacao de formato na entrada

---

## UC03 - Mapear Metadados

### Descricao
Operador configura correspondencia entre campos do sistema legado e campos do GED.

### Atores
- Administrador
- Operador

### Pre-condicoes
- Projeto de migracao criado
- Amostra de arquivos disponivel

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Operador acessa "Mapeamento" | - |
| 2 | - | Exibe campos de origem detectados |
| 3 | - | Lista campos de destino disponiveis |
| 4 | Operador associa campos | - |
| 5 | Operador define transformacoes | - |
| 6 | Operador testa mapeamento | - |
| 7 | - | Valida amostra de dados |
| 8 | Operador confirma mapeamento | - |

### Interface de Mapeamento

```
+-------------------------------------------------------------------------+
| Mapeamento de Metadados                                                 |
+-------------------------------------------------------------------------+
|                                                                         |
| Fonte: Arquivo CSV de metadados                                        |
|                                                                         |
| Campos de Origem          Transformacao       Campos de Destino        |
| +-------------------+     +-------------+     +-------------------+     |
| | NUM_LIVRO         | --> | [Direto v]  | --> | numero_livro      |     |
| | NUM_FOLHA         | --> | [Direto v]  | --> | numero_folha      |     |
| | DT_ATO            | --> | [Data v]    | --> | data_ato          |     |
| | PARTES_NOME       | --> | [Split v]   | --> | partes.nome       |     |
| | VALOR_ATO         | --> | [Monetario] | --> | valor             |     |
| | TIPO_ESCRITURA    | --> | [Mapear v]  | --> | tipo_ato_id       |     |
| | OBSERVACOES       | --> | [Direto v]  | --> | observacoes       |     |
| | [+ Adicionar]     |                         | [+ Campo Custom]  |     |
| +-------------------+                         +-------------------+     |
|                                                                         |
| Mapeamento de Valores (TIPO_ESCRITURA --> tipo_ato_id):                |
| +---------------------------------------------------------------------+ |
| | Valor Origem        | Valor Destino (tipo_ato_id)                   | |
| |---------------------|-----------------------------------------------| |
| | COMPRA_VENDA        | 1 - Escritura de Compra e Venda               | |
| | DOACAO              | 2 - Escritura de Doacao                       | |
| | PROCURACAO          | 3 - Procuracao Publica                        | |
| | INVENTARIO          | 4 - Inventario Extrajudicial                  | |
| | OUTROS              | 99 - Outros                                   | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Amostra de Teste:                                                       |
| +---------------------------------------------------------------------+ |
| | Arquivo: livro_45_fl001.pdf                                         | |
| | Dados extraidos:                                                    | |
| |   numero_livro: 45                                                  | |
| |   numero_folha: 1                                                   | |
| |   data_ato: 2020-01-15                                              | |
| |   partes: ["Joao Silva", "Maria Santos"]                            | |
| |   valor: 150000.00                                                  | |
| |   tipo_ato_id: 1                                                    | |
| | Status: OK Validado com sucesso                                     | |
| +---------------------------------------------------------------------+ |
|                                                                         |
|                                  [Testar Amostra]  [Salvar Mapeamento] |
+-------------------------------------------------------------------------+
```

### Transformacoes Disponiveis

| Tipo | Descricao | Exemplo |
|------|-----------|---------|
| Direto | Copia sem alteracao | "ABC" -> "ABC" |
| Data | Converte formato de data | "15/01/2020" -> "2020-01-15" |
| Split | Divide por separador | "A;B;C" -> ["A","B","C"] |
| Monetario | Formata valor monetario | "150.000,00" -> 150000.00 |
| Mapear | Traduz valores pre-definidos | "COMPRA_VENDA" -> 1 |
| Regex | Extrai por expressao regular | "Livro 45" -> 45 |
| Concatenar | Junta multiplos campos | "{campo1} - {campo2}" |

### Pos-condicoes
- Mapeamento configurado
- Transformacoes definidas
- Validacao de amostra realizada

### Regras de Negocio Aplicaveis
- RN-012.4: Mapeamento flexivel de campos
- RN-012.5: Transformacao de dados na migracao

---

## UC04 - Validar Migracao

### Descricao
Sistema verifica integridade e completude dos dados migrados.

### Atores
- Sistema (automatico)
- Administrador (revisao)

### Pre-condicoes
- Arquivos importados
- Metadados mapeados

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Sistema inicia validacao | - |
| 2 | - | Verifica integridade dos arquivos |
| 3 | - | Valida sequencia de folhas |
| 4 | - | Confere metadados obrigatorios |
| 5 | - | Detecta duplicidades |
| 6 | - | Verifica consistencia de dados |
| 7 | - | Gera relatorio de validacao |
| 8 | Administrador revisa erros | - |
| 9 | Administrador aprova ou corrige | - |

### Interface de Validacao

```
+-------------------------------------------------------------------------+
| Validacao da Migracao - Acervo Notas 2020-2024                          |
+-------------------------------------------------------------------------+
|                                                                         |
| Status Geral: ATENCAO - 12 itens requerem revisao                      |
|                                                                         |
| Resumo:                                                                 |
| +-------------------+-------------------+-------------------+           |
| | Arquivos          | Metadados         | Sequencia         |           |
| |      1.247        |      1.235        |   12 gaps         |           |
| |   OK 100%         |   OK 99.0%        |  ! Atencao        |           |
| +-------------------+-------------------+-------------------+           |
|                                                                         |
| Verificacoes:                                                           |
| +---------------------------------------------------------------------+ |
| | Verificacao                      | Status    | Detalhes            | |
| |----------------------------------|-----------|---------------------| |
| | Integridade SHA-256              | OK 1247/1247                    | |
| | Formato de arquivo               | OK 1247/1247                    | |
| | Metadados obrigatorios           | !  1235/1247 (12 incompletos)   | |
| | Sequencia de folhas              | !  Livro 45: gaps nas fls 78-82 | |
| | Duplicidades                     | OK Nenhuma encontrada           | |
| | Consistencia de datas            | OK 1247/1247                    | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Itens com Pendencia:                                                    |
| +---------------------------------------------------------------------+ |
| | # | Arquivo            | Problema                    | Acao        | |
| |---|--------------------|-----------------------------|-------------| |
| | 1 | livro_45_fl078.pdf | Metadados incompletos       | [Editar]    | |
| | 2 | livro_45_fl079.pdf | Arquivo nao encontrado      | [Buscar]    | |
| | 3 | livro_45_fl080.pdf | Arquivo nao encontrado      | [Buscar]    | |
| | 4 | livro_45_fl081.pdf | Arquivo nao encontrado      | [Buscar]    | |
| | 5 | livro_45_fl082.pdf | Arquivo nao encontrado      | [Buscar]    | |
| +---------------------------------------------------------------------+ |
|                                                                         |
|           [Ignorar Pendencias]  [Corrigir Todos]  [Aprovar Migracao]  |
+-------------------------------------------------------------------------+
```

### Tipos de Validacao

| Validacao | Descricao | Severidade |
|-----------|-----------|------------|
| Integridade | Hash SHA-256 corresponde | CRITICA |
| Formato | Arquivo e valido e legivel | CRITICA |
| Metadados | Campos obrigatorios preenchidos | ALTA |
| Sequencia | Folhas em ordem sem gaps | MEDIA |
| Duplicidade | Nao ha arquivos duplicados | MEDIA |
| Consistencia | Datas e valores coerentes | BAIXA |

### Pos-condicoes
- Validacao executada
- Pendencias identificadas
- Relatorio gerado

### Regras de Negocio Aplicaveis
- RN-012.6: Validacao obrigatoria antes de finalizacao
- RN-012.7: Gaps de sequencia requerem justificativa

---

## UC05 - Gerar Relatorio de Migracao

### Descricao
Sistema produz relatorio completo do status e resultados da migracao.

### Atores
- Administrador
- Sistema (automatico)

### Pre-condicoes
- Projeto de migracao existente

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Administrador solicita relatorio | - |
| 2 | - | Coleta estatisticas do projeto |
| 3 | - | Compila erros e pendencias |
| 4 | - | Gera documento estruturado |
| 5 | - | Disponibiliza para download |

### Estrutura do Relatorio

```
+-------------------------------------------------------------------------+
|                    RELATORIO DE MIGRACAO DE ACERVO                      |
|                                                                         |
| ========================================================================|
|                                                                         |
| 1. IDENTIFICACAO DO PROJETO                                             |
| ------------------------------------------------------------------------+
| Projeto: Migracao Acervo Notas 2020-2024                               |
| ID: MIG-2025-001                                                        |
| Responsavel: Dr. Joao da Silva (admin@cartorio.com.br)                 |
|                                                                         |
| Periodo de Execucao:                                                    |
| Inicio: 25/11/2025 08:00                                               |
| Termino: 30/11/2025 14:30                                              |
| Duracao Total: 5 dias, 6 horas e 30 minutos                            |
|                                                                         |
| 2. RESUMO ESTATISTICO                                                   |
| ------------------------------------------------------------------------+
| Arquivos processados: 1.247                                             |
| Arquivos com sucesso: 1.235 (99.0%)                                    |
| Arquivos com erro: 12 (1.0%)                                           |
|                                                                         |
| Paginas migradas: 2.494 (frente e verso)                               |
| Tamanho total: 4.8 GB                                                   |
|                                                                         |
| Livros criados: 5 (Livros 45-49)                                       |
| Folhas por livro: ~250                                                  |
|                                                                         |
| 3. DETALHAMENTO POR LIVRO                                               |
| ------------------------------------------------------------------------+
| Livro 45: 300 folhas - OK                                              |
| Livro 46: 280 folhas - OK                                              |
| Livro 47: 267 folhas - OK                                              |
| Livro 48: 250 folhas - 4 gaps (justificados)                           |
| Livro 49: 150 folhas - OK (em andamento no legado)                     |
|                                                                         |
| 4. ERROS E PENDENCIAS                                                   |
| ------------------------------------------------------------------------+
| 4.1. Arquivos nao processados (12):                                    |
|   - Folhas 78-82 do Livro 45: Arquivos ausentes no acervo original     |
|   - Justificativa: Folhas em branco no livro fisico                    |
|                                                                         |
| 4.2. Metadados incompletos (7):                                        |
|   - Folhas 100, 150, 200 do Livro 46: Campo "partes" vazio            |
|   - Acao: Completados manualmente apos migracao                        |
|                                                                         |
| 5. VERIFICACOES DE INTEGRIDADE                                         |
| ------------------------------------------------------------------------+
| [OK] Todos os hashes SHA-256 verificados e corretos                    |
| [OK] Sequencia de folhas validada (com gaps justificados)              |
| [OK] Assinaturas digitais dos livros originais preservadas             |
|                                                                         |
| 6. ASSINATURAS                                                          |
| ------------------------------------------------------------------------+
| Executado por: Admin Sistema                                            |
| Aprovado por: Dr. Joao da Silva (Tabeliao)                             |
| Data de aprovacao: 30/11/2025 14:30                                    |
|                                                                         |
| ========================================================================|
| Relatorio gerado automaticamente pelo Sistema GED Notarial v3.0        |
| Data de geracao: 30/11/2025 15:00                                      |
+-------------------------------------------------------------------------+
```

### Formatos de Exportacao

| Formato | Uso |
|---------|-----|
| PDF | Documento oficial para arquivo |
| CSV | Dados para analise em planilha |
| JSON | Integracao com outros sistemas |

### Pos-condicoes
- Relatorio gerado
- Disponivel para download
- Registro no audit log

### Regras de Negocio Aplicaveis
- RN-012.8: Relatorio de migracao obrigatorio
- RN-012.9: Aprovacao do tabeliao para finalizacao

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-012.1 | RF002, RF005 | CN01-CN10 |
| UC02 | RN-012.2, RN-012.3 | UC01 | CN11-CN25 |
| UC03 | RN-012.4, RN-012.5 | UC01 | CN26-CN35 |
| UC04 | RN-012.6, RN-012.7 | UC02, UC03 | CN36-CN48 |
| UC05 | RN-012.8, RN-012.9 | UC04 | CN49-CN55 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
