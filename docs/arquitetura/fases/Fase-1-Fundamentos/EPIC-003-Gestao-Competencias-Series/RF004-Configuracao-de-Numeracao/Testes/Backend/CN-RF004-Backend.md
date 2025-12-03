# Cenários de Teste Backend - RF004

**Versão:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF004 - Configuração de Numeração
**Tipo:** API / Backend Tests

---

## Índice de Cenários

| ID | Categoria | Cenário | Prioridade |
|----|-----------|---------|------------|
| CN-BE-001 | Configuração | Criar configuração de numeração sequencial simples | Alta |
| CN-BE-002 | Configuração | Criar configuração de numeração sequencial por ano | Alta |
| CN-BE-003 | Configuração | Criar configuração de numeração por livro | Alta |
| CN-BE-004 | Configuração | Criar configuração de numeração por tipo de ato | Média |
| CN-BE-005 | Configuração | Criar configuração de numeração manual | Média |
| CN-BE-006 | Configuração | Atualizar configuração existente | Alta |
| CN-BE-007 | Configuração | Validar formato de numeração no preview | Alta |
| CN-BE-008 | Configuração | Impedir número inicial menor que último gerado | Alta |
| CN-BE-009 | Configuração | Alertar ao alterar configuração em uso | Média |
| CN-BE-010 | Configuração | Importar configuração de outra competência | Baixa |
| CN-BE-011 | Geração | Gerar próximo número sequencial simples | Alta |
| CN-BE-012 | Geração | Gerar próximo número sequencial por ano | Alta |
| CN-BE-013 | Geração | Gerar próximo número por livro | Alta |
| CN-BE-014 | Geração | Reiniciar numeração na virada do ano | Alta |
| CN-BE-015 | Geração | Garantir unicidade com lock otimista | Alta |
| CN-BE-016 | Geração | Garantir unicidade com lock pessimista | Alta |
| CN-BE-017 | Geração | Evitar race condition em concorrência | Crítica |
| CN-BE-018 | Geração | Aplicar prefixo e sufixo no número | Média |
| CN-BE-019 | Geração | Formatar número com padding de zeros | Média |
| CN-BE-020 | Geração | Incluir ano no formato (YYYY) | Média |
| CN-BE-021 | Geração | Incluir ano no formato (YY) | Média |
| CN-BE-022 | Geração | Aplicar separador no formato | Baixa |
| CN-BE-023 | Reserva | Reservar faixa de números | Alta |
| CN-BE-024 | Reserva | Validar quantidade máxima de reserva | Média |
| CN-BE-025 | Reserva | Gerar comprovante de reserva | Baixa |
| CN-BE-026 | Reserva | Cancelar reserva ativa | Média |
| CN-BE-027 | Reserva | Expirar reserva automaticamente | Média |
| CN-BE-028 | Reserva | Listar reservas ativas | Baixa |
| CN-BE-029 | Correção | Avançar contador de numeração | Alta |
| CN-BE-030 | Correção | Retroceder contador com validação | Alta |
| CN-BE-031 | Correção | Preencher lacuna de numeração | Média |
| CN-BE-032 | Correção | Corrigir duplicidade detectada | Alta |
| CN-BE-033 | Correção | Validar justificativa obrigatória | Alta |
| CN-BE-034 | Correção | Criar log de auditoria crítico | Alta |
| CN-BE-035 | Correção | Criar backup antes de correção | Alta |
| CN-BE-036 | Histórico | Consultar histórico de numeração | Média |
| CN-BE-037 | Histórico | Filtrar por competência | Baixa |
| CN-BE-038 | Histórico | Filtrar por série | Baixa |
| CN-BE-039 | Histórico | Filtrar por período | Média |
| CN-BE-040 | Histórico | Identificar anomalias (lacunas) | Alta |
| CN-BE-041 | Histórico | Identificar anomalias (duplicidades) | Alta |
| CN-BE-042 | Multi-tenancy | Isolar numeração por tenant | Crítica |
| CN-BE-043 | Multi-tenancy | Validar acesso cross-tenant | Crítica |
| CN-BE-044 | Performance | Gerar 1000 números concorrentes | Alta |
| CN-BE-045 | Performance | Verificar deadlock em alta concorrência | Alta |

---

## CN-BE-001: Criar Configuração Sequencial Simples

### Objetivo
Validar criação de configuração de numeração sequencial simples.

### Pré-condições
- Tenant ativo
- Competência cadastrada e ativa
- Usuário autenticado com permissão de configuração

### Entrada
```json
POST /api/v1/competencias/{competenciaId}/numeracao/configuracao

{
  "tipo": "SEQUENCIAL_SIMPLES",
  "prefixo": "DOC",
  "sufixo": "",
  "digitos": 6,
  "separador": "-",
  "incluirAno": false,
  "proximoNumero": 1
}
```

### Processo
1. Validar campos obrigatórios
2. Validar tipo de numeração
3. Validar número de dígitos (1-10)
4. Criar registro de configuração
5. Gerar log de auditoria

### Resultado Esperado
```json
Status: 201 Created

{
  "id": "uuid",
  "competenciaId": "uuid",
  "tipo": "SEQUENCIAL_SIMPLES",
  "prefixo": "DOC",
  "sufixo": "",
  "digitos": 6,
  "separador": "-",
  "incluirAno": false,
  "proximoNumero": 1,
  "previewFormato": "DOC-000001",
  "criadoEm": "2025-12-01T10:00:00Z",
  "criadoPor": "admin@cartorio.com"
}
```

### Validações
- [ ] Status code 201
- [ ] Configuração salva no banco
- [ ] Preview gerado corretamente
- [ ] Log de auditoria criado
- [ ] Resposta contém todos os campos

---

## CN-BE-002: Criar Configuração Sequencial Por Ano

### Objetivo
Validar criação de configuração de numeração que reinicia a cada ano.

### Pré-condições
- Tenant ativo
- Competência cadastrada e ativa
- Usuário autenticado com permissão de configuração

### Entrada
```json
POST /api/v1/competencias/{competenciaId}/numeracao/configuracao

{
  "tipo": "SEQUENCIAL_ANO",
  "prefixo": "ESC",
  "sufixo": "",
  "digitos": 5,
  "separador": "/",
  "incluirAno": true,
  "formatoAno": "YYYY",
  "proximoNumero": 1
}
```

### Processo
1. Validar tipo SEQUENCIAL_ANO
2. Validar campos de ano obrigatórios
3. Validar formato de ano (YYYY ou YY)
4. Criar configuração
5. Inicializar contador com ano corrente

### Resultado Esperado
```json
Status: 201 Created

{
  "id": "uuid",
  "tipo": "SEQUENCIAL_ANO",
  "prefixo": "ESC",
  "digitos": 5,
  "separador": "/",
  "incluirAno": true,
  "formatoAno": "YYYY",
  "proximoNumero": 1,
  "anoAtual": 2025,
  "previewFormato": "ESC/2025/00001"
}
```

### Validações
- [ ] Status code 201
- [ ] Ano atual definido automaticamente
- [ ] Preview inclui ano no formato correto
- [ ] Campos de ano validados

---

## CN-BE-003: Criar Configuração Por Livro

### Objetivo
Validar criação de configuração de numeração independente por série/livro.

### Pré-condições
- Tenant ativo
- Competência cadastrada com séries
- Usuário autenticado

### Entrada
```json
POST /api/v1/competencias/{competenciaId}/numeracao/configuracao

{
  "tipo": "POR_LIVRO",
  "digitos": 4,
  "separador": "/",
  "incluirAno": true,
  "formatoAno": "YYYY",
  "series": [
    {
      "serieId": "serie-1-uuid",
      "prefixo": "LN",
      "proximoNumero": 1
    },
    {
      "serieId": "serie-2-uuid",
      "prefixo": "LP",
      "proximoNumero": 1
    }
  ]
}
```

### Processo
1. Validar tipo POR_LIVRO
2. Validar séries informadas existem
3. Criar configuração base
4. Criar configurações específicas por série
5. Validar prefixos únicos

### Resultado Esperado
```json
Status: 201 Created

{
  "id": "uuid",
  "tipo": "POR_LIVRO",
  "digitos": 4,
  "incluirAno": true,
  "formatoAno": "YYYY",
  "series": [
    {
      "serieId": "serie-1-uuid",
      "prefixo": "LN",
      "proximoNumero": 1,
      "previewFormato": "LN/2025/0001"
    },
    {
      "serieId": "serie-2-uuid",
      "prefixo": "LP",
      "proximoNumero": 1,
      "previewFormato": "LP/2025/0001"
    }
  ]
}
```

### Validações
- [ ] Configuração criada para cada série
- [ ] Preview gerado por série
- [ ] Validação de séries existentes
- [ ] Prefixos não duplicados

---

## CN-BE-011: Gerar Próximo Número Sequencial Simples

### Objetivo
Validar geração automática do próximo número sequencial.

### Pré-condições
- Configuração de numeração SEQUENCIAL_SIMPLES criada
- Último número: 42

### Entrada
```json
POST /api/v1/competencias/{competenciaId}/numeracao/gerar

{
  "contexto": "lavratura_ato"
}
```

### Processo
1. Buscar configuração da competência
2. Adquirir lock na tabela de contador
3. Buscar último número (42)
4. Incrementar (43)
5. Formatar conforme configuração
6. Persistir novo número
7. Liberar lock

### Resultado Esperado
```json
Status: 200 OK

{
  "numero": "DOC-000043",
  "numeroSequencial": 43,
  "formato": {
    "prefixo": "DOC",
    "sequencia": "000043",
    "separador": "-"
  },
  "geradoEm": "2025-12-01T10:00:00Z"
}
```

### Validações
- [ ] Número incrementado corretamente
- [ ] Formato aplicado conforme configuração
- [ ] Lock adquirido e liberado
- [ ] Número único garantido
- [ ] Registro no histórico

---

## CN-BE-012: Gerar Próximo Número Sequencial Por Ano

### Objetivo
Validar geração de número com contexto de ano.

### Pré-condições
- Configuração SEQUENCIAL_ANO criada
- Ano atual: 2025
- Último número do ano: 156

### Entrada
```json
POST /api/v1/competencias/{competenciaId}/numeracao/gerar

{
  "contexto": "lavratura_ato"
}
```

### Processo
1. Buscar configuração
2. Verificar ano atual (2025)
3. Buscar último número do ano (156)
4. Incrementar (157)
5. Formatar: ESC/2025/00157
6. Persistir

### Resultado Esperado
```json
Status: 200 OK

{
  "numero": "ESC/2025/00157",
  "numeroSequencial": 157,
  "ano": 2025,
  "formato": {
    "prefixo": "ESC",
    "ano": "2025",
    "separador": "/",
    "sequencia": "00157"
  }
}
```

### Validações
- [ ] Ano incluído no formato
- [ ] Contador específico do ano usado
- [ ] Formato correto aplicado

---

## CN-BE-014: Reiniciar Numeração na Virada do Ano

### Objetivo
Validar reinício automático da numeração ao mudar o ano.

### Pré-condições
- Configuração SEQUENCIAL_ANO criada
- Ano configurado: 2024
- Último número: 2024/00999
- Data do sistema: 01/01/2025

### Entrada
```json
POST /api/v1/competencias/{competenciaId}/numeracao/gerar

{
  "contexto": "lavratura_ato"
}
```

### Processo
1. Buscar configuração
2. Verificar ano atual (2025) != ano configurado (2024)
3. Reiniciar contador para 1
4. Atualizar ano para 2025
5. Formatar: ESC/2025/00001
6. Persistir

### Resultado Esperado
```json
Status: 200 OK

{
  "numero": "ESC/2025/00001",
  "numeroSequencial": 1,
  "ano": 2025,
  "viradaAno": true,
  "anoAnterior": 2024,
  "formato": {
    "prefixo": "ESC",
    "ano": "2025",
    "separador": "/",
    "sequencia": "00001"
  }
}
```

### Validações
- [ ] Contador reiniciado para 1
- [ ] Ano atualizado para 2025
- [ ] Flag de virada de ano informada
- [ ] Log de auditoria da virada

---

## CN-BE-017: Evitar Race Condition em Concorrência

### Objetivo
Validar que múltiplas requisições simultâneas não geram números duplicados.

### Pré-condições
- Configuração de numeração criada
- Último número: 100

### Entrada
Executar 10 requisições paralelas:
```json
POST /api/v1/competencias/{competenciaId}/numeracao/gerar
```

### Processo
1. 10 threads solicitam número simultaneamente
2. Cada uma tenta adquirir lock
3. Somente 1 adquire por vez
4. Gera número e libera lock
5. Próxima thread adquire lock

### Resultado Esperado
- 10 números gerados: 101, 102, 103, 104, 105, 106, 107, 108, 109, 110
- Sem duplicatas
- Sem lacunas

### Validações
- [ ] Todos os números únicos
- [ ] Sequência contínua (101-110)
- [ ] Nenhum número duplicado
- [ ] Nenhuma lacuna na sequência
- [ ] Lock funcionou corretamente
- [ ] Timeout configurado (5s)

---

## CN-BE-023: Reservar Faixa de Números

### Objetivo
Validar reserva de múltiplos números para uso offline.

### Pré-condições
- Configuração criada
- Último número: 200
- Usuário autenticado

### Entrada
```json
POST /api/v1/competencias/{competenciaId}/numeracao/reservar

{
  "quantidade": 10,
  "motivo": "Trabalho offline - cartório auxiliar",
  "validade": "2025-12-31"
}
```

### Processo
1. Validar quantidade (1-100)
2. Validar validade futura
3. Adquirir lock
4. Reservar números 201-210
5. Atualizar contador para 211
6. Criar registro de reserva
7. Gerar comprovante

### Resultado Esperado
```json
Status: 201 Created

{
  "id": "reserva-uuid",
  "competenciaId": "uuid",
  "numeroInicial": 201,
  "numeroFinal": 210,
  "quantidade": 10,
  "formatoInicial": "DOC-000201",
  "formatoFinal": "DOC-000210",
  "motivo": "Trabalho offline - cartório auxiliar",
  "validade": "2025-12-31",
  "status": "ATIVA",
  "reservadoPor": "admin@cartorio.com",
  "reservadoEm": "2025-12-01T10:00:00Z",
  "comprovante": "base64_pdf_comprovante"
}
```

### Validações
- [ ] Faixa de números reservada
- [ ] Contador avançado corretamente
- [ ] Status ATIVA
- [ ] Comprovante gerado
- [ ] Log de auditoria

---

## CN-BE-029: Avançar Contador de Numeração

### Objetivo
Validar correção manual para avançar o contador.

### Pré-condições
- Configuração existente
- Último número: 500
- Usuário com permissão de correção

### Entrada
```json
POST /api/v1/competencias/{competenciaId}/numeracao/corrigir

{
  "tipoCorrecao": "AVANCAR_CONTADOR",
  "valorAtual": 500,
  "novoValor": 600,
  "justificativa": "Migração de sistema legado - reservar faixa 501-600 para uso manual",
  "senha": "senha_confirmacao"
}
```

### Processo
1. Validar senha do usuário
2. Validar novo valor > valor atual
3. Criar backup da configuração
4. Atualizar contador para 600
5. Marcar números 501-600 como "PULADOS"
6. Criar log de auditoria CRÍTICO
7. Notificar super admin

### Resultado Esperado
```json
Status: 200 OK

{
  "correcaoId": "uuid",
  "tipoCorrecao": "AVANCAR_CONTADOR",
  "valorAnterior": 500,
  "valorNovo": 600,
  "numerosPulados": 100,
  "justificativa": "Migração de sistema legado...",
  "executadoPor": "admin@cartorio.com",
  "executadoEm": "2025-12-01T10:00:00Z",
  "backupId": "backup-uuid",
  "logAuditoriaId": "log-uuid"
}
```

### Validações
- [ ] Contador atualizado para 600
- [ ] Números 501-600 marcados como pulados
- [ ] Backup criado
- [ ] Log de auditoria nível CRÍTICO
- [ ] Notificação enviada
- [ ] Senha validada

---

## CN-BE-030: Retroceder Contador com Validação

### Objetivo
Validar correção de ALTO risco para retroceder contador.

### Pré-condições
- Configuração existente
- Último número: 500
- Números 495-500 não utilizados
- Usuário com permissão de super admin

### Entrada
```json
POST /api/v1/competencias/{competenciaId}/numeracao/corrigir

{
  "tipoCorrecao": "RETROCEDER_CONTADOR",
  "valorAtual": 500,
  "novoValor": 494,
  "justificativa": "Erro de importação - números 495-500 gerados indevidamente",
  "senha": "senha_confirmacao",
  "documentoComprobatorio": "base64_documento"
}
```

### Processo
1. Validar usuário é super admin
2. Validar senha
3. Verificar números 495-500 não estão em uso
4. Solicitar aprovação adicional
5. Criar backup
6. Retroceder contador para 494
7. Log de auditoria CRÍTICO

### Resultado Esperado
```json
Status: 200 OK

{
  "correcaoId": "uuid",
  "tipoCorrecao": "RETROCEDER_CONTADOR",
  "valorAnterior": 500,
  "valorNovo": 494,
  "numerosAfetados": [495, 496, 497, 498, 499, 500],
  "risco": "ALTO",
  "aprovacaoRequerida": true,
  "backupId": "backup-uuid"
}
```

### Validações
- [ ] Apenas super admin pode executar
- [ ] Números não utilizados verificados
- [ ] Backup obrigatório criado
- [ ] Documento comprobatório anexado
- [ ] Aprovação adicional solicitada
- [ ] Log CRÍTICO criado

---

## CN-BE-040: Identificar Lacunas no Histórico

### Objetivo
Validar detecção de números pulados na sequência.

### Pré-condições
- Histórico com números: 1, 2, 3, 5, 6, 8, 9, 10

### Entrada
```json
GET /api/v1/competencias/{competenciaId}/numeracao/historico/anomalias
```

### Processo
1. Buscar todos os números gerados
2. Identificar lacunas na sequência
3. Buscar motivo das lacunas (reserva, correção, etc)
4. Retornar lista de anomalias

### Resultado Esperado
```json
Status: 200 OK

{
  "anomalias": [
    {
      "tipo": "LACUNA",
      "numerosPulados": [4, 7],
      "motivo": "RESERVA_EXPIRADA",
      "detalhes": {
        "reservaId": "uuid",
        "expiradaEm": "2025-11-30"
      }
    }
  ],
  "totalAnomalias": 1,
  "totalNumerosPulados": 2
}
```

### Validações
- [ ] Lacunas identificadas corretamente
- [ ] Motivo das lacunas informado
- [ ] Detalhes adicionais disponíveis

---

## CN-BE-042: Isolar Numeração Por Tenant

### Objetivo
Validar isolamento completo de numeração entre tenants.

### Pré-condições
- Tenant A com competência "Notas"
- Tenant B com competência "Notas"
- Ambas com último número: 100

### Entrada
```json
# Tenant A
POST /api/v1/competencias/{competenciaIdTenantA}/numeracao/gerar
Headers: X-Tenant-Id: tenant-a

# Tenant B
POST /api/v1/competencias/{competenciaIdTenantB}/numeracao/gerar
Headers: X-Tenant-Id: tenant-b
```

### Processo
1. Gerar número para Tenant A
2. Gerar número para Tenant B
3. Verificar isolamento

### Resultado Esperado
```json
# Tenant A
{
  "numero": "DOC-000101",
  "tenantId": "tenant-a"
}

# Tenant B
{
  "numero": "DOC-000101",
  "tenantId": "tenant-b"
}
```

### Validações
- [ ] Cada tenant tem sequência independente
- [ ] Mesmos números em tenants diferentes (isolamento)
- [ ] Constraint de unicidade por tenant
- [ ] Impossível acessar dados de outro tenant

---

## CN-BE-044: Gerar 1000 Números Concorrentes

### Objetivo
Validar performance e consistência em alta concorrência.

### Pré-condições
- Configuração criada
- Último número: 1000

### Entrada
1000 requisições simultâneas:
```json
POST /api/v1/competencias/{competenciaId}/numeracao/gerar
```

### Processo
1. Executar 1000 threads em paralelo
2. Cada thread solicita um número
3. Medir tempo de resposta
4. Verificar consistência

### Resultado Esperado
- 1000 números únicos gerados: 1001-2000
- Sem duplicatas
- Sem lacunas
- Tempo médio < 100ms por requisição
- Sem deadlocks

### Validações
- [ ] 1000 números únicos
- [ ] Sequência 1001-2000 completa
- [ ] Performance aceitável
- [ ] Sem erros de deadlock
- [ ] Lock funcionando corretamente
- [ ] Todos os números registrados no histórico

---

## Resumo de Cobertura

### Por Categoria
- **Configuração:** 10 cenários
- **Geração:** 12 cenários
- **Reserva:** 6 cenários
- **Correção:** 7 cenários
- **Histórico:** 6 cenários
- **Multi-tenancy:** 2 cenários
- **Performance:** 2 cenários

### Por Prioridade
- **Crítica:** 3 cenários
- **Alta:** 25 cenários
- **Média:** 14 cenários
- **Baixa:** 3 cenários

### Cobertura de Casos de Uso
- UC01: 10 cenários (100%)
- UC02: 3 cenários (100%)
- UC03: 12 cenários (100%)
- UC04: 6 cenários (100%)
- UC05: 7 cenários (100%)
- UC06: 6 cenários (100%)

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Claude Code | Versão inicial |
