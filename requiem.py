#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
requ1em // recon framework
Ponto de entrada: carrega o menu e despacha para cada modulo.

Uso educacional. Rode APENAS contra alvos seus ou com
autorizacao por escrito do dono do sistema.
"""

from modulos.cores import limpar, banner, R, DR, W

# Importa cada modulo do pacote
from modulos import (
    web_scanner, dns_lookup, ip_lookup, subdomain, whois_tool,
    ssl_inspector, port_scanner, hash_toolkit, encoder,
    file_scanner, password_tools, rename,
)

# Mapa: numero -> (nome exibido, funcao run do modulo)
MODULOS = {
    "1": ("Web Scanner", web_scanner.run),
    "2": ("Domain / DNS", dns_lookup.run),
    "3": ("IP Lookup", ip_lookup.run),
    "4": ("Subdomain Finder", subdomain.run),
    "5": ("Whois Lookup", whois_tool.run),
    "6": ("SSL Inspector", ssl_inspector.run),
    "7": ("Port Scanner", port_scanner.run),
    "8": ("Hash Toolkit", hash_toolkit.run),
    "9": ("Encoder / Decoder", encoder.run),
    "10": ("File Scanner", file_scanner.run),
    "11": ("Password Tools", password_tools.run),
    "12": ("Rename", rename.run),
}


def menu():
    while True:
        limpar()
        banner()
        print("Selecione um modulo:\n")

        itens = list(MODULOS.items())
        metade = (len(itens) + 1) // 2
        for i in range(metade):
            ke, (ne, _) = itens[i]
            linha = f"  {R}[{ke:>2}]{W} {ne:<18}"
            if i + metade < len(itens):
                kd, (nd, _) = itens[i + metade]
                linha += f"{R}[{kd:>2}]{W} {nd}"
            print(linha)
        print(f"  {R}[ 0]{W} Sair\n")

        escolha = input(DR + "(root@requ1em)-[~] " + W).strip()
        if escolha == "0":
            print("Saindo...")
            break
        if escolha in MODULOS:
            limpar()
            banner()
            MODULOS[escolha][1]()
            input("\n[Enter para voltar ao menu]")
        else:
            input(R + "Opcao invalida. [Enter]" + W)


def main():
    try:
        menu()
    except KeyboardInterrupt:
        print("\nInterrompido.")


if __name__ == "__main__":
    main()
