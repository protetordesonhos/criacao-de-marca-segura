# Criação de marca com segurança — estrutura de agentes de IA

Uma estrutura aberta de **agentes de IA e método** para criar uma marca no Brasil **sem cair em armadilhas**: nome que já existe, nome que o INPI recusa, especificação mal feita, promessa que ninguém pode cumprir e, principalmente, **vazamento de dados de clientes**.

> Este repositório mostra *como* um fluxo profissional de criação e registro de marca pode ser organizado com agentes. Ele **não contém dados de nenhum cliente** e **não substitui** um advogado ou agente de propriedade industrial. Leia o [AVISO_LEGAL](AVISO_LEGAL.md).

---

## Para quem é

- Estudantes, pesquisadores e profissionais que querem **estudar** como organizar um fluxo de criação e registro de marca com agentes de IA.
- Empreendedores que querem entender as etapas antes de contratar.
- Quem usa Claude Code ou outro assistente de IA e quer aprender com um exemplo estruturado.

> Uso **somente para estudo e fins não comerciais** (veja [Licença](#licença)).

## A ideia central

Uma marca segura passa por **portões (gates)**, nesta ordem. Nenhum nome chega ao cliente sem passar por todos, e nenhuma peça é protocolada sem um humano habilitado.

```mermaid
flowchart TD
    A[Briefing do cliente] --> B[Geração de nomes]
    B --> C[Gate fonético e semântico]
    C --> D[Gate de não reutilização<br/>acervo interno]
    D --> E[Gate de colidência INPI<br/>fonte oficial, nunca simulada]
    E --> F[Gate digital<br/>domínio e redes]
    F --> G[Gate legal<br/>art. 124 da LPI]
    G --> H{{Gate Cliente<br/>aprovação humana}}
    H --> I[Identidade visual]
    I --> J[Especificação estratégica por classes]
    J --> K{{Gate Jurídico<br/>profissional habilitado protocola}}
    K --> L[Monitoramento de prazos e de uso indevido]
```

## O que tem aqui

| Pasta | Conteúdo |
|---|---|
| [`agentes/`](agentes/) | 7 agentes: orquestrador, criador de marca, colidência, registro, identidade visual, monitoramento e revisor de privacidade |
| [`metodo/`](metodo/) | Método de 10 passos, scorecard de nome, não reutilização de nomes, especificação estratégica, naming (mecanismo único e código primal) e checklist pré-registro |
| [`fluxos/`](fluxos/) | O fluxo completo de nova marca, com responsáveis e gates |
| [`politicas/`](politicas/) | Gates de aprovação, classificação de dados e regra anti-alucinação |
| [`templates/`](templates/) | Briefing, relatório de nomes, relatório de colidência e especificação por classes |
| [`ferramentas/`](ferramentas/) | `conferir_nomes.py` (triagem fonética de nomes) e `varredura_privacidade.py` (procura dados pessoais e segredos antes de você publicar algo) |
| [`exemplos/`](exemplos/) | Caminhada completa com um caso **fictício** |

## Como usar com Claude Code

1. Copie `agentes/` para `.claude/agents/` do seu projeto (ou aponte seu assistente para a pasta).
2. Mantenha os dados reais de clientes **fora deste repositório**, em uma pasta privada (veja [SEGURANCA_E_PRIVACIDADE](SEGURANCA_E_PRIVACIDADE.md)).
3. Comece pelo orquestrador: peça "criar marca para [segmento]" e siga os gates.
4. Antes de qualquer `git push`, rode `python ferramentas/varredura_privacidade.py .`.

## Princípios que o fluxo impõe

1. **Nunca prometer registro nem prazo.** O INPI decide.
2. **Nunca inventar anterioridade nem "disponibilidade".** Sem consulta real, a resposta é `[VERIFICAR]`.
3. **Agente rascunha; humano habilitado protocola e assina.**
4. **Dado de cliente não entra em prompt, log nem repositório** sem base legal e consentimento (LGPD).
5. **Especificação alinhada à atividade real** (LPI, art. 128, § 1º), com comprovantes guardados.
6. **Registrar antes de apresentar:** todo nome sugerido entra no acervo de bloqueio, para nunca ser reciclado em outro projeto.

## Limites

- Direito e normas mudam. Todo dado normativo aqui está marcado para conferência na fonte oficial (INPI, Planalto).
- A triagem fonética é um filtro auxiliar: **ausência de alerta não aprova um nome**.
- Nomes de exemplo são fictícios; se coincidirem com marcas reais, é coincidência.

## Licença

**Autoria:** Aguinaldo Dalberto, 2026.

Todo o conteúdo (método, agentes, textos e código) está sob [CC BY-NC 4.0](LICENSE): **uso para estudo e fins não comerciais**, com atribuição ao autor. Vender, cobrar por curso, consultoria ou serviço baseado neste material, ou incorporá-lo a produto pago, **exige licença comercial por escrito do autor**.

**Licença comercial e contato:** protecaodigitalpppi@gmail.com

## Contribuições

Sugestões são bem-vindas via issues e pull requests. **Nunca** envie dados de clientes, prints de processos, números de processo reais ou credenciais, nem em exemplos.
