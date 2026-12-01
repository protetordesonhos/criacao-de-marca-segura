#!/usr/bin/env python3
"""Varredura de privacidade e segredos ANTES de publicar um repositório.

Procura em arquivos de texto: CPF e CNPJ (com dígito verificador válido),
e-mails, telefones brasileiros, números de processo no padrão CNJ, chaves e
tokens comuns, blocos de chave privada e nomes de arquivo de risco (.env,
.pem, .sqlite ...). Os valores encontrados NUNCA são impressos por inteiro:
mostra-se apenas arquivo, linha, tipo e um trecho mascarado.

Uso:
    python varredura_privacidade.py [PASTA]
    python varredura_privacidade.py . --dominios-permitidos example.com example.org

Saída com código 1 se houver achados (útil em pre-commit/CI).
Não substitui leitura humana nem ferramentas como gitleaks.
"""
import argparse
import os
import re
import sys
from pathlib import Path

IGNORAR_DIRS = {'.git', 'node_modules', '__pycache__', '.venv', '.mypy_cache', '.ruff_cache', '.pytest_cache'}
EXT_TEXTO = {'.md', '.txt', '.py', '.js', '.ts', '.tsx', '.json', '.yaml', '.yml', '.csv', '.html',
             '.css', '.ini', '.cfg', '.toml', '.sh', '.ps1', '.bat', '.xml', '.env', ''}
ARQ_RISCO = re.compile(r'(^\.env(\..*)?$)|(\.(pem|key|pfx|p12|jks|kdbx|sqlite|sqlite3|db)$)|'
                       r'(^(credentials|token|client_secret).*\.json$)|(^id_(rsa|ed25519))', re.I)

RE_CPF = re.compile(r'(?<!\d)(\d{3}\.\d{3}\.\d{3}-\d{2}|\d{11})(?!\d)')
RE_CNPJ = re.compile(r'(?<!\d)(\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}|\d{14})(?!\d)')
RE_EMAIL = re.compile(r'[A-Za-z0-9._%+-]+@([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+)')
RE_FONE = re.compile(r'(?<!\d)(?:\+?55\s?)?\(?\d{2}\)?\s?9?\d{4}[-\s]?\d{4}(?!\d)')
RE_CNJ = re.compile(r'(?<!\d)\d{7}-\d{2}\.\d{4}\.\d\.\d{2}\.\d{4}(?!\d)')
SEGREDOS = [
    ('chave sk-', re.compile(r'sk-[A-Za-z0-9_-]{20,}')),
    ('token GitHub', re.compile(r'gh[pousr]_[A-Za-z0-9]{20,}')),
    ('chave Google', re.compile(r'AIza[0-9A-Za-z_-]{30,}')),
    ('token Slack', re.compile(r'xox[abprs]-[A-Za-z0-9-]{10,}')),
    ('chave AWS', re.compile(r'AKIA[0-9A-Z]{16}')),
    ('chave privada', re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY-----')),
    ('chave=valor', re.compile(r'(?i)(api[_-]?key|secret|token|password|senha|bearer|authorization)["\']?\s*[:=]\s*["\'][A-Za-z0-9_\-./+=]{16,}["\']')),
]


def cpf_valido(n: str) -> bool:
    n = re.sub(r'\D', '', n)
    if len(n) != 11 or len(set(n)) == 1:
        return False
    for t in (9, 10):
        s = sum(int(n[i]) * (t + 1 - i) for i in range(t))
        if (s * 10 % 11) % 10 != int(n[t]):
            return False
    return True


def cnpj_valido(n: str) -> bool:
    n = re.sub(r'\D', '', n)
    if len(n) != 14 or len(set(n)) == 1:
        return False
    def dv(base, pesos):
        s = sum(int(d) * p for d, p in zip(base, pesos))
        r = s % 11
        return '0' if r < 2 else str(11 - r)
    p1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    p2 = [6] + p1
    return n[12] == dv(n[:12], p1) and n[13] == dv(n[:13], p2)


def mascarar(s: str) -> str:
    s = s.strip()
    return (s[:3] + '***') if len(s) > 3 else '***'


def varrer_arquivo(caminho: Path, dominios_ok):
    achados = []
    try:
        texto = caminho.read_text(encoding='utf-8', errors='ignore')
    except OSError:
        return achados
    for n, linha in enumerate(texto.splitlines(), 1):
        for m in RE_CPF.finditer(linha):
            if cpf_valido(m.group(1)):
                achados.append((n, 'CPF válido', mascarar(m.group(1))))
        for m in RE_CNPJ.finditer(linha):
            if cnpj_valido(m.group(1)):
                achados.append((n, 'CNPJ válido', mascarar(m.group(1))))
        for m in RE_EMAIL.finditer(linha):
            if m.group(1).lower() not in dominios_ok:
                achados.append((n, 'e-mail', mascarar(m.group(0))))
        for m in RE_FONE.finditer(linha):
            achados.append((n, 'telefone', mascarar(m.group(0))))
        for m in RE_CNJ.finditer(linha):
            achados.append((n, 'nº de processo (CNJ)', mascarar(m.group(0))))
        for nome, rx in SEGREDOS:
            m = rx.search(linha)
            if m:
                achados.append((n, f'segredo: {nome}', mascarar(m.group(0))))
    return achados


def main():
    ap = argparse.ArgumentParser(description='Varredura de privacidade e segredos antes de publicar.')
    ap.add_argument('pasta', nargs='?', default='.')
    ap.add_argument('--dominios-permitidos', nargs='*', default=['example.com', 'example.org', 'example.net'],
                    help='domínios de e-mail aceitos (exemplos fictícios)')
    a = ap.parse_args()
    raiz = Path(a.pasta).resolve()
    dominios_ok = {d.lower() for d in a.dominios_permitidos}
    total = 0
    for dirpath, dirs, files in os.walk(raiz):
        dirs[:] = [d for d in dirs if d not in IGNORAR_DIRS]
        for nome in files:
            p = Path(dirpath) / nome
            rel = p.relative_to(raiz)
            if ARQ_RISCO.search(nome):
                print(f'[ARQUIVO DE RISCO] {rel}')
                total += 1
                continue
            if p.suffix.lower() not in EXT_TEXTO:
                continue
            if p.resolve() == Path(__file__).resolve():
                continue
            for n, tipo, trecho in varrer_arquivo(p, dominios_ok):
                print(f'[{tipo}] {rel}:{n}  {trecho}')
                total += 1
    print(f'\n{total} achado(s). ' + ('REVISE antes de publicar.' if total else 'Nenhum padrão encontrado (isso não prova que está limpo).'))
    sys.exit(1 if total else 0)


if __name__ == '__main__':
    main()
