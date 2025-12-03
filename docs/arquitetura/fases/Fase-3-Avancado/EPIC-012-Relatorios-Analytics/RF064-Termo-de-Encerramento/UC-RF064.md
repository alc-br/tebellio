# Casos de Uso - RF064

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF064 - Termo de Encerramento
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Gerar Termo de Encerramento | Sistema cria termo automatico |
| UC02 | Assinar Termo de Encerramento | Tabeliao assina digitalmente |
| UC03 | Consultar Termos de Encerramento | Usuario visualiza termos gerados |
| UC04 | Validar Termo de Encerramento | Sistema verifica autenticidade |

---

## UC01 - Gerar Termo de Encerramento

### Descricao
Sistema gera automaticamente o termo de encerramento quando livro atinge limite de folhas.

### Atores
- Sistema (automatico)
- Tabeliao (aprovacao)

### Pre-condicoes
- Livro com termo de abertura
- Livro atingiu limite de folhas ou encerramento manual solicitado
- Todas as folhas preenchidas ou justificadas

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Detecta limite de folhas atingido |
| 2 | - | Valida integridade do livro |
| 3 | - | Coleta estatisticas do livro |
| 4 | - | Gera documento do termo |
| 5 | - | Notifica tabeliao |
| 6 | Tabeliao revisa termo | - |
| 7 | Tabeliao aprova geracao | - |
| 8 | - | Anexa termo como ultima pagina |
| 9 | - | Bloqueia novas insercoes |
| 10 | - | Registra no audit log |

### Estrutura do Termo

```
+-------------------------------------------------------------------------+
|                        TERMO DE ENCERRAMENTO                            |
|                                                                         |
| ========================================================================|
|                                                                         |
| Aos trinta dias do mes de novembro do ano de dois mil e vinte e cinco, |
| nesta cidade e comarca de Sao Paulo, Estado de Sao Paulo, neste        |
| Primeiro Tabelionato de Notas, eu, Dr. Joao da Silva Santos, Tabeliao  |
| Substituto, ENCERRO o presente livro, que e o de numero QUARENTA E     |
| CINCO (45) da Serie ESCRITURAS da Competencia NOTAS.                   |
|                                                                         |
| DADOS DO LIVRO:                                                         |
| ------------------------------------------------------------------------+
| Numero do Livro: 45                                                     |
| Competencia: NOTAS                                                      |
| Serie: ESCRITURAS                                                       |
| Data de Abertura: 15 de janeiro de 2025                                |
| Data de Encerramento: 30 de novembro de 2025                           |
|                                                                         |
| ESTATISTICAS:                                                           |
| ------------------------------------------------------------------------+
| Total de Folhas: 300 (trezentas)                                       |
| Folhas Utilizadas: 298 (duzentas e noventa e oito)                     |
| Folhas em Branco: 2 (duas) - folhas 299 e 300                          |
| Total de Atos Lavrados: 892 (oitocentos e noventa e dois)              |
|                                                                         |
| TIPOS DE ATOS LAVRADOS:                                                 |
| ------------------------------------------------------------------------+
| Escrituras de Compra e Venda: 425                                      |
| Escrituras de Doacao: 156                                              |
| Procuracoes Publicas: 201                                              |
| Inventarios Extrajudiciais: 45                                         |
| Divorcio/Separacao Consensual: 32                                      |
| Outros Atos: 33                                                        |
|                                                                         |
| DECLARACAO DE INTEGRIDADE:                                              |
| ------------------------------------------------------------------------+
| Declaro que o presente livro contem trezentas (300) folhas, sendo      |
| duzentas e noventa e oito (298) utilizadas com atos notariais          |
| devidamente lavrados e assinados, e duas (2) folhas inutilizadas       |
| (folhas 299 e 300), todas rubricadas na forma da lei.                  |
|                                                                         |
| Este livro foi digitalizado em sua integralidade e armazenado no       |
| Sistema de Gestao Eletronica de Documentos (GED) deste Tabelionato,    |
| em conformidade com o Provimento CNJ no 74/2018 e demais normas        |
| aplicaveis.                                                             |
|                                                                         |
| Hash de integridade do livro digital:                                  |
| SHA-256: a7f3c2b1e4d5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8   |
|                                                                         |
| ENCERRAMENTO:                                                           |
| ------------------------------------------------------------------------+
| Nada mais havendo a consignar, dou por encerrado o presente livro,     |
| que sera arquivado neste Servico Notarial.                             |
|                                                                         |
| Sao Paulo, 30 de novembro de 2025.                                     |
|                                                                         |
|                                                                         |
|                    _____________________________                        |
|                    Dr. Joao da Silva Santos                            |
|                    Tabeliao Substituto                                  |
|                    1o Tabelionato de Notas de Sao Paulo                |
|                                                                         |
| [Assinatura Digital ICP-Brasil]                                        |
| Certificado: A3 - e-CPF                                                |
| Validade: 15/01/2024 a 15/01/2027                                      |
| Assinado em: 30/11/2025 14:30:45                                       |
|                                                                         |
| ========================================================================|
| Documento gerado pelo Sistema GED Notarial v3.0                        |
| ID do Termo: TEN-2025-NOTAS-45-001                                     |
+-------------------------------------------------------------------------+
```

### Modelo de Dados

```json
{
  "termo_id": "uuid",
  "tipo": "ENCERRAMENTO",
  "livro_id": "uuid",
  "numero_livro": 45,
  "competencia": "NOTAS",
  "serie": "ESCRITURAS",
  "datas": {
    "abertura": "2025-01-15",
    "encerramento": "2025-11-30",
    "geracao_termo": "2025-11-30T14:30:00Z"
  },
  "estatisticas": {
    "total_folhas": 300,
    "folhas_utilizadas": 298,
    "folhas_branco": 2,
    "folhas_branco_lista": [299, 300],
    "total_atos": 892,
    "atos_por_tipo": {
      "compra_venda": 425,
      "doacao": 156,
      "procuracao": 201,
      "inventario": 45,
      "divorcio_separacao": 32,
      "outros": 33
    }
  },
  "integridade": {
    "hash_algoritmo": "SHA-256",
    "hash_livro": "a7f3c2b1e4d5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8",
    "verificado_em": "2025-11-30T14:30:00Z"
  },
  "assinatura": null,
  "status": "PENDENTE_ASSINATURA",
  "gerado_por": "sistema",
  "gerado_em": "2025-11-30T14:30:00Z"
}
```

### Interface de Geracao

```
+-------------------------------------------------------------------------+
| Gerar Termo de Encerramento                                             |
+-------------------------------------------------------------------------+
|                                                                         |
| Livro: NOTAS-45 - ESCRITURAS                                           |
|                                                                         |
| Status do Livro:                                                        |
| +---------------------------------------------------------------------+ |
| | [OK] Termo de abertura presente                                      | |
| | [OK] Limite de folhas atingido (300/300)                            | |
| | [OK] Todas as folhas verificadas                                    | |
| | [OK] Integridade validada                                           | |
| | [OK] Sem pendencias de assinatura                                   | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Resumo do Livro:                                                        |
| +-------------------+-------------------+-------------------+           |
| | Periodo           | Folhas            | Atos              |           |
| | 15/01 - 30/11/25  | 298 usadas        | 892 lavrados      |           |
| +-------------------+-------------------+-------------------+           |
|                                                                         |
| Folhas em Branco:                                                       |
| [x] Folha 299 - Sera inutilizada                                       |
| [x] Folha 300 - Sera inutilizada                                       |
|                                                                         |
| Justificativa para folhas em branco (obrigatoria):                     |
| [v Limite de folhas atingido antes do uso]                             |
|                                                                         |
| Preview do Termo:                                                       |
| +---------------------------------------------------------------------+ |
| | TERMO DE ENCERRAMENTO                                               | |
| | Aos trinta dias do mes de novembro...                               | |
| | [Ver documento completo]                                            | |
| +---------------------------------------------------------------------+ |
|                                                                         |
|                                  [Cancelar]  [Gerar e Enviar para Assinar]|
+-------------------------------------------------------------------------+
```

### Fluxos Alternativos

**FA01 - Encerramento Antecipado**
- **Condicao:** Solicitacao de encerramento antes do limite
- **Acao:** Sistema solicita justificativa adicional

**FA02 - Folhas em Branco**
- **Condicao:** Livro tem folhas nao utilizadas
- **Acao:** Sistema inclui lista de folhas inutilizadas

### Excecoes

**EX01 - Pendencias no Livro**
- **Condicao:** Atos sem assinatura ou paginas incompletas
- **Acao:** Sistema bloqueia e lista pendencias

### Pos-condicoes
- Termo gerado
- Aguardando assinatura
- Livro em status PRE_ENCERRADO

### Regras de Negocio Aplicaveis
- RN-064.1: Termo automatico ao atingir limite
- RN-064.2: Estatisticas obrigatorias no termo

---

## UC02 - Assinar Termo de Encerramento

### Descricao
Tabeliao assina digitalmente o termo de encerramento com certificado ICP-Brasil.

### Atores
- Tabeliao

### Pre-condicoes
- Termo de encerramento gerado
- Certificado digital valido
- Dispositivo de assinatura disponivel

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Tabeliao acessa termo pendente | - |
| 2 | - | Exibe termo para revisao |
| 3 | Tabeliao confirma dados | - |
| 4 | - | Solicita certificado |
| 5 | Tabeliao conecta token/cartao | - |
| 6 | Tabeliao insere PIN | - |
| 7 | - | Aplica assinatura digital |
| 8 | - | Anexa termo ao livro |
| 9 | - | Encerra livro definitivamente |
| 10 | - | Registra no audit log |

### Interface de Assinatura

```
+-------------------------------------------------------------------------+
| Assinatura do Termo de Encerramento                                     |
+-------------------------------------------------------------------------+
|                                                                         |
| Livro: NOTAS-45 - ESCRITURAS                                           |
| Termo ID: TEN-2025-NOTAS-45-001                                        |
|                                                                         |
| Revisao Final:                                                          |
| +---------------------------------------------------------------------+ |
| | [Visualizacao do termo de encerramento completo]                    | |
| |                                                                     | |
| | TERMO DE ENCERRAMENTO                                               | |
| | Aos trinta dias do mes de novembro...                               | |
| | Total de Folhas: 300                                                | |
| | Atos Lavrados: 892                                                  | |
| | Hash: a7f3c2b1...                                                   | |
| |                                                                     | |
| | [Pagina 1 de 1]    [Download PDF]                                   | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Confirmacao:                                                            |
| [x] Confirmo que revisei o termo e os dados estao corretos            |
| [x] Autorizo o encerramento definitivo do livro                       |
|                                                                         |
| Certificado Digital:                                                    |
| +---------------------------------------------------------------------+ |
| | Tipo: A3 - Token USB                                                | |
| | Titular: JOAO DA SILVA SANTOS                                       | |
| | CPF: ***.***.***-**                                                 | |
| | Validade: 15/01/2024 a 15/01/2027                                   | |
| | Status: OK Valido                                                   | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| PIN do Certificado:                                                    |
| [**********]                                                           |
|                                                                         |
| !! Atencao:                                                            |
| * Apos assinatura, o livro sera ENCERRADO DEFINITIVAMENTE             |
| * Nao sera possivel adicionar novas paginas ou atos                   |
| * O termo sera anexado como ultima pagina do livro                    |
|                                                                         |
|                                         [Cancelar]  [Assinar e Encerrar]|
+-------------------------------------------------------------------------+
```

### Processo de Assinatura

```
+-------------------------------------------------------------------------+
| Processo de Assinatura Digital                                          |
+-------------------------------------------------------------------------+
|                                                                         |
| [1] Preparando documento...                    OK                      |
| [2] Conectando ao token...                     OK                      |
| [3] Validando certificado...                   OK                      |
| [4] Gerando hash do documento...               OK                      |
| [5] Aplicando assinatura digital...            [>>>>>>    ] 60%        |
| [6] Verificando assinatura...                  --                      |
| [7] Anexando ao livro...                       --                      |
| [8] Encerrando livro...                        --                      |
|                                                                         |
| Nao remova o token ate a conclusao do processo.                        |
|                                                                         |
+-------------------------------------------------------------------------+
```

### Pos-condicoes
- Termo assinado digitalmente
- Termo anexado como ultima pagina
- Livro encerrado (status ENCERRADO)
- Novas insercoes bloqueadas

### Regras de Negocio Aplicaveis
- RN-064.3: Assinatura ICP-Brasil obrigatoria
- RN-064.4: Encerramento irreversivel apos assinatura

---

## UC03 - Consultar Termos de Encerramento

### Descricao
Usuario visualiza termos de encerramento gerados para livros da serventia.

### Atores
- Operador
- Administrador
- Tabeliao

### Pre-condicoes
- Acesso ao modulo de livros
- Permissao de visualizacao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario acessa consulta de termos | - |
| 2 | - | Lista termos por competencia |
| 3 | Usuario aplica filtros | - |
| 4 | - | Atualiza listagem |
| 5 | Usuario seleciona termo | - |
| 6 | - | Exibe detalhes e documento |

### Interface de Consulta

```
+-------------------------------------------------------------------------+
| Consulta de Termos de Encerramento                                      |
+-------------------------------------------------------------------------+
|                                                                         |
| Filtros:                                                                |
| Competencia: [Todas v]  Ano: [2025 v]  Status: [Todos v]               |
|                                                                         |
| Resultado: 12 termos encontrados                                        |
|                                                                         |
| +---------------------------------------------------------------------+ |
| | Livro      | Competencia | Encerrado em | Folhas | Atos | Status   | |
| |------------|-------------|--------------|--------|------|----------| |
| | NOTAS-45   | NOTAS       | 30/11/2025   | 300    | 892  | Assinado | |
| | NOTAS-44   | NOTAS       | 15/08/2025   | 300    | 856  | Assinado | |
| | CIVIL-12   | CIVIL       | 20/10/2025   | 500    | 1234 | Assinado | |
| | RTD-05     | RTD         | 10/09/2025   | 200    | 445  | Assinado | |
| | NOTAS-46   | NOTAS       | -            | 298    | 880  | Pendente | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Detalhes do Termo Selecionado (NOTAS-45):                              |
| +---------------------------------------------------------------------+ |
| | Numero do Livro: 45                                                 | |
| | Serie: ESCRITURAS                                                   | |
| | Periodo: 15/01/2025 a 30/11/2025                                    | |
| | Total de Folhas: 300                                                | |
| | Atos Lavrados: 892                                                  | |
| |                                                                     | |
| | Assinatura:                                                         | |
| | Assinado por: Dr. Joao da Silva Santos                             | |
| | Data: 30/11/2025 14:30:45                                          | |
| | Certificado: A3 - e-CPF valido                                     | |
| |                                                                     | |
| | [Visualizar Termo]  [Download PDF]  [Verificar Assinatura]         | |
| +---------------------------------------------------------------------+ |
|                                                                         |
+-------------------------------------------------------------------------+
```

### Pos-condicoes
- Consulta realizada
- Dados exibidos

### Regras de Negocio Aplicaveis
- RN-064.5: Termos disponiveis para consulta publica

---

## UC04 - Validar Termo de Encerramento

### Descricao
Sistema verifica autenticidade e integridade do termo de encerramento.

### Atores
- Sistema
- Usuario (solicitante)

### Pre-condicoes
- Termo de encerramento existente
- Termo assinado digitalmente

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario solicita validacao | - |
| 2 | - | Localiza termo no sistema |
| 3 | - | Verifica assinatura digital |
| 4 | - | Valida cadeia de certificacao |
| 5 | - | Verifica hash do documento |
| 6 | - | Confirma dados do livro |
| 7 | - | Exibe resultado da validacao |

### Interface de Validacao

```
+-------------------------------------------------------------------------+
| Validacao de Termo de Encerramento                                      |
+-------------------------------------------------------------------------+
|                                                                         |
| Termo: TEN-2025-NOTAS-45-001                                           |
| Livro: NOTAS-45 - ESCRITURAS                                           |
|                                                                         |
| Resultado da Validacao:                                                 |
| +---------------------------------------------------------------------+ |
| | Status Geral: OK VALIDO                                             | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Verificacoes:                                                           |
| +---------------------------------------------------------------------+ |
| | Verificacao                    | Status | Detalhes                  | |
| |--------------------------------|--------|---------------------------| |
| | Assinatura Digital             | OK     | Valida e integra          | |
| | Certificado ICP-Brasil         | OK     | Vigente ate 15/01/2027    | |
| | Cadeia de Certificacao         | OK     | AC-Certisign -> AC-Raiz   | |
| | Hash do Documento              | OK     | SHA-256 confere           | |
| | Dados do Livro                 | OK     | Consistentes              | |
| | Carimbo de Tempo               | OK     | 30/11/2025 14:30:45       | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Detalhes do Signatario:                                                 |
| +---------------------------------------------------------------------+ |
| | Nome: JOAO DA SILVA SANTOS                                          | |
| | CPF: ***.***.**-**                                                  | |
| | Certificado: e-CPF A3                                               | |
| | Autoridade Certificadora: AC CERTISIGN                              | |
| | Validade: 15/01/2024 a 15/01/2027                                   | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Verificacao de Revogacao (OCSP/CRL):                                   |
| +---------------------------------------------------------------------+ |
| | Status: NAO REVOGADO                                                | |
| | Verificado em: 30/11/2025 15:00:00                                  | |
| | Fonte: OCSP Responder - AC CERTISIGN                                | |
| +---------------------------------------------------------------------+ |
|                                                                         |
|                                [Fechar]  [Gerar Relatorio de Validacao] |
+-------------------------------------------------------------------------+
```

### Pos-condicoes
- Validacao executada
- Resultado registrado
- Disponivel para relatorio

### Regras de Negocio Aplicaveis
- RN-064.6: Validacao com verificacao de revogacao
- RN-064.7: Relatorio de validacao disponivel

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-064.1, RN-064.2 | RF061, RF062 | CN01-CN15 |
| UC02 | RN-064.3, RN-064.4 | UC01, RF043 | CN16-CN28 |
| UC03 | RN-064.5 | UC02 | CN29-CN35 |
| UC04 | RN-064.6, RN-064.7 | UC02 | CN36-CN45 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
