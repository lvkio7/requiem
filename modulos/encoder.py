#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Encoder / Decoder - base64, hex, URL e ROT13."""

import base64
import codecs
import urllib.parse
from modulos.cores import R, G, C, W


def run():
    print(C + "Formatos: base64 | hex | url | rot13" + W)
    fmt = input(C + "Formato: " + W).strip().lower()
    modo = input(C + "(e)ncode ou (d)ecode: " + W).strip().lower()
    txt = input(C + "Texto: " + W)
    try:
        if fmt == "base64":
            r = (base64.b64encode(txt.encode()).decode() if modo == "e"
                 else base64.b64decode(txt).decode(errors="ignore"))
        elif fmt == "hex":
            r = (txt.encode().hex() if modo == "e"
                 else bytes.fromhex(txt).decode(errors="ignore"))
        elif fmt == "url":
            r = (urllib.parse.quote(txt) if modo == "e"
                 else urllib.parse.unquote(txt))
        elif fmt == "rot13":
            r = codecs.encode(txt, "rot13")
        else:
            print(R + "[!] Formato invalido." + W)
            return
        print(G + "\n[+] Resultado:\n  " + r + W)
    except Exception as e:
        print(R + f"[!] Erro: {e}" + W)
