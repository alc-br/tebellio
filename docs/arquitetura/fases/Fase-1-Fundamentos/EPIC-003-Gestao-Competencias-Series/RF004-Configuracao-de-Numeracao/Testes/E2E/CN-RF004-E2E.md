# Cenários de Teste E2E - RF004

**Versão:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF004 - Configuração de Numeração
**Tipo:** End-to-End Tests

---

## Índice de Cenários

| ID | Categoria | Cenário | Prioridade |
|----|-----------|---------|------------|
| CN-E2E-001 | Fluxo Completo | Configurar numeração e gerar números | Crítica |
| CN-E2E-002 | Fluxo Completo | Configurar numeração por ano e testar virada | Alta |
| CN-E2E-003 | Fluxo Completo | Configurar por livro e gerar em séries | Alta |
| CN-E2E-004 | Fluxo Completo | Reservar números e utilizar offline | Alta |
| CN-E2E-005 | Fluxo Completo | Corrigir numeração com justificativa | Alta |
| CN-E2E-006 | Fluxo Completo | Importar configuração de outra competência | Média |
| CN-E2E-007 | Concorrência | Gerar números simultaneamente sem duplicatas | Crítica |
| CN-E2E-008 | Validação | Impedir configuração inválida | Alta |
| CN-E2E-009 | Validação | Alertar ao editar configuração em uso | Alta |
| CN-E2E-010 | Histórico | Consultar histórico e identificar anomalias | Média |
| CN-E2E-011 | Multi-tenancy | Isolar numeração entre tenants | Crítica |
| CN-E2E-012 | Permissões | Bloquear correção sem permissão | Alta |
| CN-E2E-013 | Navegação | Navegar entre telas de configuração | Média |
| CN-E2E-014 | Persistência | Recarregar página e manter estado | Média |
| CN-E2E-015 | Integração | Gerar número durante lavratura de ato | Crítica |

---

## CN-E2E-001: Configurar Numeração e Gerar Números

### Objetivo
Validar fluxo completo de configuração e geração de números.

### Pré-condições
- Sistema limpo (sem configuração)
- Usuário admin autenticado
- Competência "Notas" cadastrada

### Passos
1. Login como admin@cartorio.com
2. Navegar para "Configurações > Competências"
3. Selecionar competência "Notas"
4. Clicar em aba "Numeração"
5. Clicar em "Nova Configuração"
6. Preencher formulário:
   - Tipo: Sequencial Simples
   - Prefixo: ESC
   - Dígitos: 6
   - Separador: -
   - Próximo número: 1
7. Verificar preview: "ESC-000001"
8. Clicar em "Salvar"
9. Verificar mensagem de sucesso
10. Navegar para "Atos > Nova Escritura"
11. Verificar campo "Número" preenchido automaticamente
12. Verificar valor: "ESC-000001"
13. Salvar ato
14. Criar novo ato
15. Verificar número: "ESC-000002"

### Resultado Esperado
```
✓ Configuração criada com sucesso
✓ Preview gerado corretamente
✓ Primeiro número: ESC-000001
✓ Segundo número: ESC-000002
✓ Sequência incrementada corretamente
✓ Números únicos garantidos
```

### Validações
- [ ] Configuração persistida no banco
- [ ] Números gerados sequencialmente
- [ ] Sem duplicatas
- [ ] Histórico registrado
- [ ] Auditoria completa

---

## CN-E2E-002: Configurar Por Ano e Testar Virada

### Objetivo
Validar numeração que reinicia a cada ano.

### Pré-condições
- Sistema com data configurável
- Usuário admin autenticado

### Passos
1. Login como admin
2. Configurar numeração:
   - Tipo: Sequencial por Ano
   - Prefixo: RC
   - Dígitos: 5
   - Separador: /
   - Incluir ano: Sim
   - Formato: YYYY
   - Próximo: 1
3. Verificar preview: "RC/2025/00001"
4. Salvar configuração
5. Gerar 3 números
6. Verificar: RC/2025/00001, RC/2025/00002, RC/2025/00003
7. **Mudar data do sistema para 01/01/2026**
8. Gerar novo número
9. Verificar: RC/2026/00001 (reiniciou)
10. Gerar mais 2 números
11. Verificar: RC/2026/00002, RC/2026/00003

### Resultado Esperado
```
Ano 2025:
✓ RC/2025/00001
✓ RC/2025/00002
✓ RC/2025/00003

Virada para 2026:
✓ RC/2026/00001 (contador reiniciado)
✓ RC/2026/00002
✓ RC/2026/00003

Histórico:
✓ 6 registros totais
✓ 3 com ano 2025
✓ 3 com ano 2026
✓ Log de virada de ano registrado
```

### Validações
- [ ] Contador reinicia na virada
- [ ] Ano atualizado automaticamente
- [ ] Log de auditoria da virada
- [ ] Histórico mantém ambos os anos

---

## CN-E2E-003: Configurar Por Livro e Gerar em Séries

### Objetivo
Validar numeração independente por série/livro.

### Pré-condições
- Competência "Imóveis" com 2 séries:
  - Livro 2 - Registro Geral
  - Livro 3 - Registro Auxiliar

### Passos
1. Login como admin
2. Configurar numeração da competência:
   - Tipo: Por Livro
   - Dígitos: 4
   - Incluir ano: Sim
3. Configurar Livro 2:
   - Prefixo: MAT
   - Próximo: 1
4. Configurar Livro 3:
   - Prefixo: AVB
   - Próximo: 1
5. Lavrar matrícula no Livro 2
6. Verificar número: MAT/2025/0001
7. Lavrar matrícula no Livro 2
8. Verificar número: MAT/2025/0002
9. Lavrar averbação no Livro 3
10. Verificar número: AVB/2025/0001
11. Lavrar averbação no Livro 3
12. Verificar número: AVB/2025/0002
13. Lavrar matrícula no Livro 2
14. Verificar número: MAT/2025/0003

### Resultado Esperado
```
Livro 2 (Matrículas):
✓ MAT/2025/0001
✓ MAT/2025/0002
✓ MAT/2025/0003

Livro 3 (Averbações):
✓ AVB/2025/0001
✓ AVB/2025/0002

Independência:
✓ Séries com sequências independentes
✓ Prefixos distintos
✓ Contadores separados
```

### Validações
- [ ] Sequências independentes por série
- [ ] Prefixos corretos aplicados
- [ ] Não há interferência entre séries
- [ ] Histórico separado por série

---

## CN-E2E-004: Reservar Números e Utilizar Offline

### Objetivo
Validar reserva de faixa de números para trabalho offline.

### Pré-condições
- Configuração de numeração existente
- Último número gerado: 100

### Passos
1. Login como admin
2. Navegar para "Configurações > Numeração"
3. Clicar em "Reservar Números"
4. Preencher:
   - Quantidade: 10
   - Motivo: Trabalho offline - cartório auxiliar
   - Validade: 31/12/2025
5. Verificar preview: "DOC-000101 a DOC-000110"
6. Clicar em "Reservar"
7. Verificar mensagem de sucesso
8. Baixar comprovante PDF
9. Abrir comprovante e verificar:
   - Faixa reservada
   - Data e hora
   - Responsável
   - Motivo
10. Simular uso offline (registrar 3 números)
11. Navegar para lista de reservas
12. Verificar status: "3/10 utilizados"
13. Tentar gerar número automaticamente
14. Verificar que pulou faixa reservada: DOC-000111

### Resultado Esperado
```
Reserva criada:
✓ Faixa: 101 a 110
✓ Status: ATIVA
✓ Comprovante gerado

Uso offline:
✓ 3 números utilizados (101, 102, 103)
✓ 7 números ainda disponíveis

Geração automática:
✓ Próximo número: 111 (pulou faixa reservada)
✓ Faixa 101-110 não gerada automaticamente
```

### Validações
- [ ] Reserva criada corretamente
- [ ] Comprovante contém informações corretas
- [ ] Faixa não gerada automaticamente
- [ ] Contador avançado após reserva

---

## CN-E2E-005: Corrigir Numeração com Justificativa

### Objetivo
Validar correção manual da numeração com auditoria completa.

### Pré-condições
- Configuração existente
- Último número: 500
- Usuário admin autenticado

### Passos
1. Login como admin
2. Navegar para "Configurações > Numeração"
3. Clicar em "Corrigir Numeração"
4. Selecionar tipo: Avançar Contador
5. Verificar valor atual: 500
6. Informar novo valor: 600
7. Preencher justificativa:
   "Migração de sistema legado. Necessário reservar faixa 501-600 para inserção manual de documentos históricos."
8. Informar senha de confirmação
9. Clicar em "Aplicar Correção"
10. Verificar dialog de confirmação
11. Confirmar operação
12. Verificar mensagem de sucesso
13. Navegar para histórico
14. Verificar log de correção registrado
15. Gerar novo número
16. Verificar: DOC-000600
17. Navegar para auditoria
18. Verificar:
    - Operação registrada com nível CRÍTICO
    - Backup criado
    - Justificativa completa
    - Usuário e timestamp

### Resultado Esperado
```
Correção aplicada:
✓ Contador avançado de 500 para 600
✓ 100 números marcados como pulados (501-600)
✓ Próximo número gerado: 600

Auditoria:
✓ Log nível CRÍTICO criado
✓ Backup ID: backup-xxx
✓ Justificativa completa registrada
✓ Notificação enviada para super admin
✓ Timestamp preciso
✓ Possibilidade de rollback
```

### Validações
- [ ] Correção executada
- [ ] Contador atualizado
- [ ] Log de auditoria CRÍTICO
- [ ] Backup criado
- [ ] Justificativa obrigatória
- [ ] Senha validada

---

## CN-E2E-007: Gerar Números Simultaneamente Sem Duplicatas

### Objetivo
Validar que múltiplos usuários gerando números simultaneamente não causam duplicatas.

### Pré-condições
- Configuração de numeração criada
- 3 usuários autenticados em diferentes browsers/sessões
- Último número: 200

### Passos
1. **Usuário 1** inicia lavratura de escritura
2. **Usuário 2** inicia lavratura de escritura (simultaneamente)
3. **Usuário 3** inicia lavratura de escritura (simultaneamente)
4. Sistema gera números para cada usuário
5. Verificar números gerados
6. Repetir processo 10 vezes
7. Ao final, verificar histórico completo
8. Validar sequência de todos os 30 números gerados

### Resultado Esperado
```
Geração simultânea:
✓ Usuário 1: DOC-000201, DOC-000204, DOC-000207...
✓ Usuário 2: DOC-000202, DOC-000205, DOC-000208...
✓ Usuário 3: DOC-000203, DOC-000206, DOC-000209...

Total de 30 números:
✓ Todos únicos (201-230)
✓ Sem duplicatas
✓ Sem lacunas
✓ Sequência completa
✓ Lock funcionou corretamente
```

### Validações
- [ ] 30 números únicos gerados
- [ ] Sequência 201-230 completa
- [ ] Nenhuma duplicata
- [ ] Nenhuma lacuna
- [ ] Histórico com 30 registros
- [ ] Cada usuário obteve números válidos

---

## CN-E2E-008: Impedir Configuração Inválida

### Objetivo
Validar que o sistema impede configurações inválidas.

### Cenários de Teste

#### 8.1: Dígitos Inválidos
```
Tentativa: digitos = 15
Resultado: ❌ "Número de dígitos deve estar entre 1 e 10"
```

#### 8.2: Próximo Número Zero
```
Tentativa: proximoNumero = 0
Resultado: ❌ "Próximo número deve ser maior que zero"
```

#### 8.3: Próximo Número Menor que Último
```
Último gerado: 500
Tentativa: proximoNumero = 450
Resultado: ❌ "Próximo número deve ser maior que 500"
```

#### 8.4: Sequencial Ano Sem Formato
```
Tipo: SEQUENCIAL_ANO
Tentativa: formatoAno = null
Resultado: ❌ "Formato de ano é obrigatório para tipo SEQUENCIAL_ANO"
```

#### 8.5: Por Livro Sem Séries
```
Tipo: POR_LIVRO
Tentativa: series = []
Resultado: ❌ "Selecione ao menos uma série"
```

### Validações
- [ ] Todas as validações bloqueiam submissão
- [ ] Mensagens claras exibidas
- [ ] Formulário não reseta
- [ ] Focus no campo com erro

---

## CN-E2E-011: Isolar Numeração Entre Tenants

### Objetivo
Validar isolamento completo de numeração entre cartórios (tenants).

### Pré-condições
- Tenant A: Cartório 1º Ofício
- Tenant B: Cartório 2º Ofício
- Ambos com competência "Notas"
- Ambos com configuração idêntica

### Passos
1. **Tenant A:**
   - Login: admin@cartorio1.com
   - Criar configuração: ESC-XXXXXX
   - Gerar números: 1, 2, 3
2. **Tenant B:**
   - Login: admin@cartorio2.com
   - Criar configuração: ESC-XXXXXX (mesma)
   - Gerar números: 1, 2, 3
3. Verificar isolamento
4. **Tenant A:**
   - Tentar acessar dados de Tenant B
   - Verificar acesso negado
5. **Tenant B:**
   - Consultar histórico
   - Verificar apenas seus próprios números

### Resultado Esperado
```
Tenant A:
✓ Números: ESC-000001, ESC-000002, ESC-000003
✓ Último número: 3

Tenant B:
✓ Números: ESC-000001, ESC-000002, ESC-000003
✓ Último número: 3

Isolamento:
✓ Mesmos números em tenants diferentes
✓ Sequências independentes
✓ Impossível acessar dados cross-tenant
✓ Queries filtradas por tenant_id
✓ Constraint de unicidade por tenant
```

### Validações
- [ ] Cada tenant tem sua própria sequência
- [ ] Números podem ser iguais em tenants diferentes
- [ ] Impossível acessar dados de outro tenant
- [ ] Queries sempre filtradas por tenant_id
- [ ] Violação de acesso retorna 403

---

## CN-E2E-012: Bloquear Correção Sem Permissão

### Objetivo
Validar controle de acesso para operações de correção.

### Pré-condições
- Usuário operador (sem permissão de correção)
- Usuário admin (com permissão)

### Passos
1. **Como Operador:**
   - Login: operador@cartorio.com
   - Navegar para "Configurações > Numeração"
   - Verificar que botão "Corrigir" não aparece
   - Tentar acessar URL direta de correção
   - Verificar redirecionamento/erro 403
2. **Como Admin:**
   - Login: admin@cartorio.com
   - Navegar para "Configurações > Numeração"
   - Verificar botão "Corrigir" visível
   - Clicar e acessar modal de correção
   - Aplicar correção com sucesso

### Resultado Esperado
```
Operador (sem permissão):
✓ Botão "Corrigir" não exibido
✓ URL direta bloqueada
✓ Erro 403: "Você não tem permissão para esta operação"

Admin (com permissão):
✓ Botão "Corrigir" visível
✓ Modal abre corretamente
✓ Correção executada com sucesso
```

### Validações
- [ ] UI adapta-se às permissões
- [ ] API valida permissões
- [ ] Acesso direto bloqueado
- [ ] Mensagens claras de acesso negado

---

## CN-E2E-015: Gerar Número Durante Lavratura de Ato

### Objetivo
Validar integração completa entre numeração e lavratura de atos.

### Pré-condições
- Configuração de numeração ativa
- Usuário operador autenticado

### Passos
1. Login como operador
2. Navegar para "Atos > Nova Escritura"
3. Preencher dados básicos:
   - Tipo: Compra e Venda
   - Partes: João Silva e Maria Souza
4. Verificar que campo "Número" é preenchido automaticamente
5. Verificar número gerado: ESC-000042
6. Salvar ato como rascunho
7. Verificar que número foi reservado
8. Editar ato
9. Verificar que número permanece o mesmo
10. Finalizar lavratura
11. Verificar ato salvo com número definitivo
12. Criar novo ato
13. Verificar novo número: ESC-000043
14. Cancelar criação
15. Criar outro ato
16. Verificar que número foi reutilizado: ESC-000043

### Resultado Esperado
```
Fluxo normal:
✓ Número gerado automaticamente ao iniciar
✓ Número reservado durante edição
✓ Número definitivo após finalizar
✓ Próximo ato incrementa sequência

Cancelamento:
✓ Número não utilizado é liberado
✓ Próximo ato pode reutilizar número
```

### Validações
- [ ] Número gerado no início da lavratura
- [ ] Número mantido durante edição
- [ ] Número definitivo após finalização
- [ ] Número liberado se cancelar
- [ ] Histórico registra todas as etapas

---

## Matriz de Cobertura E2E

### Por Caso de Uso
- **UC01 (Configurar):** CN-E2E-001, 002, 003, 006, 008
- **UC02 (Config Série):** CN-E2E-003
- **UC03 (Gerar):** CN-E2E-001, 002, 003, 007, 015
- **UC04 (Reservar):** CN-E2E-004
- **UC05 (Corrigir):** CN-E2E-005, 012
- **UC06 (Histórico):** CN-E2E-010

### Por Prioridade
- **Crítica:** 5 cenários
- **Alta:** 7 cenários
- **Média:** 3 cenários

### Fluxos Cobertos
- Configuração completa
- Geração de números
- Reserva e uso offline
- Correção com auditoria
- Concorrência
- Multi-tenancy
- Permissões
- Integração com atos

---

## Dados de Teste

### Usuários
```
Admin: admin@cartorio.com / senha123
Operador: operador@cartorio.com / senha123
Tenant B Admin: admin@cartorio2.com / senha123
```

### Competências
```
- Notas (NOTAS)
- Registro Civil (REGISTRO_CIVIL)
- Imóveis (IMOVEIS)
```

### Séries
```
- Livro 2 - Registro Geral
- Livro 3 - Registro Auxiliar
```

---

## Ambiente de Teste

### Requisitos
- Banco de dados limpo
- Seed data carregado
- Serviços dependentes ativos
- Browser: Chrome headless
- Resolução: 1920x1080

### Limpeza Entre Testes
```bash
# Resetar banco
npm run test:e2e:reset-db

# Carregar seeds
npm run test:e2e:seed

# Executar testes
npm run test:e2e
```

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Claude Code | Versão inicial |
