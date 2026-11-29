#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""IP Lookup - geolocalizacao via API publica (ip-api.com)."""

import socket
import urllib.request
from modulos.cores import R, G, C, W


def run():
    alvo = input(C + "IP ou dominio: " + W).strip()
    try:
        ip = socket.gethostbyname(alvo)
    except socket.gaierror:
        print(R + "[!] Host invalido." + W)
        return

    url = f"http://ip-api.com/line/{ip}?fields=country,regionName,city,isp,org,query"
    try:
        with urllib.request.urlopen(url, timeout=5) as resp:
            dados = resp.read().decode().splitlines()
        campos = ["Pais", "Regiao", "Cidade", "ISP", "Org", "IP"]
        print(G + f"\n[+] Info de {ip}:" + W)
        for nome, valor in zip(campos, dados):
            print(f"  {nome:<8}: {valor}")
    except Exception as e:
        print(R + f"[!] Erro na consulta: {e}" + W)
