# Casos de Uso - RF065

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF065 - Livro Eterno (Digital)
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Configurar Livro Eterno | Administrador define livro sem limite de folhas |
| UC02 | Gerenciar Volumes | Sistema particiona livro em volumes |
| UC03 | Navegar Entre Volumes | Usuario navega volumes do livro eterno |
| UC04 | Gerar Estatisticas Consolidadas | Sistema consolida dados de todos os volumes |

---

## UC01 - Configurar Livro Eterno

### Descricao
Administrador configura livro digital sem limite predefinido de folhas.

### Atores
- Administrador
- Tabeliao

### Pre-condicoes
- Competencia cadastrada
- Serie definida
- Permissao de configuracao de livros

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Administrador acessa configuracao de livros | - |
| 2 | Administrador seleciona tipo "Livro Eterno" | - |
| 3 | - | Exibe opcoes especificas |
| 4 | Administrador define politica de volumes | - |
| 5 | Administrador configura particionamento | - |
| 6 | Administrador confirma criacao | - |
| 7 | - | Cria livro eterno |
| 8 | - | Gera primeiro volume |
| 9 | - | Registra configuracao |

### Interface de Configuracao

```
+-------------------------------------------------------------------------+
| Configurar Livro Eterno                                                 |
+-------------------------------------------------------------------------+
|                                                                         |
| Informacoes Basicas:                                                    |
| +---------------------------------------------------------------------+ |
| | Competencia: [NOTAS v]                                              | |
| | Serie: [DIARIO_AUXILIAR v]                                          | |
| | Numero do Livro: [1___] (primeiro da serie eterna)                  | |
| | Descricao: [Livro Diario Auxiliar - Registro continuo]              | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Tipo de Livro:                                                          |
| [ ] Livro Tradicional (limite fixo de folhas)                          |
| [*] Livro Eterno (sem limite de folhas)                                |
|                                                                         |
| Configuracao do Livro Eterno:                                           |
| +---------------------------------------------------------------------+ |
| |                                                                     | |
| | Politica de Volumes:                                                | |
| | [*] Criar novo volume a cada [1000] folhas                          | |
| | [ ] Criar novo volume a cada [ano v]                                | |
| | [ ] Criar novo volume manualmente                                   | |
| |                                                                     | |
| | Nomenclatura de Volumes:                                            | |
| | [*] Volume 1, Volume 2, Volume 3...                                 | |
| | [ ] Ano-Sequencial (2025-01, 2025-02...)                           | |
| | [ ] Customizado: [_____________]                                    | |
| |                                                                     | |
| | Termo de Abertura:                                                  | |
| | [x] Gerar termo de abertura para cada volume                       | |
| | [ ] Apenas no primeiro volume                                       | |
| |                                                                     | |
| | Numeracao de Folhas:                                                | |
| | [*] Continua entre volumes (1, 2, 3... 1001, 1002...)              | |
| | [ ] Reinicia a cada volume (1, 2, 3... 1, 2, 3...)                 | |
| |                                                                     | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Estimativa de Armazenamento:                                            |
| +---------------------------------------------------------------------+ |
| | Volume de 1000 folhas ~ 2-5 GB                                      | |
| | Recomendado: Habilitar compressao e arquivamento                   | |
| +---------------------------------------------------------------------+ |
|                                                                         |
|                                      [Cancelar]  [Criar Livro Eterno]   |
+-------------------------------------------------------------------------+
```

### Modelo de Dados

```json
{
  "livro_id": "uuid",
  "tipo": "ETERNO",
  "numero": 1,
  "competencia_id": "uuid",
  "serie_id": "uuid",
  "descricao": "Livro Diario Auxiliar - Registro continuo",
  "configuracao_eterno": {
    "politica_volume": "FOLHAS",
    "limite_volume": 1000,
    "nomenclatura": "SEQUENCIAL",
    "termo_por_volume": true,
    "numeracao_continua": true
  },
  "volumes": [
    {
      "volume_id": "uuid",
      "numero_volume": 1,
      "nome": "Volume 1",
      "folha_inicial": 1,
      "folha_final": null,
      "status": "ATIVO",
      "termo_abertura_id": "uuid",
      "criado_em": "2025-01-01T00:00:00Z"
    }
  ],
  "estatisticas": {
    "total_volumes": 1,
    "total_folhas": 456,
    "volume_atual": 1
  },
  "status": "ATIVO",
  "criado_em": "2025-01-01T00:00:00Z"
}
```

### Diferenca: Livro Tradicional vs Eterno

| Caracteristica | Tradicional | Eterno |
|----------------|-------------|--------|
| Limite de folhas | Fixo (300, 500) | Ilimitado |
| Encerramento | Obrigatorio | Opcional |
| Volumes | Unico | Multiplos |
| Termo encerramento | Sim | Por volume (opcional) |
| Numeracao | Reinicia | Continua |

### Pos-condicoes
- Livro eterno criado
- Primeiro volume iniciado
- Termo de abertura gerado

### Regras de Negocio Aplicaveis
- RN-065.1: Livro eterno sem limite de folhas
- RN-065.2: Particionamento automatico em volumes

---

## UC02 - Gerenciar Volumes

### Descricao
Sistema gerencia criacao e transicao entre volumes do livro eterno.

### Atores
- Sistema (automatico)
- Administrador (manual)

### Pre-condicoes
- Livro eterno configurado
- Volume atual ativo

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Monitora limite do volume atual |
| 2 | - | Detecta aproximacao do limite |
| 3 | - | Notifica administrador |
| 4 | - | Prepara novo volume |
| 5 | - | Gera termo de abertura (se configurado) |
| 6 | - | Ativa novo volume |
| 7 | - | Marca volume anterior como completo |
| 8 | - | Registra transicao |

### Interface de Gerenciamento

```
+-------------------------------------------------------------------------+
| Gerenciamento de Volumes - Livro Eterno DIARIO_AUXILIAR-1               |
+-------------------------------------------------------------------------+
|                                                                         |
| Configuracao do Livro:                                                  |
| Politica: Novo volume a cada 1000 folhas                               |
| Numeracao: Continua entre volumes                                       |
|                                                                         |
| Volumes Existentes:                                                     |
| +---------------------------------------------------------------------+ |
| | Vol | Nome      | Folhas      | Periodo           | Status          | |
| |-----|-----------|-------------|-------------------|-----------------|  |
| | 1   | Volume 1  | 1-1000      | 01/2025 - 04/2025 | Completo        | |
| | 2   | Volume 2  | 1001-2000   | 04/2025 - 08/2025 | Completo        | |
| | 3   | Volume 3  | 2001-2456   | 08/2025 - atual   | Ativo (45.6%)   | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Volume Atual (Volume 3):                                                |
| +---------------------------------------------------------------------+ |
| | Folha inicial: 2001                                                 | |
| | Folha atual: 2456                                                   | |
| | Folhas disponiveis: 544                                             | |
| | Progresso: [=================>                     ] 45.6%          | |
| |                                                                     | |
| | Estimativa de conclusao: Dezembro 2025                              | |
| | (baseado em taxa de 150 folhas/mes)                                 | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Proxima Acao Automatica:                                                |
| Novo volume sera criado automaticamente ao atingir folha 3000          |
|                                                                         |
| Acoes Manuais:                                                          |
| [Criar Novo Volume Agora]  [Encerrar Volume Atual]  [Ver Estatisticas] |
|                                                                         |
+-------------------------------------------------------------------------+
```

### Transicao Entre Volumes

```
+-------------------------------------------------------------------------+
| Transicao de Volume                                                     |
+-------------------------------------------------------------------------+
|                                                                         |
|   Volume 2 (Completo)           Volume 3 (Ativo)                       |
|   +-------------------+         +-------------------+                   |
|   | Folhas 1001-2000  | ------> | Folhas 2001+      |                   |
|   | Status: COMPLETO  |         | Status: ATIVO     |                   |
|   | Encerrado:        |         | Iniciado:         |                   |
|   | 15/08/2025        |         | 15/08/2025        |                   |
|   +-------------------+         +-------------------+                   |
|                                                                         |
| Registro de Transicao:                                                  |
| +---------------------------------------------------------------------+ |
| | Data: 15/08/2025 00:00:01                                           | |
| | Motivo: Limite de 1000 folhas atingido                              | |
| | Ultima folha Vol.2: 2000                                            | |
| | Primeira folha Vol.3: 2001                                          | |
| | Executado por: Sistema (automatico)                                 | |
| +---------------------------------------------------------------------+ |
|                                                                         |
+-------------------------------------------------------------------------+
```

### Pos-condicoes
- Novo volume criado quando necessario
- Transicao registrada
- Continuidade garantida

### Regras de Negocio Aplicaveis
- RN-065.3: Transicao automatica entre volumes
- RN-065.4: Continuidade de numeracao garantida

---

## UC03 - Navegar Entre Volumes

### Descricao
Usuario navega entre diferentes volumes do livro eterno.

### Atores
- Operador
- Administrador

### Pre-condicoes
- Livro eterno com multiplos volumes
- Acesso ao livro

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario acessa livro eterno | - |
| 2 | - | Exibe visao consolidada |
| 3 | Usuario seleciona volume | - |
| 4 | - | Carrega paginas do volume |
| 5 | Usuario navega entre volumes | - |
| 6 | - | Transiciona automaticamente |

### Interface de Navegacao

```
+-------------------------------------------------------------------------+
| Livro Eterno: DIARIO_AUXILIAR-1                                         |
+-------------------------------------------------------------------------+
|                                                                         |
| [Volume 1 v] [Volume 2] [Volume 3]  | Folha: [2456___] [Ir]            |
|                                                                         |
| Navegacao Rapida:                                                       |
| +---------------------------------------------------------------------+ |
| | << Primeiro Volume | < Volume Anterior | Volume Atual > | Ultimo >> | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Visao do Volume Atual (Volume 3):                                       |
| +---------------------------------------------------------------------+ |
| |                                                                     | |
| | +-------+ +-------+ +-------+ +-------+ +-------+ +-------+        | |
| | | 2451  | | 2452  | | 2453  | | 2454  | | 2455  | | 2456  |        | |
| | | [img] | | [img] | | [img] | | [img] | | [img] | | [img] |        | |
| | +-------+ +-------+ +-------+ +-------+ +-------+ +-------+        | |
| |                                                                     | |
| | [< Pagina Anterior]                        [Proxima Pagina >]      | |
| |                                                                     | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Busca Global (todos os volumes):                                        |
| [Buscar texto ou numero de folha...] [Buscar]                          |
|                                                                         |
| Timeline:                                                               |
| Vol.1          Vol.2          Vol.3                                    |
| [====|=====|=====|=====|=====|===========*]                            |
| Jan/25    Abr/25    Ago/25    Nov/25                                   |
|                                                                         |
+-------------------------------------------------------------------------+
```

### Busca Entre Volumes

```
+-------------------------------------------------------------------------+
| Busca no Livro Eterno                                                   |
+-------------------------------------------------------------------------+
|                                                                         |
| Buscar: [Maria Silva_________________________] [Todos os Volumes v]    |
|                                                                         |
| Resultados: 15 ocorrencias em 3 volumes                                 |
|                                                                         |
| +---------------------------------------------------------------------+ |
| | Vol | Folha | Data       | Tipo de Ato    | Partes                 | |
| |-----|-------|------------|----------------|------------------------| |
| | 1   | 234   | 15/02/2025 | Procuracao     | Maria Silva (outorg.)  | |
| | 1   | 567   | 20/03/2025 | Comp. Venda    | Maria Silva (comprad.) | |
| | 2   | 1123  | 05/05/2025 | Doacao         | Maria Silva (doadora)  | |
| | 2   | 1456  | 18/06/2025 | Inventario     | Maria Silva (herdeira) | |
| | 3   | 2234  | 10/09/2025 | Procuracao     | Maria Silva (outorg.)  | |
| | ... |       |            |                |                        | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| [Abrir Folha Selecionada]                                              |
|                                                                         |
+-------------------------------------------------------------------------+
```

### Pos-condicoes
- Navegacao entre volumes funcional
- Busca unificada disponivel

### Regras de Negocio Aplicaveis
- RN-065.5: Navegacao transparente entre volumes
- RN-065.6: Busca unificada em todos os volumes

---

## UC04 - Gerar Estatisticas Consolidadas

### Descricao
Sistema consolida estatisticas de todos os volumes do livro eterno.

### Atores
- Sistema
- Administrador

### Pre-condicoes
- Livro eterno com volumes
- Dados disponiveis

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Administrador solicita estatisticas | - |
| 2 | - | Coleta dados de todos os volumes |
| 3 | - | Consolida metricas |
| 4 | - | Gera graficos e relatorios |
| 5 | - | Exibe dashboard consolidado |

### Dashboard Consolidado

```
+-------------------------------------------------------------------------+
| Estatisticas Consolidadas - Livro Eterno DIARIO_AUXILIAR-1              |
+-------------------------------------------------------------------------+
|                                                                         |
| Periodo: Janeiro/2025 - Novembro/2025                                  |
| Total de Volumes: 3                                                     |
|                                                                         |
| Resumo Geral:                                                           |
| +-------------------+-------------------+-------------------+           |
| | Total de Folhas   | Total de Atos     | Taxa Mensal       |           |
| |      2.456        |      7.368        |   ~250 folhas     |           |
| +-------------------+-------------------+-------------------+           |
|                                                                         |
| Distribuicao por Volume:                                                |
| +---------------------------------------------------------------------+ |
| | Volume | Folhas | Atos  | Periodo           | Tamanho              | |
| |--------|--------|-------|-------------------|----------------------| |
| | Vol. 1 | 1.000  | 3.000 | Jan-Abr/2025      | 4.2 GB               | |
| | Vol. 2 | 1.000  | 2.950 | Abr-Ago/2025      | 4.0 GB               | |
| | Vol. 3 | 456    | 1.418 | Ago-Nov/2025      | 1.8 GB               | |
| | TOTAL  | 2.456  | 7.368 |                   | 10.0 GB              | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Evolucao Mensal (Folhas):                                               |
| 300 |                                                                   |
|     |     *                                                             |
| 250 |   *   *   *       *                                               |
|     | *       *   *   *   *                                             |
| 200 |               *       *                                           |
|     +-----------------------------------------------------------        |
|       Jan Fev Mar Abr Mai Jun Jul Ago Set Out Nov                      |
|                                                                         |
| Projecao:                                                               |
| +---------------------------------------------------------------------+ |
| | Ao ritmo atual (250 folhas/mes):                                    | |
| | - Volume 3 sera concluido em: Fevereiro/2026                        | |
| | - Proximo volume (Vol. 4) iniciara: Marco/2026                      | |
| | - Estimativa anual: 3 volumes / 3.000 folhas                        | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Tipos de Atos (consolidado):                                            |
| +---------------------------------------------------------------------+ |
| | Procuracoes        ██████████████████████ 3.200 (43%)               | |
| | Compra/Venda       ████████████████ 2.100 (29%)                     | |
| | Declaracoes        ██████████ 1.200 (16%)                           | |
| | Outros             ██████ 868 (12%)                                 | |
| +---------------------------------------------------------------------+ |
|                                                                         |
|                           [Exportar PDF]  [Exportar Excel]  [Imprimir] |
+-------------------------------------------------------------------------+
```

### Relatorio Detalhado

```
+-------------------------------------------------------------------------+
|                RELATORIO DO LIVRO ETERNO - CONSOLIDADO                  |
|                                                                         |
| ========================================================================|
|                                                                         |
| IDENTIFICACAO                                                           |
| ------------------------------------------------------------------------+
| Livro: DIARIO_AUXILIAR-1                                               |
| Tipo: Livro Eterno (Digital)                                           |
| Competencia: NOTAS                                                      |
| Serie: DIARIO_AUXILIAR                                                  |
| Inicio: 01/01/2025                                                      |
|                                                                         |
| ESTRUTURA ATUAL                                                         |
| ------------------------------------------------------------------------+
| Total de Volumes: 3                                                     |
| Politica de Volume: 1.000 folhas por volume                            |
| Numeracao: Continua                                                     |
|                                                                         |
| DETALHAMENTO POR VOLUME                                                 |
| ------------------------------------------------------------------------+
| Volume 1 (Completo)                                                     |
| - Folhas: 1 a 1.000                                                    |
| - Atos: 3.000                                                          |
| - Periodo: 01/01/2025 a 15/04/2025                                     |
| - Termo Abertura: TAB-2025-001                                         |
| - Armazenamento: 4.2 GB                                                |
|                                                                         |
| Volume 2 (Completo)                                                     |
| - Folhas: 1.001 a 2.000                                                |
| - Atos: 2.950                                                          |
| - Periodo: 15/04/2025 a 15/08/2025                                     |
| - Termo Abertura: TAB-2025-002                                         |
| - Armazenamento: 4.0 GB                                                |
|                                                                         |
| Volume 3 (Ativo)                                                        |
| - Folhas: 2.001 a 2.456 (atual)                                        |
| - Atos: 1.418                                                          |
| - Periodo: 15/08/2025 a presente                                       |
| - Termo Abertura: TAB-2025-003                                         |
| - Armazenamento: 1.8 GB                                                |
| - Progresso: 45.6%                                                     |
|                                                                         |
| ========================================================================|
| Relatorio gerado em: 30/11/2025 15:00                                  |
+-------------------------------------------------------------------------+
```

### Pos-condicoes
- Estatisticas consolidadas geradas
- Relatorio disponivel para download

### Regras de Negocio Aplicaveis
- RN-065.7: Estatisticas consolidadas entre volumes
- RN-065.8: Projecao de crescimento automatica

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-065.1, RN-065.2 | RF002, RF005 | CN01-CN15 |
| UC02 | RN-065.3, RN-065.4 | UC01 | CN16-CN28 |
| UC03 | RN-065.5, RN-065.6 | UC02 | CN29-CN38 |
| UC04 | RN-065.7, RN-065.8 | UC02 | CN39-CN48 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
