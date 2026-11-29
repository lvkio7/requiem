#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SSL Inspector - detalhes do certificado TLS e dias ate expirar."""

import socket
import ssl
from datetime import datetime
from modulos.cores import R, G, C, W


def run():
    host = input(C + "Host (ex: github.com): " + W).strip()
    try:
        ctx = ssl.create_default_context()
        with socket.create_connection((host, 443), timeout=6) as sock:
            with ctx.wrap_socket(sock, server_hostname=host) as ssock:
                cert = ssock.getpeercert()
    except Exception as e:
        print(R + f"[!] Erro ao pegar certificado: {e}" + W)
        return

    def junta(campo):
        return ", ".join(x[0][1] for x in cert.get(campo, []))

    print(G + "\n[+] Certificado de " + host + ":" + W)
    print("  Emitido para : " + junta("subject"))
    print("  Emitido por  : " + junta("issuer"))
    print("  Valido ate   : " + cert.get("notAfter", "?"))
    try:
        venc = datetime.strptime(cert["notAfter"], "%b %d %H:%M:%S %Y %Z")
        dias = (venc - datetime.utcnow()).days
        cor = G if dias > 15 else R
        print(cor + f"  Expira em    : {dias} dia(s)" + W)
    except Exception:
        pass
