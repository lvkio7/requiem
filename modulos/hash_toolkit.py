#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Hash Toolkit - gera hashes de texto e identifica o tipo pelo tamanho."""

import hashlib
from modulos.cores import R, G, C, W


def run():
    print(C + "1) Gerar hash de um texto" + W)
    print(C + "2) Identificar tipo de um hash" + W)
    op = input(C + "Opcao: " + W).strip()

    if op == "1":
        texto = input(C + "Texto: " + W).encode()
        print(G + "\n[+] Hashes:" + W)
        for algo in ("md5", "sha1", "sha256", "sha512"):
            h = hashlib.new(algo, texto).hexdigest()
            print(f"  {algo.upper():<7}: {h}")
    elif op == "2":
        h = input(C + "Hash: " + W).strip()
        tipos = {32: "MD5", 40: "SHA1", 64: "SHA256", 128: "SHA512"}
        tipo = tipos.get(len(h), "desconhecido")
        print(G + f"\n[+] {len(h)} caracteres -> provavelmente {tipo}" + W)
    else:
        print(R + "[!] Opcao invalida." + W)
