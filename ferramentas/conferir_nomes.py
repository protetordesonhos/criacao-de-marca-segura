#!/usr/bin/env python3
"""Triagem interna de não reutilização de nomes de marca.

Compara nomes candidatos com um acervo local de bloqueio (CSV) usando
semelhança de escrita e de som (chave fonética aproximada do português,
com ajuste para pronúncia de termos comuns em inglês).

AVISO: é um filtro auxiliar e conservador. NÃO é busca no INPI, NÃO avalia
registrabilidade e a ausência de alerta NÃO aprova um nome. Toda aproximação
exige revisão humana de som, escrita, tonicidade, ritmo e significado.

Uso:
    python conferir_nomes.py NOME1 "NOME 2" --acervo nomes_bloqueados.csv
    python conferir_nomes.py NOME1 --acervo acervo.csv --output resultado.json

CSV do acervo (UTF-8): nome,projeto,data,status,fonte
Somente biblioteca padrão do Python.
"""
import argparse
import csv
import difflib
import json
import re
import sys
import unicodedata
from pathlib import Path

LIMIAR_PROXIMO = 0.68
LIMIAR_BLOQUEIO = 0.80

# Pronúncia aproximada (em grafia "à brasileira") de termos comuns em inglês.
EN = {
    'DAILY': 'DEILI', 'EASE': 'IZ', 'WISE': 'UAIZ', 'CROSS': 'KROS',
    'LOW': 'LOU', 'KIND': 'KAIND', 'CARE': 'KER', 'LIFE': 'LAIF',
    'LIVE': 'LIV', 'TRUE': 'TRU', 'MOVE': 'MUV', 'WELL': 'UEL',
    'GOOD': 'GUD', 'READY': 'REDI', 'FLOW': 'FLOU', 'DAY': 'DEI',
    'GO': 'GOU', 'CRAFT': 'KRAFT', 'PILOT': 'PAILOT', 'LIFT': 'LIFT',
}


def sem_acentos(s: str) -> str:
    s = s.upper().replace('Ç', 'S')
    return ''.join(c for c in unicodedata.normalize('NFKD', s) if not unicodedata.combining(c))


def canon(s: str) -> str:
    """Maiúsculas, sem acento, só letras e números."""
    return re.sub('[^A-Z0-9]', '', sem_acentos(s))


def fonetica(s: str, ingles: bool = False) -> str:
    """Chave fonética aproximada (conservadora) para o português."""
    s = canon(s)
    if ingles:
        for a, b in EN.items():
            s = s.replace(a, b)
    regras = [
        ('PH', 'F'), ('TH', 'T'), ('CH', 'X'), ('SH', 'X'), ('NH', 'N'), ('LH', 'L'),
        ('QU', 'K'), ('GUE', 'GE'), ('GUI', 'GI'), ('CE', 'SE'), ('CI', 'SI'),
        ('GE', 'JE'), ('GI', 'JI'), ('SS', 'S'), ('SC', 'S'), ('XC', 'S'),
        ('W', 'U'), ('Y', 'I'), ('Z', 'S'), ('C', 'K'), ('H', ''),
    ]
    for a, b in regras:
        s = s.replace(a, b)
    s = re.sub(r'(.)\1+', r'\1', s)          # letras dobradas
    s = re.sub(r'[MN]$', 'N', s)              # nasal final
    s = re.sub(r'[OU]$', 'U', s)              # vogal final átona
    return s


def esqueleto(fon: str) -> str:
    """Só consoantes: pega nomes que mudam apenas vogais."""
    return re.sub(r'[AEIOU]', '', fon)


def razao(a: str, b: str) -> float:
    return difflib.SequenceMatcher(None, a, b).ratio()


def carregar_acervo(caminho: Path):
    if not caminho.exists():
        sys.exit(f'Acervo não encontrado: {caminho}')
    with caminho.open(encoding='utf-8-sig', newline='') as f:
        return [r for r in csv.DictReader(f) if (r.get('nome') or '').strip()]


def conferir(nomes, acervo):
    base = []
    for r in acervo:
        ca = canon(r['nome'])
        base.append((r, ca, fonetica(ca), fonetica(ca, True)))
    resultados = []
    for nome in nomes:
        ca, pa, pe = canon(nome), fonetica(nome), fonetica(nome, True)
        exatos, proximos = [], []
        for r, cb, pb, pbe in base:
            if ca == cb:
                exatos.append(r)
                continue
            score = max(razao(ca, cb), razao(pa, pb), razao(pe, pbe))
            igual = pa == pb or pe == pbe or (len(pa) > 4 and esqueleto(pa) == esqueleto(pb))
            if score >= LIMIAR_PROXIMO or igual:
                proximos.append({
                    'nome': r['nome'], 'projeto': r.get('projeto', ''),
                    'status': r.get('status', ''), 'similaridade': round(score, 3),
                    'chave_fonetica_igual': igual,
                })
        proximos.sort(key=lambda x: (x['chave_fonetica_igual'], x['similaridade']), reverse=True)
        bloquear = bool(exatos) or any(
            p['chave_fonetica_igual'] or p['similaridade'] >= LIMIAR_BLOQUEIO for p in proximos)
        resultados.append({
            'candidato': nome,
            'ocorrencias_exatas': [{'nome': r['nome'], 'projeto': r.get('projeto', ''),
                                    'status': r.get('status', '')} for r in exatos],
            'proximos': proximos[:15],
            'status': 'BLOQUEAR_PARA_REVISAO' if bloquear else 'REVISAR_MANUALMENTE',
            'aviso': 'Triagem interna. Não é busca no INPI nem aprovação do nome.',
        })
    return {'itens_no_acervo': len(acervo), 'resultados': resultados}


def main():
    ap = argparse.ArgumentParser(description='Triagem de não reutilização de nomes (apoio).')
    ap.add_argument('nomes', nargs='+', help='nomes candidatos')
    ap.add_argument('--acervo', default='nomes_bloqueados.csv', help='CSV do acervo de bloqueio')
    ap.add_argument('--output', help='arquivo JSON de saída (padrão: imprime)')
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    saida = conferir(a.nomes, carregar_acervo(Path(a.acervo)))
    texto = json.dumps(saida, ensure_ascii=False, indent=2)
    if a.output:
        Path(a.output).write_text(texto, encoding='utf-8')
    else:
        print(texto)


if __name__ == '__main__':
    main()
