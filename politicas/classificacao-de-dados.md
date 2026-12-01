# Classificação de dados (D0 a D4)

| Nível | Nome | Exemplos | Regra |
|---|---|---|---|
| **D0** | Público | Conteúdo já publicado, material de marketing aprovado | Pode ser divulgado |
| **D1** | Interno | Guias e processos genéricos, estrutura organizacional | Pode ir a repositório após revisão |
| **D2** | Confidencial | Precificação, pipeline comercial, estratégia, metodologias ainda não abertas | Não compartilhar externamente sem aprovação; não usar em exemplos públicos |
| **D3** | Sensível | Dados de clientes (nome, CPF/CNPJ, contato), contratos, nomes de marca **ainda não depositados**, provas, peças, cobranças, dados de RH | Isolamento por cliente; **Gate Dados Sensíveis** para IA ou publicação; nunca em repositório público |
| **D4** | Crítico | Senhas, tokens, chaves de API, certificados, acessos, dados bancários, configurações de servidor | **Nunca** em prompt, log, repositório ou mensagem; guardar em cofre/`.env` fora do projeto |

## Regras absolutas para D4
- Nunca colocar D4 em prompt de IA.
- Nunca gravar D4 em arquivo sem criptografia ou em log.
- D4 exposto: **trocar a credencial imediatamente** e registrar o incidente.

## Regras para D3
- Uma pasta por cliente; nada de um cliente acessível na pasta de outro.
- Use códigos (`cliente-001`) em nomes de arquivo, commits e issues.
- Pseudonimize antes de usar IA: `[TITULAR]`, `[MARCA]`, `[CIDADE]`.
- Registre base legal (LGPD) e, quando necessário, consentimento.

## Onde fica cada coisa

| Nível | Local sugerido |
|---|---|
| D0/D1 | Este repositório, site |
| D2 | Pasta interna da empresa, acesso restrito |
| D3 | `clientes-privado/cliente-NNN/` (fora do git público) |
| D4 | Cofre de senhas ou `.env` fora do projeto |
