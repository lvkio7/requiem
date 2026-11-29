#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Domain / DNS - registros A e PTR reverso."""

import socket
from modulos.cores import R, G, C, W


def run():
    dominio = input(C + "Dominio (ex: google.com): " + W).strip()
    try:
        print(G + "\n[+] Registros A:" + W)
        for info in socket.getaddrinfo(dominio, None, socket.AF_INET):
            print("  " + info[4][0])
    except socket.gaierror:
        print(R + "[!] Nao resolveu." + W)
        return
    try:
        print(G + "\n[+] Hostname reverso do 1o IP:" + W)
        ip = socket.gethostbyname(dominio)
        print("  " + socket.gethostbyaddr(ip)[0])
    except Exception:
        print("  (sem PTR)")
