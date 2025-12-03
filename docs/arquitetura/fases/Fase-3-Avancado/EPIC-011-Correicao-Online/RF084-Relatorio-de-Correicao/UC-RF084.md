# Casos de Uso - RF084

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF084 - Relatorio de Correicao
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Gerar Relatorio de Correicao | Sistema compila relatorio completo |
| UC02 | Exportar Relatorio | Sistema exporta em PDF/Word |
| UC03 | Visualizar Resumo | Corregedor consulta sumario |
| UC04 | Enviar Relatorio | Sistema envia para cartorio |

---

## UC01 - Gerar Relatorio de Correicao

### Descricao
Sistema compila automaticamente relatorio com todas as anotacoes e estatisticas.

### Atores
- Juiz Corregedor
- Sistema (automatico)

### Pre-condicoes
- Correicao com anotacoes
- Link ainda valido

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Corregedor acessa "Gerar Relatorio" | - |
| 2 | - | Coleta todas as anotacoes |
| 3 | - | Agrega estatisticas |
| 4 | - | Organiza por categoria |
| 5 | - | Gera documento estruturado |
| 6 | - | Exibe preview do relatorio |

### Estrutura do Relatorio

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    RELATORIO DE CORREICAO ORDINARIA                     │
│                                                                         │
│ ═══════════════════════════════════════════════════════════════════════│
│                                                                         │
│ 1. IDENTIFICACAO                                                        │
│ ───────────────────────────────────────────────────────────────────────│
│ Serventia: 1º Tabelionato de Notas de Sao Paulo                        │
│ CNS: 12345-6                                                           │
│ Tabeliao: Dr. Joao da Silva Santos                                     │
│ Endereco: Rua das Flores, 123 - Centro - Sao Paulo/SP                  │
│                                                                         │
│ Periodo da Correicao:                                                   │
│ Inicio: 30/11/2025 08:00                                               │
│ Termino: 30/11/2025 14:30                                              │
│ Duracao: 6 horas e 30 minutos                                          │
│                                                                         │
│ 2. RESUMO ESTATISTICO                                                   │
│ ───────────────────────────────────────────────────────────────────────│
│ Livros inspecionados: 12                                               │
│ Folhas visualizadas: 456                                               │
│ Documentos verificados: 1.234                                          │
│                                                                         │
│ Anotacoes realizadas: 15                                               │
│ • Irregularidades: 3 (1 grave, 2 medias)                              │
│ • Recomendacoes: 5                                                     │
│ • Observacoes: 4                                                       │
│ • Elogios: 2                                                           │
│ • Determinacoes: 1                                                     │
│                                                                         │
│ 3. VERIFICACOES DE CONFORMIDADE                                        │
│ ───────────────────────────────────────────────────────────────────────│
│ ✓ Termos de abertura presentes em todos os livros                     │
│ ✓ Sequencia de folhas sem inconsistencias                             │
│ ✓ Assinaturas digitais ICP-Brasil validas                             │
│ ✓ Integridade dos documentos verificada                               │
│ ⚠ Encontradas 3 pendencias (detalhadas na secao 4)                    │
│                                                                         │
│ 4. IRREGULARIDADES IDENTIFICADAS                                        │
│ ───────────────────────────────────────────────────────────────────────│
│                                                                         │
│ 4.1 Irregularidade Grave                                               │
│ Livro: NOTAS-45 | Folha: 200                                           │
│ Categoria: Assinatura                                                   │
│ Descricao: Ausencia de assinatura do tabeliao no ato de procuracao    │
│ Prazo para regularizacao: Imediato                                     │
│                                                                         │
│ 4.2 Irregularidade Media                                               │
│ Livro: NOTAS-45 | Folha: 123                                           │
│ Categoria: Formatacao                                                   │
│ Descricao: Rubrica do outorgante ausente na via do cartorio           │
│ Prazo para regularizacao: 30 dias                                      │
│                                                                         │
│ [...]                                                                   │
│                                                                         │
│ 5. RECOMENDACOES                                                        │
│ ───────────────────────────────────────────────────────────────────────│
│ 5.1. Implementar checklist de verificacao pre-assinatura              │
│ 5.2. Revisar procedimento de conferencia de documentos                │
│ [...]                                                                   │
│                                                                         │
│ 6. ELOGIOS                                                              │
│ ───────────────────────────────────────────────────────────────────────│
│ 6.1. Excelente organizacao dos livros de Registro Civil               │
│ 6.2. Sistema de digitalizacao bem implementado                        │
│                                                                         │
│ 7. DETERMINACOES                                                        │
│ ───────────────────────────────────────────────────────────────────────│
│ 7.1. Regularizar irregularidade 4.1 em ate 5 dias uteis              │
│                                                                         │
│ 8. CONCLUSAO                                                            │
│ ───────────────────────────────────────────────────────────────────────│
│ A serventia apresenta bom nivel de organizacao e conformidade com     │
│ as normas vigentes. Foram identificadas 3 irregularidades que devem   │
│ ser sanadas nos prazos indicados.                                      │
│                                                                         │
│ ═══════════════════════════════════════════════════════════════════════│
│                                                                         │
│ Relatorio gerado automaticamente pelo Sistema GED Notarial v3.0       │
│ Data de geracao: 30/11/2025 14:45                                      │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Modelo de Dados do Relatorio

```json
{
  "relatorio_id": "uuid",
  "correicao_id": "uuid",
  "link_id": "uuid",
  "serventia": {
    "nome": "1º Tabelionato de Notas de Sao Paulo",
    "cns": "12345-6",
    "tabeliao": "Dr. Joao da Silva Santos"
  },
  "periodo": {
    "inicio": "2025-11-30T08:00:00Z",
    "fim": "2025-11-30T14:30:00Z",
    "duracao_minutos": 390
  },
  "estatisticas": {
    "livros_inspecionados": 12,
    "folhas_visualizadas": 456,
    "documentos_verificados": 1234,
    "anotacoes": {
      "total": 15,
      "irregularidades": 3,
      "recomendacoes": 5,
      "observacoes": 4,
      "elogios": 2,
      "determinacoes": 1
    }
  },
  "anotacoes_detalhadas": [...],
  "conclusao": "...",
  "generated_at": "2025-11-30T14:45:00Z"
}
```

### Pos-condicoes
- Relatorio gerado
- Disponivel para exportacao

### Regras de Negocio Aplicaveis
- RN-084.1: Relatorio estruturado automatico

---

## UC02 - Exportar Relatorio

### Descricao
Sistema exporta relatorio em diferentes formatos.

### Atores
- Juiz Corregedor

### Pre-condicoes
- Relatorio gerado

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Corregedor seleciona formato | - |
| 2 | - | Gera arquivo no formato |
| 3 | - | Disponibiliza para download |
| 4 | Corregedor baixa arquivo | - |

### Formatos de Exportacao

| Formato | Uso | Inclui Imagens |
|---------|-----|----------------|
| PDF | Documento oficial | Sim (thumbnails) |
| DOCX | Edicao | Sim (thumbnails) |
| HTML | Web/Email | Sim |
| JSON | Integracao | Nao (referencias) |

### Interface de Exportacao

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Exportar Relatorio de Correicao                                         │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ Formato de Exportacao:                                                  │
│ [*] PDF (recomendado para documento oficial)                           │
│ [ ] Word (.docx) - permite edicao                                      │
│ [ ] HTML - para envio por email                                        │
│ [ ] JSON - para integracao com sistemas                                │
│                                                                         │
│ Opcoes:                                                                 │
│ [x] Incluir thumbnails das paginas com anotacoes                       │
│ [x] Incluir imagens das areas destacadas                               │
│ [x] Incluir estatisticas detalhadas                                    │
│ [ ] Incluir log completo de navegacao                                  │
│ [x] Adicionar marca d'agua de confidencialidade                        │
│                                                                         │
│ Assinatura Digital:                                                     │
│ [ ] Assinar relatorio digitalmente (ICP-Brasil)                        │
│                                                                         │
│                                          [Cancelar]  [Exportar]        │
└─────────────────────────────────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - PDF Assinado**
- **Condicao:** Corregedor possui certificado
- **Acao:** Sistema assina PDF digitalmente

### Pos-condicoes
- Arquivo exportado

### Regras de Negocio Aplicaveis
- RN-084.2: Multiplos formatos de exportacao

---

## UC03 - Visualizar Resumo

### Descricao
Corregedor consulta sumario rapido da correicao.

### Atores
- Juiz Corregedor

### Pre-condicoes
- Correicao em andamento

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Corregedor acessa resumo | - |
| 2 | - | Calcula estatisticas em tempo real |
| 3 | - | Exibe dashboard resumido |
| 4 | Corregedor analisa dados | - |

### Dashboard de Resumo

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Resumo da Correicao em Andamento                                        │
├─────────────────────────────────────────────────────────────────────────┤
│ Tempo de Sessao: 02:45:30                                              │
│                                                                         │
│ ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐            │
│ │ Livros          │ │ Folhas          │ │ Anotacoes       │            │
│ │     8/12        │ │    234          │ │     12          │            │
│ │ inspecionados   │ │ visualizadas    │ │ criadas         │            │
│ └─────────────────┘ └─────────────────┘ └─────────────────┘            │
│                                                                         │
│ Anotacoes por Tipo:                                                     │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ ● Irregularidades  ████ 3                                           ││
│ │ ● Recomendacoes    ██████████ 5                                     ││
│ │ ● Observacoes      ████████ 4                                       ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ Livros Pendentes:                                                       │
│ NOTAS-42, CIVIL-08, RTD-03, PROTESTO-01                                │
│                                                                         │
│                            [Ver Relatorio Completo]                    │
└─────────────────────────────────────────────────────────────────────────┘
```

### Pos-condicoes
- Resumo visualizado

### Regras de Negocio Aplicaveis
- RN-084.3: Dashboard em tempo real

---

## UC04 - Enviar Relatorio

### Descricao
Sistema envia relatorio finalizado para o cartorio.

### Atores
- Sistema (automatico ou manual)
- Juiz Corregedor

### Pre-condicoes
- Relatorio gerado
- Correicao finalizada

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Corregedor finaliza correicao | - |
| 2 | - | Gera relatorio final |
| 3 | - | Envia notificacao ao cartorio |
| 4 | - | Disponibiliza relatorio no sistema |
| 5 | - | Registra envio no audit log |

### Notificacao ao Cartorio

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Notificacao de Correicao Concluida                                      │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ Prezado(a) Tabeliao(a),                                                │
│                                                                         │
│ Informamos que a correicao ordinaria foi concluida.                    │
│                                                                         │
│ Dados da Correicao:                                                     │
│ • Periodo: 30/11/2025 08:00 a 14:30                                    │
│ • Livros inspecionados: 12                                             │
│ • Anotacoes realizadas: 15                                             │
│ • Irregularidades identificadas: 3                                     │
│                                                                         │
│ O relatorio completo esta disponivel no sistema GED.                   │
│                                                                         │
│ Atenciosamente,                                                         │
│ Sistema GED Notarial                                                    │
│                                                                         │
│ [Acessar Relatorio]                                                     │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Pos-condicoes
- Relatorio enviado
- Cartorio notificado
- Audit log atualizado

### Regras de Negocio Aplicaveis
- RN-084.4: Notificacao automatica ao cartorio

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-084.1 | RF083 | CN01-CN15 |
| UC02 | RN-084.2 | UC01 | CN16-CN25 |
| UC03 | RN-084.3 | RF080 | CN26-CN32 |
| UC04 | RN-084.4 | UC01 | CN33-CN40 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
