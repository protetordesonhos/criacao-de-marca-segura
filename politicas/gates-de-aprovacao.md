# Gates de aprovação

**Princípio:** autonomia para trabalho interno; **controle humano** para tudo com risco externo, jurídico, financeiro ou de dados. Nenhum agente executa ação de gate sem aprovação humana explícita.

| Gate | Obrigatório antes de | Quem aprova |
|---|---|---|
| **Jurídico** | Entregar parecer, notificação ou peça a cliente/terceiro; protocolar qualquer documento no INPI ou em órgão público | Profissional habilitado (advogado ou agente da propriedade industrial) |
| **Cliente** | Enviar mensagem, nomes, kit visual, proposta ou resultado ao cliente em nome da empresa | Responsável pela conta |
| **Financeiro** | Gerar ou pagar guia, cobrar, cancelar, dar desconto | Responsável financeiro |
| **Dados sensíveis** | Usar dados identificáveis de cliente em IA, em exemplo ou em publicação; compartilhar com terceiro | Responsável de privacidade, com base legal/consentimento do titular |
| **Publicação** | Publicar texto, repositório, post, site ou apresentação com a marca da empresa | Responsável pela publicação, após o `revisor-de-privacidade` |
| **Técnico** | Rodar script de alto risco, instalar serviço/daemon, alterar servidor ou arquivos de configuração críticos | Responsável técnico |
| **Comercial** | Enviar proposta com valores, desconto ou promessa | Responsável comercial |

## Gates por agente

| Agente | Gates |
|---|---|
| `brand-creator` | Cliente, Dados sensíveis |
| `colisoes-inpi` | Jurídico (se for parecer) |
| `registro-marcas` | Jurídico, Financeiro |
| `identidade-visual` | Cliente |
| `compliance-monitoramento` | Jurídico, Cliente, Dados sensíveis |
| `revisor-de-privacidade` | Dados sensíveis, Publicação |

## Como registrar a aprovação

- Documento com cabeçalho: `AGUARDANDO GATE [NOME] — [responsável]`.
- Aprovação **por escrito**, com data, no registro do caso (pasta privada).
- Aprovação vale **para aquela ação**; não se estende a outras.
