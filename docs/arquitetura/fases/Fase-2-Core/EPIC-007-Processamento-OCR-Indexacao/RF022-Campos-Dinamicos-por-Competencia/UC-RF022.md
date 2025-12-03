# Casos de Uso - RF022

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF022 - Campos Dinamicos por Competencia
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Configurar Campos por Competencia | Admin define campos para cada competencia |
| UC02 | Renderizar Formulario Dinamico | Sistema gera formulario baseado em config |
| UC03 | Validar Campos Obrigatorios | Sistema valida preenchimento |
| UC04 | Herdar Campos de Competencia | Sistema aplica heranca de campos |

---

## UC01 - Configurar Campos por Competencia

### Descricao
Administrador define campos especificos para cada competencia do cartorio.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario com permissao de configuracao
- Competencias cadastradas

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa "Config > Campos Dinamicos" | - |
| 2 | - | Lista competencias |
| 3 | Admin seleciona competencia | - |
| 4 | - | Exibe campos configurados |
| 5 | Admin adiciona novo campo | - |
| 6 | - | Exibe formulario de campo |
| 7 | Admin define atributos | - |
| 8 | Admin salva | - |
| 9 | - | Valida e persiste |

### Competencias e Campos Especificos

| Competencia | Campos Especificos |
|-------------|--------------------|
| CIVIL | Nome Registrado, Filiacao, Data Evento, Local Evento |
| NOTAS | Partes, Valor, Tipo Ato, Selo |
| RTD | Titulo, Apresentante, Protocolo, Prenotacao |
| PROTESTO | Devedor, Credor, Valor, Data Vencimento |
| IMOVEIS | Matricula, Area, Confrontacoes, Proprietario |

### Definicao de Campo Dinamico

| Atributo | Tipo | Descricao |
|----------|------|-----------|
| id | UUID | Identificador unico |
| competencia_id | UUID | Competencia associada |
| nome | string | Nome do campo |
| label | string | Label para exibicao |
| tipo | enum | text, number, date, select, etc |
| obrigatorio | boolean | Campo mandatorio |
| ordem | number | Ordem de exibicao |
| mascara | string | Mascara de entrada |
| validacao | json | Regras de validacao |
| opcoes | array | Lista para select/radio |
| valor_padrao | any | Valor default |
| visivel | boolean | Campo visivel |
| editavel | boolean | Campo editavel |

### Interface de Configuracao

```
┌─────────────────────────────────────────────────────────────┐
│ Campos Dinamicos - CIVIL                                    │
├─────────────────────────────────────────────────────────────┤
│ [+ Adicionar Campo]                                         │
│                                                             │
│ # | Campo          | Tipo   | Obrigatorio | Acoes          │
│---|----------------|--------|-------------|----------------|
│ 1 | nome_registrado| text   | Sim         | [E] [X] [↑][↓]│
│ 2 | data_evento    | date   | Sim         | [E] [X] [↑][↓]│
│ 3 | nome_pai       | text   | Nao         | [E] [X] [↑][↓]│
│ 4 | nome_mae       | text   | Sim         | [E] [X] [↑][↓]│
│ 5 | local_evento   | text   | Sim         | [E] [X] [↑][↓]│
│ 6 | observacoes    | textarea| Nao        | [E] [X] [↑][↓]│
│                                                             │
│ [Cancelar]                                      [Salvar]    │
└─────────────────────────────────────────────────────────────┘
```

### Tipos de Campo Suportados

| Tipo | Componente | Validacoes |
|------|------------|------------|
| text | Input texto | minLength, maxLength, pattern |
| textarea | Textarea | minLength, maxLength |
| number | Input numerico | min, max, step |
| date | Datepicker | min, max |
| time | Timepicker | - |
| datetime | Datetimepicker | - |
| select | Dropdown | opcoes |
| radio | Radio group | opcoes |
| checkbox | Checkbox | - |
| cpf | Input CPF | validacao digito |
| cnpj | Input CNPJ | validacao digito |
| phone | Input telefone | mascara |
| money | Input moeda | decimals |
| file | Upload arquivo | accept, maxSize |

### Fluxos Alternativos

**FA01 - Duplicar Campo**
- **Condicao:** Admin quer copiar campo existente
- **Acao:** Sistema clona com novo ID

**FA02 - Importar Campos**
- **Condicao:** Admin tem config externa
- **Acao:** Sistema importa JSON

### Excecoes

**EX01 - Campo em Uso**
- **Condicao:** Documentos usando o campo
- **Acao:** Sistema alerta, permite soft-delete

### Pos-condicoes
- Campos configurados
- Formularios usarao nova config

### Regras de Negocio Aplicaveis
- RN-022.1: Campos por competencia

---

## UC02 - Renderizar Formulario Dinamico

### Descricao
Sistema gera formulario de metadados baseado na configuracao da competencia.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Competencia identificada
- Campos configurados

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Identifica competencia do documento |
| 2 | - | Busca campos configurados |
| 3 | - | Ordena por prioridade |
| 4 | - | Gera componentes de formulario |
| 5 | - | Aplica validacoes |
| 6 | - | Renderiza formulario |

### Processo de Renderizacao

```
[COMPETENCIA] -> [BUSCA CAMPOS] -> [ORDENA] -> [GERA COMPONENTES] -> [RENDERIZA]
                      |                            |
                      v                            v
                 config.json                   <form>
                                                 <input>
                                                 <select>
                                                 ...
                                               </form>
```

### Formulario Gerado (Exemplo CIVIL)

```html
<form class="formulario-dinamico">
  <!-- Campo: nome_registrado -->
  <div class="campo obrigatorio">
    <label>Nome do Registrado *</label>
    <input type="text"
           name="nome_registrado"
           required
           maxlength="200"
           placeholder="Nome completo">
  </div>

  <!-- Campo: data_evento -->
  <div class="campo obrigatorio">
    <label>Data do Evento *</label>
    <input type="date"
           name="data_evento"
           required>
  </div>

  <!-- Campo: tipo_certidao -->
  <div class="campo obrigatorio">
    <label>Tipo de Certidao *</label>
    <select name="tipo_certidao" required>
      <option value="">Selecione...</option>
      <option value="NASCIMENTO">Nascimento</option>
      <option value="CASAMENTO">Casamento</option>
      <option value="OBITO">Obito</option>
    </select>
  </div>
</form>
```

### Responsividade

| Dispositivo | Layout |
|-------------|--------|
| Desktop | 2-3 colunas |
| Tablet | 2 colunas |
| Mobile | 1 coluna |

### Fluxos Alternativos

**FA01 - Campos Condicionais**
- **Condicao:** Campo depende de outro
- **Acao:** Sistema mostra/esconde dinamicamente

**FA02 - Valores Pre-Preenchidos**
- **Condicao:** Dados extraidos por OCR
- **Acao:** Sistema preenche automaticamente

### Excecoes

**EX01 - Sem Campos Configurados**
- **Condicao:** Competencia sem campos
- **Acao:** Sistema usa campos genericos

### Pos-condicoes
- Formulario renderizado
- Pronto para preenchimento

### Regras de Negocio Aplicaveis
- RN-022.2: Renderizacao dinamica

---

## UC03 - Validar Campos Obrigatorios

### Descricao
Sistema valida preenchimento dos campos obrigatorios antes de salvar.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Formulario preenchido
- Usuario tentando salvar

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario clica em "Salvar" | - |
| 2 | - | Coleta dados do formulario |
| 3 | - | Identifica campos obrigatorios |
| 4 | - | Valida preenchimento |
| 5 | - | Valida formato de cada campo |
| 6 | - | Executa validacoes customizadas |
| 7 | - | Retorna resultado |

### Tipos de Validacao

| Validacao | Descricao | Mensagem Erro |
|-----------|-----------|---------------|
| required | Campo obrigatorio | "Campo X e obrigatorio" |
| minLength | Tamanho minimo | "Campo X deve ter no minimo Y caracteres" |
| maxLength | Tamanho maximo | "Campo X excede Y caracteres" |
| pattern | Formato regex | "Campo X esta em formato invalido" |
| min | Valor minimo | "Campo X deve ser maior que Y" |
| max | Valor maximo | "Campo X deve ser menor que Y" |
| email | Formato email | "E-mail invalido" |
| cpf | CPF valido | "CPF invalido" |
| cnpj | CNPJ valido | "CNPJ invalido" |
| date | Data valida | "Data invalida" |
| custom | Funcao customizada | Mensagem customizada |

### Resultado da Validacao

```json
{
  "valido": false,
  "erros": [
    {
      "campo": "nome_registrado",
      "tipo": "required",
      "mensagem": "Nome do Registrado e obrigatorio"
    },
    {
      "campo": "cpf",
      "tipo": "cpf",
      "mensagem": "CPF invalido"
    }
  ],
  "alertas": [
    {
      "campo": "observacoes",
      "tipo": "info",
      "mensagem": "Campo opcional nao preenchido"
    }
  ]
}
```

### Exibicao de Erros

```
┌─────────────────────────────────────────────┐
│ ⚠ Corrija os erros abaixo:                  │
│                                             │
│ • Nome do Registrado e obrigatorio          │
│ • CPF invalido                              │
│                                             │
│ Nome: [                    ] ← Campo vazio  │
│ CPF:  [123.456.789-99      ] ← CPF invalido │
│ Data: [15/01/2025          ] ✓              │
│                                             │
│ [Cancelar]                      [Corrigir]  │
└─────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Salvar Rascunho**
- **Condicao:** Usuario quer salvar incompleto
- **Acao:** Sistema permite com status "RASCUNHO"

### Excecoes

**EX01 - Validacao Customizada Falha**
- **Condicao:** Regra de negocio especifica
- **Acao:** Sistema exibe mensagem customizada

### Pos-condicoes
- Validacao executada
- Erros exibidos ou dados salvos

### Regras de Negocio Aplicaveis
- RN-022.3: Validacao obrigatoria

---

## UC04 - Herdar Campos de Competencia

### Descricao
Sistema aplica heranca de campos entre competencias relacionadas.

### Atores
- Sistema (automatico)
- Administrador (configuracao)

### Pre-condicoes
- Competencias configuradas
- Hierarquia definida

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Admin acessa config de heranca | - |
| 2 | - | Exibe competencias e hierarquia |
| 3 | Admin define competencia pai | - |
| 4 | Admin seleciona campos herdados | - |
| 5 | Admin salva | - |
| 6 | - | Aplica heranca |

### Modelo de Heranca

```
CARTORIO (base)
├── campos: [tenant_id, selo, data_pratica]
│
├── CIVIL
│   ├── herda: [selo, data_pratica]
│   ├── campos: [nome_registrado, filiacao, data_evento]
│   │
│   ├── NASCIMENTO
│   │   ├── herda: [nome_registrado, filiacao, data_evento]
│   │   └── campos: [hora_nascimento, local_nascimento, dnv]
│   │
│   └── CASAMENTO
│       ├── herda: [nome_registrado, data_evento]
│       └── campos: [conjuge1, conjuge2, regime_bens]
│
└── NOTAS
    ├── herda: [selo, data_pratica]
    └── campos: [partes, valor, tipo_ato]
```

### Interface de Heranca

```
┌─────────────────────────────────────────────────────────┐
│ Heranca de Campos - NASCIMENTO                          │
├─────────────────────────────────────────────────────────┤
│ Competencia Pai: [CIVIL           v]                    │
│                                                         │
│ Campos Herdados:                                        │
│ [x] nome_registrado (text, obrigatorio)                 │
│ [x] filiacao (text, obrigatorio)                        │
│ [x] data_evento (date, obrigatorio)                     │
│ [ ] local_evento (text, opcional)                       │
│                                                         │
│ Campos Proprios:                                        │
│ • hora_nascimento (time)                                │
│ • local_nascimento (text)                               │
│ • dnv (text) - Declaracao Nascido Vivo                  │
│                                                         │
│ [Cancelar]                              [Salvar]        │
└─────────────────────────────────────────────────────────┘
```

### Resolucao de Conflitos

| Conflito | Resolucao |
|----------|-----------|
| Mesmo nome de campo | Campo filho sobrescreve |
| Obrigatoriedade | Mais restritivo prevalece |
| Validacao | Une validacoes |

### Fluxos Alternativos

**FA01 - Remover Heranca**
- **Condicao:** Admin quer desacoplar
- **Acao:** Sistema copia campos e remove link

### Excecoes

**EX01 - Heranca Circular**
- **Condicao:** A herda B que herda A
- **Acao:** Sistema bloqueia configuracao

### Pos-condicoes
- Heranca configurada
- Campos propagados

### Regras de Negocio Aplicaveis
- RN-022.4: Heranca de campos

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-022.1 | RF060 | CN01-CN15 |
| UC02 | RN-022.2 | UC01 | CN16-CN25 |
| UC03 | RN-022.3 | UC02 | CN26-CN38 |
| UC04 | RN-022.4 | UC01 | CN39-CN48 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
