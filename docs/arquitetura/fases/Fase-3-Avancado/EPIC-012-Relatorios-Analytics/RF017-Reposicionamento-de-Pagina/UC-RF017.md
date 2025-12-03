# Casos de Uso - RF017

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF017 - Reposicionamento de Pagina
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Reposicionar Pagina | Usuario move pagina para nova posicao |
| UC02 | Reordenar Sequencia | Usuario ajusta ordem de multiplas paginas |
| UC03 | Validar Reposicionamento | Sistema verifica consistencia apos movimentacao |
| UC04 | Reverter Reposicionamento | Usuario desfaz movimentacao |

---

## UC01 - Reposicionar Pagina

### Descricao
Usuario move uma pagina para nova posicao dentro do mesmo livro.

### Atores
- Operador
- Administrador

### Pre-condicoes
- Livro aberto (nao encerrado)
- Usuario com permissao de edicao
- Pagina existente no livro

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario seleciona pagina | - |
| 2 | Usuario indica nova posicao | - |
| 3 | - | Valida posicao de destino |
| 4 | - | Verifica regras de negocio |
| 5 | - | Solicita justificativa |
| 6 | Usuario informa justificativa | - |
| 7 | - | Executa reposicionamento |
| 8 | - | Atualiza numeracao |
| 9 | - | Registra no audit log |
| 10 | - | Confirma operacao |

### Interface de Reposicionamento

```
+-------------------------------------------------------------------------+
| Reposicionar Pagina                                                     |
+-------------------------------------------------------------------------+
|                                                                         |
| Livro: NOTAS-45                                                         |
| Pagina atual: Folha 123 (Frente e Verso)                               |
|                                                                         |
| Posicao de Origem:                                                      |
| +---------------------------------------------------------------------+ |
| | Folha 123 - Escritura 12.567                                        | |
| | Partes: Joao Silva, Maria Santos                                    | |
| | Data: 15/06/2025                                                    | |
| | [Thumbnail da pagina]                                               | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Nova Posicao:                                                           |
| [*] Mover para folha: [125___]                                         |
| [ ] Mover para apos folha: [___]                                       |
| [ ] Mover para antes de folha: [___]                                   |
|                                                                         |
| Impacto:                                                                |
| +---------------------------------------------------------------------+ |
| | Folhas afetadas: 123, 124, 125                                      | |
| | Folha 124 --> 123                                                   | |
| | Folha 125 --> 124                                                   | |
| | Folha 123 --> 125                                                   | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Justificativa (obrigatoria):                                           |
| +---------------------------------------------------------------------+ |
| | Erro de digitalizacao - pagina escaneada fora de ordem             | |
| |                                                                     | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| !! Atencao:                                                            |
| * Esta operacao sera registrada no audit log                           |
| * Paginas assinadas manterao suas assinaturas                         |
| * Indice de busca sera atualizado                                     |
|                                                                         |
|                                      [Cancelar]  [Confirmar Reposicao]  |
+-------------------------------------------------------------------------+
```

### Modelo de Dados

```json
{
  "reposicionamento_id": "uuid",
  "livro_id": "uuid",
  "operacao": {
    "tipo": "REPOSICIONAR",
    "origem": {
      "folha": 123,
      "posicao_sequencial": 245
    },
    "destino": {
      "folha": 125,
      "posicao_sequencial": 249
    }
  },
  "paginas_afetadas": [
    {"folha": 123, "nova_folha": 125},
    {"folha": 124, "nova_folha": 123},
    {"folha": 125, "nova_folha": 124}
  ],
  "justificativa": "Erro de digitalizacao - pagina escaneada fora de ordem",
  "executado_por": "usuario_id",
  "executado_em": "2025-11-30T10:00:00Z",
  "status": "CONCLUIDO"
}
```

### Fluxos Alternativos

**FA01 - Pagina Assinada**
- **Condicao:** Pagina possui assinatura digital
- **Acao:** Sistema alerta e requer aprovacao adicional

**FA02 - Livro com Termo de Abertura**
- **Condicao:** Reposicionar para antes do termo
- **Acao:** Sistema bloqueia operacao

### Excecoes

**EX01 - Posicao Invalida**
- **Condicao:** Posicao destino nao existe ou e invalida
- **Acao:** Sistema exibe erro e solicita nova posicao

**EX02 - Livro Encerrado**
- **Condicao:** Livro possui termo de encerramento
- **Acao:** Sistema bloqueia e informa razao

### Pos-condicoes
- Pagina na nova posicao
- Numeracao atualizada
- Audit log registrado
- Indice de busca atualizado

### Regras de Negocio Aplicaveis
- RN-017.1: Justificativa obrigatoria para reposicionamento
- RN-017.2: Livro encerrado nao permite reposicionamento

---

## UC02 - Reordenar Sequencia

### Descricao
Usuario ajusta ordem de multiplas paginas simultaneamente.

### Atores
- Operador
- Administrador

### Pre-condicoes
- Livro aberto
- Multiplas paginas selecionadas
- Usuario com permissao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario seleciona paginas | - |
| 2 | Usuario define nova ordem | - |
| 3 | - | Calcula impacto total |
| 4 | - | Exibe preview das mudancas |
| 5 | Usuario confirma reordenacao | - |
| 6 | - | Executa em transacao atomica |
| 7 | - | Atualiza todas as referencias |
| 8 | - | Registra operacao |

### Interface de Reordenacao

```
+-------------------------------------------------------------------------+
| Reordenar Sequencia de Paginas                                          |
+-------------------------------------------------------------------------+
|                                                                         |
| Livro: NOTAS-45 | Paginas selecionadas: 5                              |
|                                                                         |
| Arraste as paginas para reordenar:                                      |
|                                                                         |
| Ordem Atual:            Nova Ordem:                                     |
| +------------------+    +------------------+                            |
| | 1. Folha 120    |    | 1. Folha 120    |                            |
| | 2. Folha 121    | -> | 2. Folha 123    | [!]                        |
| | 3. Folha 122    |    | 3. Folha 121    | [!]                        |
| | 4. Folha 123    |    | 4. Folha 124    |                            |
| | 5. Folha 124    |    | 5. Folha 122    | [!]                        |
| +------------------+    +------------------+                            |
|                                                                         |
| Resumo das Mudancas:                                                    |
| +---------------------------------------------------------------------+ |
| | De          | Para        | Paginas Afetadas                       | |
| |-------------|-------------|----------------------------------------| |
| | Folha 121   | Posicao 3   | Folha 121                              | |
| | Folha 122   | Posicao 5   | Folha 122                              | |
| | Folha 123   | Posicao 2   | Folha 123                              | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Total de paginas afetadas: 3                                           |
| Paginas inalteradas: 2                                                 |
|                                                                         |
| Justificativa (obrigatoria):                                           |
| +---------------------------------------------------------------------+ |
| | Correcao de ordem de digitalizacao em lote                         | |
| +---------------------------------------------------------------------+ |
|                                                                         |
|                              [Cancelar]  [Desfazer]  [Aplicar Mudancas] |
+-------------------------------------------------------------------------+
```

### Visualizacao Drag-and-Drop

```
+-------------------------------------------------------------------------+
| Modo Visual de Reordenacao                                              |
+-------------------------------------------------------------------------+
|                                                                         |
| [Thumbnail Grid View]                                                   |
|                                                                         |
| +-------+ +-------+ +-------+ +-------+ +-------+ +-------+            |
| |  120  | |  121  | |  122  | |  123  | |  124  | |  125  |            |
| | [img] | | [img] | | [img] | | [img] | | [img] | | [img] |            |
| |       | |       | |       | |       | |       | |       |            |
| +-------+ +-------+ +-------+ +-------+ +-------+ +-------+            |
|     |         ^                   |                                     |
|     |         |                   |                                     |
|     +---------|-------------------+                                     |
|               |                                                         |
|         [Arrastando Folha 123]                                         |
|                                                                         |
| Dica: Arraste os thumbnails para a nova posicao desejada              |
|                                                                         |
+-------------------------------------------------------------------------+
```

### Pos-condicoes
- Paginas reordenadas
- Referencias atualizadas atomicamente
- Historico de reordenacao registrado

### Regras de Negocio Aplicaveis
- RN-017.3: Reordenacao atomica (tudo ou nada)
- RN-017.4: Limite de 50 paginas por operacao

---

## UC03 - Validar Reposicionamento

### Descricao
Sistema verifica consistencia da numeracao apos movimentacao.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Reposicionamento em execucao
- Transacao aberta

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Verifica sequencia continua |
| 2 | - | Valida unicidade de folhas |
| 3 | - | Confirma integridade de referencias |
| 4 | - | Verifica consistencia de metadados |
| 5 | - | Valida regras de negocio |
| 6 | - | Retorna status de validacao |

### Validacoes Executadas

| Validacao | Descricao | Obrigatoria |
|-----------|-----------|-------------|
| Sequencia | Numeros de folha sequenciais | Sim |
| Unicidade | Cada folha aparece uma vez | Sim |
| Referencias | Links internos validos | Sim |
| Assinaturas | Assinaturas preservadas | Sim |
| Termos | Termo de abertura na posicao 1 | Sim |
| Metadados | Dados consistentes | Nao |

### Relatorio de Validacao

```
+-------------------------------------------------------------------------+
| Validacao de Reposicionamento                                           |
+-------------------------------------------------------------------------+
|                                                                         |
| Livro: NOTAS-45                                                         |
| Operacao: Reposicionar Folha 123 -> Folha 125                          |
|                                                                         |
| Resultado: OK - VALIDADO                                               |
|                                                                         |
| Verificacoes:                                                           |
| +---------------------------------------------------------------------+ |
| | Validacao              | Status | Detalhes                         | |
| |------------------------|--------|----------------------------------| |
| | Sequencia de folhas    | OK     | 120-125 sem gaps                 | |
| | Unicidade de folhas    | OK     | Nenhuma duplicidade              | |
| | Referencias internas   | OK     | 0 referencias quebradas          | |
| | Assinaturas digitais   | OK     | 3 assinaturas preservadas        | |
| | Termo de abertura      | OK     | Posicao 1 mantida                | |
| | Metadados              | OK     | Todos consistentes               | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Transacao: PRONTA PARA COMMIT                                          |
|                                                                         |
+-------------------------------------------------------------------------+
```

### Pos-condicoes
- Validacao concluida
- Status de consistencia confirmado

### Regras de Negocio Aplicaveis
- RN-017.5: Validacao obrigatoria antes de commit
- RN-017.6: Rollback automatico em caso de erro

---

## UC04 - Reverter Reposicionamento

### Descricao
Usuario desfaz uma movimentacao de pagina realizada anteriormente.

### Atores
- Administrador

### Pre-condicoes
- Reposicionamento registrado no historico
- Livro ainda aberto
- Usuario com permissao de reversao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Administrador acessa historico | - |
| 2 | - | Lista reposicionamentos recentes |
| 3 | Administrador seleciona operacao | - |
| 4 | - | Exibe detalhes da operacao |
| 5 | Administrador solicita reversao | - |
| 6 | - | Calcula impacto da reversao |
| 7 | Administrador confirma | - |
| 8 | - | Executa reversao |
| 9 | - | Registra no audit log |

### Interface de Reversao

```
+-------------------------------------------------------------------------+
| Historico de Reposicionamentos                                          |
+-------------------------------------------------------------------------+
|                                                                         |
| Livro: NOTAS-45                                                         |
|                                                                         |
| Operacoes Recentes:                                                     |
| +---------------------------------------------------------------------+ |
| | Data/Hora           | Operacao          | Usuario    | Reverter   | |
| |---------------------|-------------------|------------|------------| |
| | 30/11/2025 10:00    | Folha 123 -> 125  | joao.silva | [Reverter] | |
| | 29/11/2025 15:30    | Folha 100 -> 102  | maria.san  | [Reverter] | |
| | 28/11/2025 09:15    | Reordenacao 5 fls | admin      | [Reverter] | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Detalhes da Operacao Selecionada:                                       |
| +---------------------------------------------------------------------+ |
| | Operacao: Reposicionar Folha 123 -> 125                             | |
| | Executado em: 30/11/2025 10:00                                      | |
| | Executado por: joao.silva                                           | |
| | Justificativa: Erro de digitalizacao                                | |
| |                                                                     | |
| | Movimentacoes realizadas:                                           | |
| | - Folha 123 movida para posicao 125                                 | |
| | - Folha 124 movida para posicao 123                                 | |
| | - Folha 125 movida para posicao 124                                 | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Reverter para:                                                          |
| - Folha 125 voltara para posicao 123                                   |
| - Folha 123 voltara para posicao 124                                   |
| - Folha 124 voltara para posicao 125                                   |
|                                                                         |
| Justificativa da Reversao (obrigatoria):                               |
| +---------------------------------------------------------------------+ |
| | Reposicionamento incorreto - ordem original era correta             | |
| +---------------------------------------------------------------------+ |
|                                                                         |
|                                      [Cancelar]  [Confirmar Reversao]   |
+-------------------------------------------------------------------------+
```

### Regras de Reversao

| Regra | Descricao |
|-------|-----------|
| Tempo | Reversao permitida em ate 30 dias |
| Permissao | Apenas administradores |
| Cascata | Operacoes subsequentes sao analisadas |
| Assinaturas | Novas assinaturas impedem reversao |

### Pos-condicoes
- Paginas na posicao original
- Reversao registrada no audit log
- Indice de busca atualizado

### Regras de Negocio Aplicaveis
- RN-017.7: Reversao apenas por administrador
- RN-017.8: Limite de 30 dias para reversao

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-017.1, RN-017.2 | RF011, RF016 | CN01-CN15 |
| UC02 | RN-017.3, RN-017.4 | UC01 | CN16-CN25 |
| UC03 | RN-017.5, RN-017.6 | UC01 | CN26-CN32 |
| UC04 | RN-017.7, RN-017.8 | UC01 | CN33-CN42 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
