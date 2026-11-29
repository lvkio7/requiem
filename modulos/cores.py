#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cores ANSI, banner e utilitarios compartilhados."""

import os
import sys


def _compat_windows():
    """Ativa cores ANSI e UTF-8 no Windows (cmd antigo nao faz sozinho)."""
    if os.name != "nt":
        return
    # 1) Liga o processamento de cores ANSI no console do Windows 10+
    try:
        import ctypes
        k = ctypes.windll.kernel32
        k.SetConsoleMode(k.GetStdHandle(-11), 7)
    except Exception:
        pass
    # 2) Forca a saida em UTF-8 para o banner em blocos aparecer certo
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass


_compat_windows()

# ----- Cores no terminal (ANSI) -----
R = "\033[91m"          # vermelho
G = "\033[92m"          # verde
Y = "\033[93m"          # amarelo
C = "\033[96m"          # ciano
P = "\033[95m"          # magenta/roxo
GR = "\033[90m"         # cinza escuro
DR = "\033[38;5;131m"   # vermelho fosco (prompt)
W = "\033[0m"           # reset
BOLD = "\033[1m"


def limpar():
    """Limpa a tela (Windows ou Unix)."""
    os.system("cls" if os.name == "nt" else "clear")


def banner():
    print(R + BOLD + r"""
 ██████╗ ███████╗ ██████╗ ██╗   ██╗ ██╗███████╗███╗   ███╗
 ██╔══██╗██╔════╝██╔═══██╗██║   ██║ ██║██╔════╝████╗ ████║
 ██████╔╝█████╗  ██║   ██║██║   ██║ ██║█████╗  ██╔████╔██║
 ██╔══██╗██╔══╝  ██║▄▄ ██║██║   ██║ ██║██╔══╝  ██║╚██╔╝██║
 ██║  ██║███████╗╚██████╔╝╚██████╔╝ ██║███████╗██║ ╚═╝ ██║
 ╚═╝  ╚═╝╚══════╝ ╚══▀▀═╝  ╚═════╝  ╚═╝╚══════╝╚═╝     ╚═╝
""" + W)
    print(GR + "  " + "-" * 58 + W)
    print(GR + "  > " + R + "there's a message in every silence" + W)
    print(GR + "  > recon framework // use com autorizacao  ·  " + R + "by lvkio" + W + "\n")
