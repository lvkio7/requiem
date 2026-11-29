#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Password Tools - gera senha forte e mede a forca de uma senha."""

import secrets
import string
from modulos.cores import R, G, Y, C, W


def run():
    print(C + "1) Gerar senha forte" + W)
    print(C + "2) Medir forca de uma senha" + W)
    op = input(C + "Opcao: " + W).strip()

    if op == "1":
        tam = input(C + "Tamanho (padrao 16): " + W).strip()
        tam = int(tam) if tam.isdigit() else 16
        alfabeto = string.ascii_letters + string.digits + "!@#$%&*?-_"
        senha = "".join(secrets.choice(alfabeto) for _ in range(tam))
        print(G + "\n[+] Senha: " + senha + W)
    elif op == "2":
        s = input(C + "Senha: " + W)
        pontos = 0
        if len(s) >= 8:
            pontos += 1
        if len(s) >= 12:
            pontos += 1
        if any(c.islower() for c in s) and any(c.isupper() for c in s):
            pontos += 1
        if any(c.isdigit() for c in s):
            pontos += 1
        if any(c in "!@#$%&*?-_" for c in s):
            pontos += 1
        nivel = ["Muito fraca", "Fraca", "Media", "Boa", "Forte", "Muito forte"]
        cor = R if pontos <= 2 else (Y if pontos <= 3 else G)
        print(cor + f"\n[+] Forca: {nivel[pontos]} ({pontos}/5)" + W)
    else:
        print(R + "[!] Opcao invalida." + W)
