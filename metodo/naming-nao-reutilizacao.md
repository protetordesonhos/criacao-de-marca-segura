# Regra de não reutilização global de nomes

**Problema:** quem cria muitas marcas acaba, sem querer, oferecendo o mesmo nome (ou um parecido) a clientes diferentes, ou reapresentando um nome que outro cliente já recusou. Isso gera conflito, perda de confiança e risco jurídico.

**Solução:** um **acervo interno de bloqueio**, alimentado antes de cada apresentação.

## Regras

1. **Antes de sugerir,** consulte o acervo de bloqueio (lista de nomes já criados, propostos, apresentados, recusados, aprovados ou reservados, de **todos** os projetos).
2. **Nome no acervo = bloqueado** para nova sugestão. Reabrir só se o usuário pedir expressamente para retomar *aquele* nome.
3. **Compare variações:** com e sem acento, espaços, hífens, consoantes dobradas, pronúncias plausíveis de compostos em inglês. Mudar uma letra ou acrescentar um termo fraco **não libera** o nome.
4. Use a ferramenta [`conferir_nomes.py`](../ferramentas/conferir_nomes.py) como **filtro conservador**: cada aproximação exige revisão humana de som, escrita, tonicidade, ritmo e significado. **Ausência de alerta não aprova um nome.**
5. **Registre os nomes finais da rodada antes de apresentá-los**, com projeto (código), data, fonte e status. Assim passam a bloquear sugestões futuras.
6. **Rastreabilidade:** ocorrência no acervo não prova titularidade nem recusa. Pode ser concorrente ou exemplo. Por prudência, evite reapresentar como inédito.
7. **Separe exclusão interna de pesquisa externa.** INPI, domínio, redes e uso comercial continuam necessários. Não prometa registrabilidade nem disponibilidade.
8. **Informe lacunas:** OCR falho, imagens sem leitura, áudio e vídeo sem transcrição, arquivos inacessíveis. Não declare cobertura integral se ela não existe.
9. Não renomeie pastas nem altere documentos originais para executar a conferência.

## Privacidade do acervo

O acervo **contém nomes de clientes não depositados** (D3). Ele fica na **pasta privada**, nunca no repositório público. O arquivo `nomes_bloqueados.csv` está no `.gitignore`; só o `nomes_bloqueados.exemplo.csv` (fictício) é versionado.

## Formato do acervo (CSV)

```
nome,projeto,data,status,fonte
EXEMPLONOME,cliente-000,2026-01-01,apresentado,rodada-1
```

`status`: `apresentado`, `recusado`, `aprovado`, `reservado`, `depositado`.
