#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Port Scanner - testa portas TCP comuns no alvo."""

import socket
from modulos.cores import R, G, Y, C, W


def run():
    alvo = input(C + "Alvo (ex: scanme.nmap.org): " + W).strip()
    try:
        ip = socket.gethostbyname(alvo)
    except socket.gaierror:
        print(R + "[!] Nao consegui resolver o host." + W)
        return

    print(G + f"[+] IP resolvido: {ip}" + W)
    portas = [21, 22, 23, 25, 53, 80, 110, 143, 443, 3306, 3389, 8080]
    print(Y + "[*] Escaneando portas comuns...\n" + W)

    for porta in portas:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)
        if s.connect_ex((ip, porta)) == 0:
            try:
                servico = socket.getservbyport(porta)
            except OSError:
                servico = "desconhecido"
            print(G + f"  [ABERTA] {porta:>5}/tcp  ->  {servico}" + W)
        s.close()
    print(Y + "\n[*] Fim do scan." + W)
