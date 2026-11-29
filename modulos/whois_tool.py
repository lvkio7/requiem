#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Whois Lookup - consulta dados de registro via protocolo WHOIS (porta 43)."""

import socket
from modulos.cores import R, G, C, W


def _consulta(servidor, pergunta):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(8)
    s.connect((servidor, 43))
    s.send((pergunta + "\r\n").encode())
    resp = b""
    while True:
        dado = s.recv(4096)
        if not dado:
            break
        resp += dado
    s.close()
    return resp.decode(errors="ignore")


def run():
    dominio = input(C + "Dominio (ex: google.com): " + W).strip()
    try:
        # 1o passo: pergunta pra IANA qual servidor responde esse TLD
        base = _consulta("whois.iana.org", dominio)
        servidor = None
        for linha in base.splitlines():
            if linha.lower().startswith("refer:"):
                servidor = linha.split(":", 1)[1].strip()
        # 2o passo: consulta o servidor certo
        dados = _consulta(servidor, dominio) if servidor else base
    except Exception as e:
        print(R + f"[!] Erro no whois: {e}" + W)
        return

    print(G + "\n[+] Dados principais:" + W)
    chaves = ("domain name", "registrar", "creation", "expir",
              "updated", "name server", "status")
    for linha in dados.splitlines():
        if linha.strip() and linha.lower().strip().startswith(chaves):
            print("  " + linha.strip())
