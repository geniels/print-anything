"""Abre um projeto .3mf já pronto na interface do OrcaSlicer para a auditoria.

Uso: python abrir_no_orca.py Mesa1.3mf
Só abre. Imprimir é sempre o usuário, no botão do Orca, depois de conferir.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from orca_projeto import abrir_no_orca  # noqa: E402

if __name__ == '__main__':
    if len(sys.argv) != 2 or not sys.argv[1].lower().endswith('.3mf') or not os.path.exists(sys.argv[1]):
        sys.exit('uso: python abrir_no_orca.py <projeto existente>.3mf')
    sys.stdout.reconfigure(encoding='utf-8')
    abrir_no_orca(os.path.abspath(sys.argv[1]))
