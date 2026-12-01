# Segurança e privacidade — como usar agentes sem expor clientes

Marca é trabalho com **dados de clientes** (identidade do titular, planos de negócio, nomes ainda não depositados). Um nome vazado antes do depósito pode ser registrado por outra pessoa. Por isso o fluxo separa **método (público)** de **dados (privados)**.

## 1. Regra de ouro: duas pastas, dois mundos

```
trabalho/
├─ criacao-de-marca-segura/   ← este repositório (público, sem dados)
└─ clientes-privado/          ← FORA do git público, com acesso restrito
   ├─ cliente-001/
   ├─ cliente-002/
   └─ ...
```

- Use **códigos** (`cliente-001`), nunca o nome do cliente, em nomes de arquivo, commits e issues.
- Cada cliente em sua pasta; dados de um cliente nunca ficam acessíveis na pasta de outro.
- A pasta `clientes-privado/` nunca é um repositório público e nunca é sincronizada com serviços que você não controla.

## 2. Classificação de dados (resumo)

| Nível | O que é | Pode ir a este repositório? | Pode ir a um prompt de IA? |
|---|---|---|---|
| D0 | Público (conteúdo já publicado) | Sim | Sim |
| D1 | Interno, baixo risco (guias, processos genéricos) | Sim, após revisão | Sim |
| D2 | Confidencial (precificação, estratégia, pipeline) | Não | Só com cuidado |
| D3 | Sensível (dados de clientes, contratos, nomes não depositados, provas) | **Nunca** | Só com base legal e consentimento; preferir pseudonimizar |
| D4 | Crítico (senhas, tokens, chaves, acessos) | **Nunca** | **Nunca** |

Detalhes em [`politicas/classificacao-de-dados.md`](politicas/classificacao-de-dados.md).

## 3. Antes de usar IA com dados de um caso

- [ ] Há base legal (LGPD) e, quando for o caso, consentimento do titular?
- [ ] O provedor de IA contratado não treina com seus dados e você leu os termos?
- [ ] Você pseudonimizou (cliente-001, "[MARCA]", "[TITULAR]") sempre que possível?
- [ ] O nome ainda não depositado precisa mesmo ir ao prompt? (Para triagem fonética, use apenas o nome.)
- [ ] O resultado será salvo na pasta privada do cliente, não neste repositório?

## 4. Antes de cada `git push`

1. Rode `python ferramentas/varredura_privacidade.py .` e corrija tudo o que aparecer.
2. Rode um scanner de segredos (ex.: `gitleaks detect`).
3. Leia o `git diff --staged` de ponta a ponta.
4. Confirme que não há: CPF/CNPJ de clientes, e-mails, telefones, números de processo reais, prints, procurações, contratos, faturas, chaves de API.

> **O histórico do Git guarda tudo.** Segredo commitado e depois apagado continua recuperável. Se algo sensível entrar, **não basta apagar o arquivo**: troque a credencial e reescreva o histórico (ou recrie o repositório).

## 5. Exemplos e casos

- Só casos **fictícios** ou irreversivelmente anonimizados (sem como reidentificar por contexto, segmento raro, cidade, datas).
- Nunca publicar nomes de marca de clientes, mesmo "já depositados", sem autorização escrita.
- Não reutilize o conteúdo de rodadas de naming de clientes como "exemplo": esses nomes devem permanecer bloqueados internamente.

## 6. Se algo vazar

1. Troque imediatamente qualquer credencial exposta.
2. Remova o conteúdo e reescreva o histórico.
3. Avise os titulares afetados, conforme a LGPD, e registre o incidente.
4. Para nome não depositado vazado, considere depositar antes de qualquer divulgação.
