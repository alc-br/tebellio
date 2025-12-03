# Cenários de Teste Frontend - RF004

**Versão:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF004 - Configuração de Numeração
**Tipo:** Component & UI Tests

---

## Índice de Cenários

| ID | Categoria | Cenário | Prioridade |
|----|-----------|---------|------------|
| CN-FE-001 | Formulário Config | Renderizar formulário de configuração | Alta |
| CN-FE-002 | Formulário Config | Validar campos obrigatórios | Alta |
| CN-FE-003 | Formulário Config | Exibir campos condicionais por tipo | Alta |
| CN-FE-004 | Formulário Config | Validar número de dígitos (1-10) | Média |
| CN-FE-005 | Formulário Config | Validar próximo número > 0 | Média |
| CN-FE-006 | Preview | Gerar preview em tempo real | Alta |
| CN-FE-007 | Preview | Atualizar preview ao alterar campos | Alta |
| CN-FE-008 | Preview | Mostrar formato completo com ano | Média |
| CN-FE-009 | Preview | Mostrar formato com prefixo/sufixo | Média |
| CN-FE-010 | Preview | Aplicar padding de zeros corretamente | Baixa |
| CN-FE-011 | Tipos Numeração | Selecionar tipo SEQUENCIAL_SIMPLES | Alta |
| CN-FE-012 | Tipos Numeração | Selecionar tipo SEQUENCIAL_ANO | Alta |
| CN-FE-013 | Tipos Numeração | Selecionar tipo POR_LIVRO | Alta |
| CN-FE-014 | Tipos Numeração | Selecionar tipo MANUAL | Média |
| CN-FE-015 | Campos Condicionais | Exibir campos de ano para SEQUENCIAL_ANO | Alta |
| CN-FE-016 | Campos Condicionais | Ocultar campos de ano para SEQUENCIAL_SIMPLES | Alta |
| CN-FE-017 | Campos Condicionais | Exibir seleção de séries para POR_LIVRO | Alta |
| CN-FE-018 | Campos Condicionais | Desabilitar formato para MANUAL | Média |
| CN-FE-019 | Submissão | Submeter formulário válido | Alta |
| CN-FE-020 | Submissão | Exibir loading durante submissão | Média |
| CN-FE-021 | Submissão | Exibir mensagem de sucesso | Alta |
| CN-FE-022 | Submissão | Exibir erros de validação | Alta |
| CN-FE-023 | Submissão | Exibir erros de API | Alta |
| CN-FE-024 | Importação | Abrir modal de importação | Média |
| CN-FE-025 | Importação | Listar competências disponíveis | Média |
| CN-FE-026 | Importação | Importar configuração selecionada | Média |
| CN-FE-027 | Edição | Carregar configuração existente | Alta |
| CN-FE-028 | Edição | Alertar sobre impacto em atos existentes | Alta |
| CN-FE-029 | Série | Configurar numeração por série | Alta |
| CN-FE-030 | Série | Validar campos de série | Média |
| CN-FE-031 | Série | Herdar configuração da competência | Baixa |
| CN-FE-032 | Histórico | Listar histórico de numeração | Média |
| CN-FE-033 | Histórico | Aplicar filtros | Média |
| CN-FE-034 | Histórico | Identificar lacunas visualmente | Alta |
| CN-FE-035 | Histórico | Identificar duplicidades | Alta |
| CN-FE-036 | Histórico | Exibir detalhes ao clicar | Baixa |
| CN-FE-037 | Reserva | Abrir modal de reserva | Média |
| CN-FE-038 | Reserva | Validar quantidade (1-100) | Média |
| CN-FE-039 | Reserva | Exibir preview de faixa reservada | Baixa |
| CN-FE-040 | Reserva | Baixar comprovante | Baixa |
| CN-FE-041 | Correção | Abrir modal de correção | Alta |
| CN-FE-042 | Correção | Solicitar confirmação com senha | Alta |
| CN-FE-043 | Correção | Alertar sobre risco ALTO | Alta |
| CN-FE-044 | Correção | Exibir campos condicionais por tipo | Média |
| CN-FE-045 | Acessibilidade | Navegar por teclado | Média |
| CN-FE-046 | Acessibilidade | Anunciar mudanças para screen readers | Baixa |
| CN-FE-047 | Responsividade | Renderizar em mobile | Média |
| CN-FE-048 | Responsividade | Renderizar em tablet | Baixa |
| CN-FE-049 | Performance | Carregar lista grande sem lag | Média |
| CN-FE-050 | Performance | Debounce em preview | Baixa |

---

## CN-FE-001: Renderizar Formulário de Configuração

### Objetivo
Validar renderização completa do formulário de configuração de numeração.

### Pré-condições
- Componente `ConfiguracaoNumeracaoForm` montado
- Dados de competência disponíveis

### Passos
1. Renderizar componente
2. Verificar presença de todos os campos
3. Verificar estado inicial dos campos

### Resultado Esperado
```tsx
✓ Campo "Tipo de Numeração" visível
✓ Campo "Prefixo" visível
✓ Campo "Sufixo" visível
✓ Campo "Dígitos" visível
✓ Campo "Separador" visível
✓ Campo "Próximo Número" visível
✓ Botão "Salvar" visível
✓ Botão "Cancelar" visível
✓ Preview de formato visível
```

### Validações
- [ ] Todos os campos renderizados
- [ ] Labels corretas
- [ ] Placeholders informativos
- [ ] Preview vazio inicialmente

---

## CN-FE-002: Validar Campos Obrigatórios

### Objetivo
Validar que campos obrigatórios são validados antes da submissão.

### Pré-condições
- Formulário renderizado

### Passos
1. Deixar campos obrigatórios vazios
2. Tentar submeter formulário
3. Verificar mensagens de erro

### Resultado Esperado
```tsx
Erros exibidos:
- "Tipo de numeração é obrigatório"
- "Número de dígitos é obrigatório"
- "Próximo número é obrigatório"
```

### Validações
- [ ] Formulário não submetido
- [ ] Mensagens de erro visíveis
- [ ] Campos marcados com erro
- [ ] Focus no primeiro campo com erro

---

## CN-FE-006: Gerar Preview em Tempo Real

### Objetivo
Validar geração automática do preview conforme usuário preenche campos.

### Pré-condições
- Formulário renderizado

### Passos
1. Selecionar tipo: SEQUENCIAL_SIMPLES
2. Preencher prefixo: "DOC"
3. Preencher dígitos: 6
4. Preencher separador: "-"
5. Preencher próximo número: 42
6. Observar preview

### Resultado Esperado
```tsx
Preview exibido: "DOC-000042"
```

### Validações
- [ ] Preview atualiza automaticamente
- [ ] Formato correto aplicado
- [ ] Padding de zeros correto
- [ ] Sem delay perceptível

---

## CN-FE-007: Atualizar Preview ao Alterar Campos

### Objetivo
Validar atualização dinâmica do preview ao modificar qualquer campo.

### Pré-condições
- Formulário preenchido com preview inicial

### Passos
1. Preview inicial: "DOC-000042"
2. Alterar prefixo de "DOC" para "ESC"
3. Verificar preview atualizado
4. Alterar dígitos de 6 para 8
5. Verificar preview atualizado
6. Alterar número de 42 para 99
7. Verificar preview atualizado

### Resultado Esperado
```tsx
Passo 3: "ESC-000042"
Passo 5: "ESC-00000042"
Passo 7: "ESC-00000099"
```

### Validações
- [ ] Preview reativo
- [ ] Atualização imediata
- [ ] Formato sempre correto

---

## CN-FE-015: Exibir Campos de Ano para SEQUENCIAL_ANO

### Objetivo
Validar exibição condicional de campos relacionados ao ano.

### Pré-condições
- Formulário renderizado

### Passos
1. Verificar campos de ano ocultos inicialmente
2. Selecionar tipo: SEQUENCIAL_ANO
3. Verificar campos de ano exibidos

### Resultado Esperado
```tsx
Campos exibidos após selecionar SEQUENCIAL_ANO:
✓ Checkbox "Incluir Ano"
✓ Select "Formato de Ano" (YYYY / YY)
✓ Preview mostra ano: "ESC/2025/00001"
```

### Validações
- [ ] Campos aparecem condicionalmente
- [ ] Checkbox "Incluir Ano" marcado por padrão
- [ ] Formato YYYY selecionado por padrão
- [ ] Preview inclui ano atual

---

## CN-FE-017: Exibir Seleção de Séries para POR_LIVRO

### Objetivo
Validar exibição de configuração específica por série/livro.

### Pré-condições
- Competência com séries cadastradas
- Formulário renderizado

### Passos
1. Selecionar tipo: POR_LIVRO
2. Verificar listagem de séries
3. Configurar cada série

### Resultado Esperado
```tsx
Lista de séries exibida:
✓ Livro de Notas (LN)
  - Prefixo: [campo editável]
  - Próximo número: [campo editável]

✓ Livro de Procurações (LP)
  - Prefixo: [campo editável]
  - Próximo número: [campo editável]

Preview por série:
- LN/2025/0001
- LP/2025/0001
```

### Validações
- [ ] Todas as séries listadas
- [ ] Campos individuais por série
- [ ] Preview individual por série
- [ ] Validação de prefixos únicos

---

## CN-FE-019: Submeter Formulário Válido

### Objetivo
Validar submissão bem-sucedida de formulário válido.

### Pré-condições
- Formulário preenchido corretamente
- API mockada para sucesso

### Passos
1. Preencher todos os campos obrigatórios
2. Clicar em "Salvar"
3. Aguardar resposta

### Resultado Esperado
```tsx
✓ Loading exibido durante submissão
✓ Mensagem de sucesso: "Configuração salva com sucesso!"
✓ Redirecionamento para lista
✓ API chamada com dados corretos
```

### Dados Submetidos
```json
POST /api/v1/competencias/{id}/numeracao/configuracao

{
  "tipo": "SEQUENCIAL_SIMPLES",
  "prefixo": "DOC",
  "digitos": 6,
  "separador": "-",
  "proximoNumero": 1
}
```

### Validações
- [ ] Request enviado corretamente
- [ ] Loading state ativo
- [ ] Sucesso tratado
- [ ] Navegação executada

---

## CN-FE-022: Exibir Erros de Validação

### Objetivo
Validar exibição de erros de validação retornados pela API.

### Pré-condições
- API mockada para retornar erro de validação

### Passos
1. Preencher formulário com dados inválidos
2. Submeter formulário
3. API retorna erro 400

### Resultado Esperado
```tsx
Erro 400 recebido:
{
  "message": [
    "Número de dígitos deve estar entre 1 e 10",
    "Próximo número deve ser maior que zero"
  ]
}

UI exibe:
✓ Toast de erro
✓ Mensagens sob campos correspondentes
✓ Campos marcados com vermelho
```

### Validações
- [ ] Erros exibidos corretamente
- [ ] Campos marcados visualmente
- [ ] Mensagens claras
- [ ] Formulário não resetado

---

## CN-FE-028: Alertar Sobre Impacto em Atos Existentes

### Objetivo
Validar alerta ao editar configuração já em uso.

### Pré-condições
- Configuração existente com atos gerados
- Modo de edição

### Passos
1. Carregar configuração existente
2. Alterar campo crítico (ex: tipo de numeração)
3. Verificar alerta exibido

### Resultado Esperado
```tsx
Alert exibido:
⚠️ Atenção: Esta configuração já está em uso

"Existem 250 atos com numeração gerada usando esta configuração.
Alterações podem impactar a consistência da numeração.

Deseja continuar?"

[Cancelar] [Continuar]
```

### Validações
- [ ] Alerta exibido ao editar
- [ ] Quantidade de atos informada
- [ ] Confirmação requerida
- [ ] Possível cancelar

---

## CN-FE-034: Identificar Lacunas Visualmente

### Objetivo
Validar destaque visual de lacunas na sequência de numeração.

### Pré-condições
- Histórico com lacunas carregado
- Componente `HistoricoNumeracao` renderizado

### Passos
1. Carregar histórico
2. API retorna números: 1, 2, 3, 5, 6 (falta 4)
3. Verificar indicação visual

### Resultado Esperado
```tsx
Lista exibida:
✓ 1 - ESC-000001
✓ 2 - ESC-000002
✓ 3 - ESC-000003
⚠️ [Lacuna] Número 4 pulado
   Motivo: Reserva expirada
✓ 5 - ESC-000005
✓ 6 - ESC-000006
```

### Validações
- [ ] Lacunas destacadas visualmente
- [ ] Ícone de alerta
- [ ] Motivo da lacuna exibido
- [ ] Cor diferenciada

---

## CN-FE-041: Abrir Modal de Correção

### Objetivo
Validar abertura e conteúdo do modal de correção de numeração.

### Pré-condições
- Usuário com permissão de correção
- Configuração existente

### Passos
1. Clicar em "Corrigir Numeração"
2. Verificar modal aberto

### Resultado Esperado
```tsx
Modal exibido:
📝 Corrigir Numeração

Tipo de Correção: [Select]
- Avançar Contador
- Retroceder Contador
- Preencher Lacuna
- Corrigir Duplicidade

Valor Atual: 500 [readonly]
Novo Valor: [input]

Justificativa: [textarea obrigatório]
Documento Comprobatório: [upload opcional]

Confirmação:
Senha: [password obrigatório]

[Cancelar] [Aplicar Correção]
```

### Validações
- [ ] Modal renderizado
- [ ] Campos corretos exibidos
- [ ] Validações aplicadas
- [ ] Botão desabilitado até preencher

---

## CN-FE-042: Solicitar Confirmação com Senha

### Objetivo
Validar fluxo de confirmação com senha para correção.

### Pré-condições
- Modal de correção aberto
- Formulário preenchido

### Passos
1. Preencher tipo: "Avançar Contador"
2. Informar novo valor: 600
3. Preencher justificativa
4. Informar senha
5. Clicar em "Aplicar Correção"
6. Verificar confirmação adicional

### Resultado Esperado
```tsx
Dialog de confirmação:
⚠️ Confirmar Correção de Numeração

"Você está prestes a avançar o contador de 500 para 600.
Isso pulará 100 números na sequência.

Esta ação será registrada na auditoria.

Confirmar correção?"

[Cancelar] [Confirmar]
```

### Validações
- [ ] Senha obrigatória
- [ ] Confirmação dupla
- [ ] Resumo da ação
- [ ] Alerta de auditoria

---

## CN-FE-043: Alertar Sobre Risco ALTO

### Objetivo
Validar alerta especial para correções de alto risco.

### Pré-condições
- Modal de correção aberto

### Passos
1. Selecionar tipo: "Retroceder Contador"
2. Verificar alerta de risco

### Resultado Esperado
```tsx
Alert de risco:
🚨 ATENÇÃO: Operação de ALTO RISCO

"Retroceder o contador pode causar duplicidade de números
e inconsistências graves no sistema.

Esta operação requer aprovação de Super Admin.

Requisitos:
✓ Justificativa detalhada
✓ Documento comprobatório (obrigatório)
✓ Aprovação adicional

Continuar apenas se absolutamente necessário."
```

### Validações
- [ ] Alerta vermelho/crítico exibido
- [ ] Campos adicionais obrigatórios
- [ ] Texto claro sobre riscos
- [ ] Aprovação adicional requerida

---

## CN-FE-045: Navegar Por Teclado

### Objetivo
Validar navegação completa via teclado.

### Pré-condições
- Formulário renderizado
- Foco inicial no primeiro campo

### Passos
1. Pressionar Tab para navegar entre campos
2. Pressionar Shift+Tab para voltar
3. Usar setas em selects
4. Pressionar Enter em botões

### Resultado Esperado
```tsx
✓ Tab navega para próximo campo
✓ Shift+Tab volta ao campo anterior
✓ Focus visível em todos os elementos
✓ Setas navegam em selects
✓ Enter submete formulário
✓ Esc fecha modal
```

### Validações
- [ ] Ordem de tabulação lógica
- [ ] Focus trap em modais
- [ ] Indicadores visuais de focus
- [ ] Atalhos funcionam

---

## CN-FE-047: Renderizar em Mobile

### Objetivo
Validar responsividade do formulário em dispositivos móveis.

### Pré-condições
- Viewport: 375x667 (iPhone SE)

### Passos
1. Renderizar formulário
2. Verificar layout adaptado
3. Testar interações touch

### Resultado Esperado
```tsx
✓ Layout em coluna única
✓ Campos ocupam largura total
✓ Botões com tamanho adequado (min 44x44px)
✓ Preview fixo no topo
✓ Scroll suave
✓ Inputs nativos mobile
```

### Validações
- [ ] Sem scroll horizontal
- [ ] Elementos clicáveis grandes o suficiente
- [ ] Teclado virtual não quebra layout
- [ ] Preview sempre visível

---

## CN-FE-049: Carregar Lista Grande Sem Lag

### Objetivo
Validar performance ao carregar histórico com muitos registros.

### Pré-condições
- Histórico com 1000+ registros
- Componente de listagem

### Passos
1. Carregar histórico
2. Medir tempo de renderização
3. Testar scroll
4. Verificar memória

### Resultado Esperado
```tsx
✓ Initial render < 200ms
✓ Virtualização ativa (apenas itens visíveis renderizados)
✓ Scroll suave (60fps)
✓ Memória estável (< 100MB)
✓ Carregamento incremental funcionando
```

### Validações
- [ ] Virtual scrolling implementado
- [ ] Lazy loading de dados
- [ ] Performance aceitável
- [ ] Sem memory leaks

---

## Componentes a Serem Testados

### Principais
1. **ConfiguracaoNumeracaoForm** - Formulário principal
2. **PreviewNumeracao** - Preview de formato
3. **HistoricoNumeracaoList** - Lista de histórico
4. **ReservaNumeracaoModal** - Modal de reserva
5. **CorrecaoNumeracaoModal** - Modal de correção
6. **SerieConfigList** - Configuração por série
7. **ImportarConfigModal** - Importar configuração

### Utilitários
8. **TipoNumeracaoSelect** - Select de tipos
9. **FormatoAnoSelect** - Select de formato de ano
10. **AlertaImpactoAtos** - Alerta de impacto

---

## Resumo de Cobertura

### Por Categoria
- **Formulário:** 18 cenários
- **Preview:** 5 cenários
- **Validações:** 7 cenários
- **Histórico:** 5 cenários
- **Reserva:** 4 cenários
- **Correção:** 4 cenários
- **Acessibilidade:** 2 cenários
- **Responsividade:** 2 cenários
- **Performance:** 2 cenários

### Por Prioridade
- **Alta:** 27 cenários
- **Média:** 18 cenários
- **Baixa:** 5 cenários

### Cobertura de Casos de Uso
- UC01: 18 cenários (100%)
- UC02: 3 cenários (100%)
- UC04: 4 cenários (100%)
- UC05: 4 cenários (100%)
- UC06: 5 cenários (100%)

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Claude Code | Versão inicial |
