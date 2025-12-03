# Casos de Uso - RF021

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF021 - Indexacao com Metadados
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Indexar Documento | Sistema indexa documento para busca |
| UC02 | Extrair Metadados | Sistema extrai metadados automaticamente |
| UC03 | Editar Metadados | Usuario ajusta metadados extraidos |
| UC04 | Configurar Schema de Metadados | Admin define campos por tipo |
| UC05 | Reindexar Documento | Sistema atualiza indice existente |

---

## UC01 - Indexar Documento

### Descricao
Sistema indexa documento para permitir busca full-text e por metadados.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Documento processado
- OCR concluido (se aplicavel)

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Recebe documento processado |
| 2 | - | Extrai texto do OCR |
| 3 | - | Extrai metadados |
| 4 | - | Normaliza conteudo |
| 5 | - | Tokeniza texto |
| 6 | - | Aplica stemming |
| 7 | - | Gera indice invertido |
| 8 | - | Armazena no Elasticsearch |

### Pipeline de Indexacao

```
[DOCUMENTO] -> [EXTRACAO] -> [NORMALIZACAO] -> [TOKENIZACAO] -> [INDICE]
                   |              |                 |              |
                   v              v                 v              v
               Texto OCR      Remove         Quebra em         Insere no
               Metadados      acentos        palavras          Elasticsearch
                             Lowercase       Stemming
```

### Estrutura do Indice

```json
{
  "document_id": "uuid",
  "tenant_id": "uuid",
  "content": "texto completo do documento...",
  "metadata": {
    "tipo": "CERTIDAO_NASCIMENTO",
    "livro": "A-001",
    "pagina": 15,
    "data_registro": "2025-01-15",
    "nomes": ["Joao Silva", "Maria Santos"],
    "cpfs": ["123.456.789-00"]
  },
  "created_at": "2025-11-30T14:00:00Z",
  "indexed_at": "2025-11-30T14:00:05Z"
}
```

### Campos Indexados

| Campo | Tipo | Analisador | Busca |
|-------|------|------------|-------|
| content | text | brazilian | Full-text |
| nomes | text | name_analyzer | Fuzzy |
| cpfs | keyword | - | Exato |
| datas | date | - | Range |
| livro | keyword | - | Exato |
| tipo | keyword | - | Filtro |

### Fluxos Alternativos

**FA01 - Indexacao Parcial**
- **Condicao:** Apenas metadados disponiveis
- **Acao:** Sistema indexa sem full-text

**FA02 - Atualizacao de Indice**
- **Condicao:** Documento ja indexado
- **Acao:** Sistema atualiza registro

### Excecoes

**EX01 - Elasticsearch Indisponivel**
- **Condicao:** Servico offline
- **Acao:** Sistema enfileira para retry

### Pos-condicoes
- Documento indexado
- Disponivel para busca

### Regras de Negocio Aplicaveis
- RN-021.1: Indexacao automatica

---

## UC02 - Extrair Metadados

### Descricao
Sistema extrai metadados automaticamente do conteudo do documento.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Texto OCR disponivel

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Recebe texto do OCR |
| 2 | - | Identifica tipo de documento |
| 3 | - | Aplica extratores especificos |
| 4 | - | Extrai entidades nomeadas |
| 5 | - | Valida dados extraidos |
| 6 | - | Armazena metadados |

### Extratores por Tipo de Documento

| Tipo | Campos Extraidos |
|------|------------------|
| Certidao Nascimento | Nome, Pai, Mae, Data Nascimento, Local |
| Certidao Casamento | Nomes Conjuges, Data Casamento, Regime |
| Escritura | Partes, Imovel, Valor, Data |
| Procuracao | Outorgante, Outorgado, Poderes |

### Padroes de Extracao (Regex/NER)

| Entidade | Padrao | Exemplo |
|----------|--------|---------|
| CPF | \d{3}\.\d{3}\.\d{3}-\d{2} | 123.456.789-00 |
| CNPJ | \d{2}\.\d{3}\.\d{3}/\d{4}-\d{2} | 12.345.678/0001-00 |
| Data | \d{2}/\d{2}/\d{4} | 15/01/2025 |
| Nome | NER (Pessoa) | Joao da Silva |
| Endereco | NER (Local) | Rua das Flores, 123 |

### Confianca da Extracao

| Nivel | Score | Acao |
|-------|-------|------|
| Alta | > 0.9 | Aceita automatico |
| Media | 0.7-0.9 | Sugere para revisao |
| Baixa | < 0.7 | Requer confirmacao |

### Fluxos Alternativos

**FA01 - Tipo Nao Identificado**
- **Condicao:** Sistema nao reconhece tipo
- **Acao:** Aplica extratores genericos

**FA02 - Extracao Manual**
- **Condicao:** Confianca muito baixa
- **Acao:** Marca para indexacao manual

### Excecoes

**EX01 - Texto Ilegivel**
- **Condicao:** OCR com baixa qualidade
- **Acao:** Sistema extrai o possivel

### Pos-condicoes
- Metadados extraidos
- Scores de confianca calculados

### Regras de Negocio Aplicaveis
- RN-021.2: Extracao automatica de metadados

---

## UC03 - Editar Metadados

### Descricao
Usuario ajusta metadados extraidos automaticamente.

### Atores
- Operador/Escrevente

### Pre-condicoes
- Documento com metadados extraidos
- Usuario com permissao de edicao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario acessa documento | - |
| 2 | Clica em "Editar Metadados" | - |
| 3 | - | Exibe formulario com dados extraidos |
| 4 | - | Destaca campos com baixa confianca |
| 5 | Usuario corrige/completa campos | - |
| 6 | Usuario salva | - |
| 7 | - | Valida dados |
| 8 | - | Atualiza metadados |
| 9 | - | Reindexar documento |

### Interface de Edicao

```
┌─────────────────────────────────────────────────────────┐
│ Metadados do Documento                                  │
├─────────────────────────────────────────────────────────┤
│ Tipo: Certidao de Nascimento                           │
│                                                         │
│ Nome: [Joao da Silva Santos          ] ✓ 95%           │
│ Data Nasc: [15/01/2025               ] ✓ 98%           │
│ Nome Pai: [Jose Santos               ] ⚠ 72%           │
│ Nome Mae: [                          ] ✗ Nao detectado │
│ Local: [Sao Paulo - SP               ] ✓ 90%           │
│                                                         │
│ ┌─────────────────────────────────────────────────┐    │
│ │ Texto OCR (referencia)                          │    │
│ │ ...nasceu Joao da Silva Santos, filho de       │    │
│ │ Jose Santos e Maria Oliveira, na cidade...     │    │
│ └─────────────────────────────────────────────────┘    │
│                                                         │
│ [Cancelar]                              [Salvar]        │
└─────────────────────────────────────────────────────────┘
```

### Validacoes de Campo

| Campo | Validacao |
|-------|-----------|
| CPF | Digito verificador |
| Data | Formato e validade |
| Nome | Nao vazio, caracteres validos |
| Livro | Existe no sistema |

### Fluxos Alternativos

**FA01 - Edicao em Lote**
- **Condicao:** Admin seleciona multiplos docs
- **Acao:** Sistema permite edicao em massa

### Excecoes

**EX01 - CPF Invalido**
- **Condicao:** Digito verificador incorreto
- **Acao:** Sistema alerta e bloqueia

### Pos-condicoes
- Metadados atualizados
- Documento reindexado
- Log de alteracao registrado

### Regras de Negocio Aplicaveis
- RN-021.3: Edicao manual permitida

---

## UC04 - Configurar Schema de Metadados

### Descricao
Administrador define campos de metadados por tipo de documento.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario com permissao de configuracao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa "Config > Schemas" | - |
| 2 | - | Lista tipos de documento |
| 3 | Admin seleciona tipo | - |
| 4 | - | Exibe schema atual |
| 5 | Admin adiciona/edita campos | - |
| 6 | Admin define obrigatoriedade | - |
| 7 | Admin define extratores | - |
| 8 | Admin salva | - |
| 9 | - | Valida e aplica schema |

### Definicao de Campo

| Atributo | Tipo | Descricao |
|----------|------|-----------|
| Nome | Texto | Identificador do campo |
| Label | Texto | Nome exibido |
| Tipo | Select | text, number, date, cpf, etc |
| Obrigatorio | Boolean | Campo mandatorio |
| Extrator | Select | Regex, NER, Manual |
| Padrao | Regex | Padrao de extracao |
| Validacao | Config | Regras de validacao |

### Tipos de Campo Suportados

| Tipo | Descricao | Validacao |
|------|-----------|-----------|
| text | Texto livre | Length |
| number | Numerico | Range |
| date | Data | Formato |
| cpf | CPF | Digito verificador |
| cnpj | CNPJ | Digito verificador |
| email | E-mail | Formato |
| phone | Telefone | Formato |
| select | Lista de opcoes | Enum |

### Schema Exemplo (Certidao Nascimento)

```json
{
  "tipo": "CERTIDAO_NASCIMENTO",
  "campos": [
    {"nome": "nome_registrado", "tipo": "text", "obrigatorio": true},
    {"nome": "data_nascimento", "tipo": "date", "obrigatorio": true},
    {"nome": "hora_nascimento", "tipo": "time", "obrigatorio": false},
    {"nome": "nome_pai", "tipo": "text", "obrigatorio": false},
    {"nome": "nome_mae", "tipo": "text", "obrigatorio": true},
    {"nome": "local_nascimento", "tipo": "text", "obrigatorio": true},
    {"nome": "matricula", "tipo": "text", "obrigatorio": true}
  ]
}
```

### Fluxos Alternativos

**FA01 - Importar Schema**
- **Condicao:** Admin tem template externo
- **Acao:** Sistema importa JSON/YAML

### Excecoes

**EX01 - Schema em Uso**
- **Condicao:** Documentos usando schema
- **Acao:** Sistema alerta impacto da alteracao

### Pos-condicoes
- Schema configurado
- Novos documentos usarao schema

### Regras de Negocio Aplicaveis
- RN-021.4: Schema configuravel por tipo

---

## UC05 - Reindexar Documento

### Descricao
Sistema atualiza indice de busca de documento existente.

### Atores
- Sistema (automatico)
- Administrador (manual)

### Pre-condicoes
- Documento existe
- Alteracao nos metadados ou conteudo

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Detecta necessidade de reindexacao |
| 2 | - | Busca documento atual no indice |
| 3 | - | Atualiza campos modificados |
| 4 | - | Recalcula relevancia |
| 5 | - | Persiste no Elasticsearch |
| 6 | - | Atualiza timestamp |

### Gatilhos de Reindexacao

| Gatilho | Descricao |
|---------|-----------|
| Edicao de Metadados | Usuario alterou campos |
| Reprocessamento OCR | Novo texto extraido |
| Mudanca de Schema | Schema do tipo alterado |
| Reindexacao Manual | Admin solicita |
| Migracao | Upgrade do sistema |

### Reindexacao em Massa

```
┌─────────────────────────────────────────────┐
│ Reindexacao em Massa                        │
│                                             │
│ Escopo: [Tipo: Certidao Nascimento v]       │
│ Periodo: [01/01/2024] ate [31/12/2024]      │
│                                             │
│ Documentos: 15.234                          │
│ Tempo Estimado: ~45 minutos                 │
│                                             │
│ [ ] Reprocessar OCR tambem                  │
│ [ ] Aplicar novo schema                     │
│                                             │
│ [Cancelar]              [Iniciar]           │
└─────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Reindexacao Parcial**
- **Condicao:** Apenas alguns campos mudaram
- **Acao:** Sistema atualiza apenas campos afetados

### Excecoes

**EX01 - Indice Corrompido**
- **Condicao:** Documento nao encontrado no indice
- **Acao:** Sistema recria entrada

### Pos-condicoes
- Indice atualizado
- Busca reflete alteracoes

### Regras de Negocio Aplicaveis
- RN-021.5: Reindexacao automatica

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-021.1 | RF020 | CN01-CN12 |
| UC02 | RN-021.2 | UC01 | CN13-CN25 |
| UC03 | RN-021.3 | UC02 | CN26-CN35 |
| UC04 | RN-021.4 | - | CN36-CN45 |
| UC05 | RN-021.5 | UC01 | CN46-CN55 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
