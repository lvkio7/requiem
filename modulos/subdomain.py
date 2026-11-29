#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Subdomain Finder - testa subdominios comuns por resolucao DNS."""

import socket
from modulos.cores import G, Y, C, W


def run():
    dominio = input(C + "Dominio base (ex: example.com): " + W).strip()
    palavras = ["www", "mail", "ftp", "api", "dev", "test", "admin",
                "portal", "blog", "shop", "app", "vpn", "ns1", "ns2",
                "webmail", "smtp", "cpanel", "m", "staging"]
    print(Y + "[*] Testando subdominios...\n" + W)
    achados = 0
    for p in palavras:
        host = f"{p}.{dominio}"
        try:
            ip = socket.gethostbyname(host)
            print(G + f"  [+] {host:<30} -> {ip}" + W)
            achados += 1
        except socket.gaierror:
            pass
    print(Y + f"\n[*] {achados} subdominio(s) encontrado(s)." + W)
