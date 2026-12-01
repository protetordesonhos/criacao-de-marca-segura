# Caso **fictício**: cafeteria artesanal

> Tudo aqui é inventado para ilustrar o fluxo. Nomes, resultados de busca e números de processo **não existem**. Não é um modelo de resultado: é um modelo de **formato**.

**Caso:** `cliente-000` | **Segmento:** cafeteria e venda de grãos torrados, loja física e online.

## 1. Orquestrador
```
ORQUESTRADOR | caso: cliente-000
TIPO: criação de marca + registro
URGÊNCIA / RISCO: média / dados D3 (briefing) → pasta privada
PRÓXIMO AGENTE: brand-creator
GATES PENDENTES: Cliente, Jurídico, Financeiro
```

## 2. Brand Creator: rodada 1

Candidatos após gates fonético e semântico (de 24 gerados): **ZUMBRIKA**, **TARNOVEX**, **LUMINAPLEX**.
Rodada registrada no acervo de bloqueio **antes** da apresentação.

```
python ferramentas/conferir_nomes.py ZUMBRIKA TARNOVEX NOVOCAFE --acervo ferramentas/nomes_bloqueados.exemplo.csv
```
- ZUMBRIKA e TARNOVEX voltam como `BLOQUEAR_PARA_REVISAO` (já estão no acervo de exemplo), então **não podem ser reapresentados como inéditos**.
- NOVOCAFE não tem alerta, o que **não o aprova**: segue para a colidência.

## 3. Colisões INPI (formato)

```
RELATÓRIO DE COLIDÊNCIA | marca: NOVOCAFE
Consulta: [data/hora] | Fonte: consulta pública INPI | Classes: 30, 35
Anterioridades: PROCESSO-FICTICIO-000 | [titular fictício] | cl. 30 | [situação] | [fonte/data]
Risco: MÉDIO (anterioridade em classe afim)
Não coberto: busca figurativa; classes 43 e afins ainda não pesquisadas
```

## 4. Scorecard (fictício)

| Nome | M | R | F | A | Nota |
|---|---|---|---|---|---|
| NOVOCAFE | 4 | 2 | 4 | 4 | 3,6 |

**R = 2 elimina o nome** (regra do scorecard), apesar da nota final razoável: o sinal é quase descritivo no segmento.

## 5. Decisão

Rodada 2 com nomes mais distintivos; mesmo fluxo; **Gate Cliente** antes de apresentar.

## 6. Especificação (formato)

Classe 35: comércio de café, chás e correlatos; marketing e administração de marca. Classe 30: café e produtos correlatos de mesma natureza. Classe 43: serviços de cafeteria, **se o CNAE sustentar**; caso contrário, informar o risco ao cliente e decidir.

## 7. Registro

O agente deixa o pedido em **rascunho**. Profissional habilitado revisa, paga a guia nova e protocola (**Gates Jurídico e Financeiro**). O agente configura alertas 60/30/10 e acompanha a RPI.

## 8. Antes de publicar este exemplo

`python ferramentas/varredura_privacidade.py .` e `revisor-de-privacidade`.
