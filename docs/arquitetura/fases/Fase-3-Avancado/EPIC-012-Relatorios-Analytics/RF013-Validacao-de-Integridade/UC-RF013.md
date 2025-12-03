# Casos de Uso - RF013

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF013 - Validacao de Integridade
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Calcular Hash de Arquivo | Sistema gera hash SHA-256 no upload |
| UC02 | Verificar Integridade | Sistema compara hash armazenado vs atual |
| UC03 | Executar Verificacao em Lote | Sistema valida multiplos documentos |
| UC04 | Gerar Relatorio de Integridade | Sistema produz relatorio de validacao |

---

## UC01 - Calcular Hash de Arquivo

### Descricao
Sistema calcula e armazena hash SHA-256 de cada arquivo no momento do upload.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Arquivo sendo processado no upload
- Servico de hash disponivel

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Recebe arquivo para upload |
| 2 | - | Le conteudo binario do arquivo |
| 3 | - | Calcula hash SHA-256 |
| 4 | - | Armazena hash na tabela de documentos |
| 5 | - | Registra timestamp de calculo |
| 6 | - | Continua pipeline de processamento |

### Processo de Calculo

```
+-------------------------------------------------------------------------+
| Pipeline de Calculo de Hash                                             |
+-------------------------------------------------------------------------+
|                                                                         |
|   [Arquivo]                                                             |
|       |                                                                 |
|       v                                                                 |
|   +-------------------+                                                 |
|   | Leitura Binaria   |                                                 |
|   | (streaming)       |                                                 |
|   +-------------------+                                                 |
|       |                                                                 |
|       v                                                                 |
|   +-------------------+                                                 |
|   | SHA-256 Update    | <-- Processa em chunks de 8KB                  |
|   | (incremental)     |                                                 |
|   +-------------------+                                                 |
|       |                                                                 |
|       v                                                                 |
|   +-------------------+                                                 |
|   | SHA-256 Final     |                                                 |
|   +-------------------+                                                 |
|       |                                                                 |
|       v                                                                 |
|   [Hash: a7f3c2b1...] (64 caracteres hex)                              |
|                                                                         |
+-------------------------------------------------------------------------+
```

### Modelo de Dados

```json
{
  "documento_id": "uuid",
  "storage_path": "tenant/competencia/serie/livro/pagina.pdf",
  "integridade": {
    "hash_algoritmo": "SHA-256",
    "hash_valor": "a7f3c2b1e4d5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1",
    "calculado_em": "2025-11-30T10:00:00Z",
    "verificacoes": [
      {
        "verificado_em": "2025-11-30T10:00:00Z",
        "status": "VALIDO",
        "hash_verificado": "a7f3c2b1..."
      }
    ],
    "ultima_verificacao": "2025-11-30T10:00:00Z",
    "status_integridade": "VALIDO"
  }
}
```

### Fluxos Alternativos

**FA01 - Arquivo Grande (>100MB)**
- **Condicao:** Arquivo excede tamanho para processamento em memoria
- **Acao:** Sistema usa streaming com chunks

### Excecoes

**EX01 - Erro de Leitura**
- **Condicao:** Arquivo corrompido ou inacessivel
- **Acao:** Sistema marca como erro e notifica

### Pos-condicoes
- Hash SHA-256 calculado
- Hash armazenado no banco
- Registro de timestamp

### Regras de Negocio Aplicaveis
- RN-013.1: Hash SHA-256 obrigatorio para todo documento
- RN-013.2: Calculo no momento do upload

---

## UC02 - Verificar Integridade

### Descricao
Sistema compara hash armazenado com hash recalculado para detectar alteracoes.

### Atores
- Sistema (automatico ou agendado)
- Administrador (manual)

### Pre-condicoes
- Documento com hash armazenado
- Arquivo acessivel no storage

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Administrador solicita verificacao | - |
| 2 | - | Localiza arquivo no storage |
| 3 | - | Recalcula hash SHA-256 |
| 4 | - | Compara com hash armazenado |
| 5 | - | Registra resultado da verificacao |
| 6 | - | Atualiza status de integridade |
| 7 | - | Notifica se houver divergencia |

### Interface de Verificacao

```
+-------------------------------------------------------------------------+
| Verificacao de Integridade                                              |
+-------------------------------------------------------------------------+
|                                                                         |
| Documento: Livro NOTAS-45, Folha 123 (Frente)                          |
|                                                                         |
| Informacoes do Arquivo:                                                 |
| +---------------------------------------------------------------------+ |
| | Nome: NOTAS-45_fl123_frente.pdf                                     | |
| | Tamanho: 2.3 MB                                                     | |
| | Upload: 15/06/2025 10:30                                            | |
| | Ultima verificacao: 30/11/2025 08:00                                | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Resultado da Verificacao:                                               |
| +---------------------------------------------------------------------+ |
| | Status: OK INTEGRO                                                   | |
| |                                                                     | |
| | Hash Original (upload):                                             | |
| | a7f3c2b1e4d5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1   | |
| |                                                                     | |
| | Hash Atual (verificacao):                                           | |
| | a7f3c2b1e4d5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1   | |
| |                                                                     | |
| | Comparacao: IDENTICOS                                               | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Historico de Verificacoes:                                              |
| +---------------------------------------------------------------------+ |
| | Data/Hora           | Status  | Origem                              | |
| |---------------------|---------|-------------------------------------| |
| | 30/11/2025 10:00    | OK      | Verificacao manual                 | |
| | 30/11/2025 08:00    | OK      | Job agendado diario                | |
| | 29/11/2025 08:00    | OK      | Job agendado diario                | |
| | 15/06/2025 10:30    | OK      | Upload (hash original)             | |
| +---------------------------------------------------------------------+ |
|                                                                         |
|                                            [Fechar]  [Verificar Novamente]|
+-------------------------------------------------------------------------+
```

### Cenario de Violacao

```
+-------------------------------------------------------------------------+
| ALERTA - Violacao de Integridade Detectada                             |
+-------------------------------------------------------------------------+
|                                                                         |
| Documento: Livro NOTAS-45, Folha 123 (Frente)                          |
|                                                                         |
| Resultado da Verificacao:                                               |
| +---------------------------------------------------------------------+ |
| | Status: !! VIOLACAO DETECTADA !!                                    | |
| |                                                                     | |
| | Hash Original (upload):                                             | |
| | a7f3c2b1e4d5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1   | |
| |                                                                     | |
| | Hash Atual (verificacao):                                           | |
| | b8g4d3c2f5e6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1f2   | |
| |                                                                     | |
| | Comparacao: DIFERENTES - Arquivo foi alterado!                      | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Acoes Tomadas:                                                          |
| * Arquivo bloqueado para acesso                                         |
| * Administrador notificado                                              |
| * Incidente registrado no audit log                                     |
| * Backup restaurado automaticamente (se disponivel)                     |
|                                                                         |
| Recomendacoes:                                                          |
| 1. Investigar causa da alteracao                                        |
| 2. Verificar logs de acesso ao storage                                  |
| 3. Restaurar de backup se necessario                                    |
|                                                                         |
|                                  [Ver Logs]  [Restaurar Backup]  [Fechar]|
+-------------------------------------------------------------------------+
```

### Fluxos Alternativos

**FA01 - Arquivo Nao Encontrado**
- **Condicao:** Arquivo ausente no storage
- **Acao:** Sistema marca como "ARQUIVO_AUSENTE" e alerta

### Excecoes

**EX01 - Hash Divergente**
- **Condicao:** Hash recalculado difere do original
- **Acao:** Sistema bloqueia arquivo, notifica, registra incidente

### Pos-condicoes
- Verificacao registrada
- Status atualizado
- Alertas enviados (se violacao)

### Regras de Negocio Aplicaveis
- RN-013.3: Verificacao periodica de integridade
- RN-013.4: Bloqueio imediato em caso de violacao

---

## UC03 - Executar Verificacao em Lote

### Descricao
Sistema valida integridade de multiplos documentos simultaneamente.

### Atores
- Sistema (job agendado)
- Administrador (execucao manual)

### Pre-condicoes
- Documentos disponiveis para verificacao
- Recursos de processamento disponiveis

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Sistema/Admin inicia verificacao | - |
| 2 | - | Seleciona documentos do escopo |
| 3 | - | Distribui em workers paralelos |
| 4 | - | Processa verificacoes |
| 5 | - | Consolida resultados |
| 6 | - | Gera relatorio |
| 7 | - | Notifica conclusao |

### Interface de Verificacao em Lote

```
+-------------------------------------------------------------------------+
| Verificacao de Integridade em Lote                                      |
+-------------------------------------------------------------------------+
|                                                                         |
| Escopo da Verificacao:                                                  |
| [*] Todos os documentos                                                 |
| [ ] Competencia especifica: [NOTAS v]                                   |
| [ ] Serie especifica: [ESCRITURAS v]                                    |
| [ ] Livro especifico: [45___]                                          |
| [ ] Periodo de upload: [__/__/____] a [__/__/____]                     |
| [ ] Documentos nunca verificados                                        |
| [ ] Documentos nao verificados ha mais de: [30] dias                   |
|                                                                         |
| Documentos no escopo: 15.847                                           |
| Tempo estimado: ~45 minutos                                            |
|                                                                         |
| Opcoes:                                                                 |
| [x] Executar em background                                              |
| [x] Notificar ao concluir                                              |
| [ ] Pausar apos primeiro erro                                           |
|                                                                         |
|                                         [Cancelar]  [Iniciar Verificacao]|
+-------------------------------------------------------------------------+
```

### Progresso da Verificacao

```
+-------------------------------------------------------------------------+
| Verificacao em Andamento                                                |
+-------------------------------------------------------------------------+
|                                                                         |
| Progresso: [=================================>                ] 72%     |
|                                                                         |
| Estatisticas em Tempo Real:                                             |
| +-------------------+-------------------+-------------------+           |
| | Total             | Processados       | Restantes         |           |
| |     15.847        |     11.410        |      4.437        |           |
| +-------------------+-------------------+-------------------+           |
|                                                                         |
| +-------------------+-------------------+-------------------+           |
| | Integros          | Violacoes         | Erros             |           |
| |     11.408        |         1         |         1         |           |
| |   OK 99.98%       |  !! ATENCAO       |  ! Verificar      |           |
| +-------------------+-------------------+-------------------+           |
|                                                                         |
| Velocidade: 253 docs/min                                                |
| Tempo decorrido: 00:45:12                                               |
| Tempo restante estimado: ~00:17:30                                      |
|                                                                         |
| Workers ativos: 4/4                                                     |
|                                                                         |
|                                                    [Pausar]  [Cancelar] |
+-------------------------------------------------------------------------+
```

### Agendamento Automatico

| Frequencia | Escopo | Descricao |
|------------|--------|-----------|
| Diario | Ultimas 24h | Documentos uploadados no dia |
| Semanal | Amostragem 10% | Verificacao aleatoria de 10% |
| Mensal | Completo | Todos os documentos |
| Sob demanda | Customizado | Definido pelo administrador |

### Pos-condicoes
- Verificacoes executadas
- Relatorio consolidado
- Alertas enviados (se violacoes)

### Regras de Negocio Aplicaveis
- RN-013.5: Verificacao diaria de novos uploads
- RN-013.6: Verificacao mensal completa obrigatoria

---

## UC04 - Gerar Relatorio de Integridade

### Descricao
Sistema produz relatorio detalhado do status de integridade do acervo.

### Atores
- Administrador
- Sistema (automatico apos verificacao)

### Pre-condicoes
- Verificacoes executadas
- Dados disponiveis para consolidacao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Administrador solicita relatorio | - |
| 2 | - | Coleta dados de verificacoes |
| 3 | - | Consolida estatisticas |
| 4 | - | Gera documento estruturado |
| 5 | - | Disponibiliza para download |

### Estrutura do Relatorio

```
+-------------------------------------------------------------------------+
|                    RELATORIO DE INTEGRIDADE DO ACERVO                   |
|                                                                         |
| ========================================================================|
|                                                                         |
| 1. RESUMO EXECUTIVO                                                     |
| ------------------------------------------------------------------------+
| Periodo: 01/11/2025 a 30/11/2025                                       |
| Tenant: 1o Tabelionato de Notas de Sao Paulo                           |
|                                                                         |
| Status Geral: OK - Acervo Integro                                      |
|                                                                         |
| 2. ESTATISTICAS GERAIS                                                  |
| ------------------------------------------------------------------------+
| Total de documentos: 45.230                                             |
| Documentos verificados: 45.230 (100%)                                  |
| Documentos integros: 45.228 (99.996%)                                  |
| Violacoes detectadas: 1                                                 |
| Arquivos ausentes: 1                                                    |
|                                                                         |
| 3. DISTRIBUICAO POR COMPETENCIA                                         |
| ------------------------------------------------------------------------+
| +---------------------+----------+----------+----------+               |
| | Competencia         | Total    | Integros | Status   |               |
| |---------------------|----------|----------|----------|               |
| | NOTAS               | 25.000   | 25.000   | OK       |               |
| | CIVIL               | 12.000   | 11.999   | ATENCAO  |               |
| | RTD                 | 5.000    | 5.000    | OK       |               |
| | PROTESTO            | 3.230    | 3.229    | ATENCAO  |               |
| +---------------------+----------+----------+----------+               |
|                                                                         |
| 4. INCIDENTES                                                           |
| ------------------------------------------------------------------------+
| 4.1. Violacao de Hash (1 ocorrencia)                                   |
|   Documento: CIVIL-12, Folha 567                                       |
|   Detectado em: 15/11/2025 08:00                                       |
|   Acao: Arquivo bloqueado, restaurado de backup                        |
|   Causa: Investigacao em andamento                                     |
|                                                                         |
| 4.2. Arquivo Ausente (1 ocorrencia)                                    |
|   Documento: PROTESTO-01, Folha 89                                     |
|   Detectado em: 20/11/2025 08:00                                       |
|   Acao: Restaurado de backup em 20/11/2025 10:30                       |
|   Causa: Falha de storage (corrigida)                                  |
|                                                                         |
| 5. VERIFICACOES REALIZADAS                                              |
| ------------------------------------------------------------------------+
| +---------------------+----------+----------+                          |
| | Tipo                | Qtd      | Status   |                          |
| |---------------------|----------|----------|                          |
| | Job diario          | 30       | OK       |                          |
| | Job semanal         | 4        | OK       |                          |
| | Job mensal          | 1        | OK       |                          |
| | Manual              | 5        | OK       |                          |
| +---------------------+----------+----------+                          |
|                                                                         |
| 6. RECOMENDACOES                                                        |
| ------------------------------------------------------------------------+
| * Manter rotina de verificacao diaria                                  |
| * Revisar politica de backup do storage                                |
| * Investigar causa da violacao detectada                               |
|                                                                         |
| ========================================================================|
| Relatorio gerado automaticamente pelo Sistema GED Notarial v3.0        |
| Data de geracao: 30/11/2025 15:00                                      |
+-------------------------------------------------------------------------+
```

### Formatos de Exportacao

| Formato | Uso |
|---------|-----|
| PDF | Documento oficial |
| CSV | Dados detalhados |
| JSON | Integracao sistemas |

### Dashboard de Integridade

```
+-------------------------------------------------------------------------+
| Dashboard de Integridade                                                |
+-------------------------------------------------------------------------+
|                                                                         |
| Status Geral:                                                           |
| +-------------------+-------------------+-------------------+           |
| | Acervo Total      | Ultima Verificacao| Proxima Verificacao|          |
| |    45.230 docs    |    Hoje 08:00     |    Amanha 08:00   |          |
| |  [###########]    |       OK          |       Agendada    |          |
| +-------------------+-------------------+-------------------+           |
|                                                                         |
| Historico (ultimos 30 dias):                                            |
| 100%|                                          ****                     |
|     |  ************************************         *                   |
|  99%|                                              *                    |
|     +--------------------------------------------------                 |
|       01  05  10  15  20  25  30                                       |
|                                                                         |
| Alertas Recentes:                                                       |
| * 15/11 - Violacao detectada: CIVIL-12 fl567 (resolvido)              |
| * 20/11 - Arquivo ausente: PROTESTO-01 fl89 (restaurado)              |
|                                                                         |
+-------------------------------------------------------------------------+
```

### Pos-condicoes
- Relatorio gerado
- Disponivel para download
- Historico mantido

### Regras de Negocio Aplicaveis
- RN-013.7: Relatorio mensal de integridade obrigatorio
- RN-013.8: Alertas imediatos para violacoes

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-013.1, RN-013.2 | RF011 | CN01-CN08 |
| UC02 | RN-013.3, RN-013.4 | UC01 | CN09-CN18 |
| UC03 | RN-013.5, RN-013.6 | UC01 | CN19-CN28 |
| UC04 | RN-013.7, RN-013.8 | UC02, UC03 | CN29-CN35 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
