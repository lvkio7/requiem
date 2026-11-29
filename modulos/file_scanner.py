#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""File Scanner - hash, tamanho e entropia de Shannon de um arquivo."""

import hashlib
import math
import os
from modulos.cores import R, G, C, W


def run():
    caminho = input(C + "Caminho do arquivo: " + W).strip()
    if not os.path.isfile(caminho):
        print(R + "[!] Arquivo nao encontrado." + W)
        return
    with open(caminho, "rb") as f:
        dados = f.read()

    print(G + "\n[+] Arquivo: " + os.path.basename(caminho) + W)
    print(f"  Tamanho : {len(dados)} bytes")
    print(f"  MD5     : {hashlib.md5(dados).hexdigest()}")
    print(f"  SHA256  : {hashlib.sha256(dados).hexdigest()}")

    # Entropia de Shannon (0 a 8). Alto = possivel pack/cripto.
    if dados:
        freq = [dados.count(b) for b in range(256)]
        ent = -sum((c / len(dados)) * math.log2(c / len(dados))
                   for c in freq if c)
        print(f"  Entropia: {ent:.2f} / 8.00")
        if ent > 7.2:
            print(R + "  [!] Entropia alta: pode estar comprimido/cifrado." + W)
