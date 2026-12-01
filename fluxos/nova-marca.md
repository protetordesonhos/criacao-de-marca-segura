# Fluxo: criação e registro de nova marca

**Gatilho:** um cliente pede para criar e/ou registrar uma marca.

```mermaid
sequenceDiagram
    participant C as Cliente
    participant O as Orquestrador
    participant B as brand-creator
    participant I as colisoes-inpi
    participant V as identidade-visual
    participant R as registro-marcas
    participant H as Profissional habilitado
    C->>O: Pedido + dados do caso (código cliente-NNN)
    O->>B: Briefing e rodada de nomes
    B->>B: Gates 5-6 (fonético, semântico) e não reutilização
    B->>I: Candidatos
    I-->>B: Relatório de colidência (fonte e data)
    B->>C: Nomes aprovados nos gates (Gate Cliente)
    C-->>B: Aprovação por escrito
    B->>V: Nome aprovado
    V->>C: Kit visual (Gate Cliente)
    O->>R: Nome + classes + titular
    R->>H: Especificação e pedido em rascunho
    H->>H: Revisa, paga a guia e protocola (Gate Jurídico e Financeiro)
    R->>R: Monitora prazos 60/30/10
    R->>O: Status com fonte
```

## Etapas

| # | Etapa | Responsável | Entrada | Saída | Gate |
|---|---|---|---|---|---|
| 1 | Triagem | Orquestrador | Pedido | Classificação, caso `cliente-NNN` | — |
| 2 | Briefing e nomes | `brand-creator` | [Briefing](../templates/briefing-de-marca.md) | Lista filtrada e rodada registrada no acervo | — |
| 3 | Colidência | `colisoes-inpi` | Candidatos, classes | [Relatório de colisão](../templates/relatorio-de-colisao.md) | Jurídico (se entregue como parecer) |
| 4 | Apresentação | `brand-creator` | Nomes aprovados nos gates | [Relatório de nomes](../templates/relatorio-de-nomes.md) | **Cliente** |
| 5 | Identidade visual | `identidade-visual` | Nome aprovado | Kit visual | **Cliente** |
| 6 | Especificação | `registro-marcas` | Atividade e CNAE do titular | [Especificação por classes](../templates/especificacao-por-classes.md) | Revisão humana |
| 7 | Pedido | Profissional habilitado | Rascunho no sistema | Protocolo | **Jurídico + Financeiro** |
| 8 | Acompanhamento | `registro-marcas` | Número do processo | Alertas e status com fonte | — |
| 9 | Monitoramento | `compliance-monitoramento` | Registro | Relatório de uso e infração | **Jurídico** para qualquer ação |

## Prazos

Defina **SLAs internos** (briefing, colidência, entrega visual). **Não prometa prazo de decisão do INPI**: ele varia e não é controlado por você. Informe ao cliente apenas que há exame, possibilidade de exigências e de oposição.

## Revisão de privacidade

Todo material que **sair** do ambiente privado (exemplo, post, repositório, apresentação) passa antes pelo [`revisor-de-privacidade`](../agentes/revisor-de-privacidade.md).
