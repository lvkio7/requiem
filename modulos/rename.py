#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rename - renomeia arquivos de uma pasta em lote."""

import os
from modulos.cores import R, G, C, W


def run():
    pasta = input(C + "Pasta: " + W).strip() or "."
    prefixo = input(C + "Prefixo novo: " + W).strip() or "file"
    if not os.path.isdir(pasta):
        print(R + "[!] Pasta nao existe." + W)
        return
    for i, nome in enumerate(sorted(os.listdir(pasta)), 1):
        caminho = os.path.join(pasta, nome)
        if os.path.isfile(caminho):
            ext = os.path.splitext(nome)[1]
            novo = os.path.join(pasta, f"{prefixo}_{i}{ext}")
            os.rename(caminho, novo)
            print(G + f"  {nome} -> {os.path.basename(novo)}" + W)
