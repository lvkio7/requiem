#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Web Scanner - status HTTP e checagem de headers de seguranca."""

import urllib.request
from modulos.cores import R, G, C, W


def run():
    url = input(C + "URL (ex: https://exemplo.com): " + W).strip()
    if not url.startswith("http"):
        url = "https://" + url
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "requ1em/1.0"})
        with urllib.request.urlopen(req, timeout=6) as resp:
            print(G + f"\n[+] Status: {resp.status}" + W)
            print(G + "[+] Cabecalhos:" + W)
            for k, v in resp.headers.items():
                print(f"  {k}: {v}")
        faltando = []
        for h in ["Content-Security-Policy", "X-Frame-Options",
                  "Strict-Transport-Security", "X-Content-Type-Options"]:
            if h not in resp.headers:
                faltando.append(h)
        if faltando:
            print(R + "\n[!] Headers de seguranca ausentes:" + W)
            for h in faltando:
                print("  - " + h)
    except Exception as e:
        print(R + f"[!] Erro: {e}" + W)
