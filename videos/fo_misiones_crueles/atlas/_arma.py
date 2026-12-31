# -*- coding: utf-8 -*-
"""junta las partes en tomas.py (solo mientras se escribe)"""
import os; os.chdir(os.path.dirname(os.path.abspath(__file__)))
open("tomas.py","w",encoding="utf-8").write("".join(open(f,encoding="utf-8").read() for f in filter(os.path.exists, ("_cab.txt","_base.txt","_ayuda.txt","_t1.txt","_t2.txt","_t3.txt","_t4.txt","_t5.txt","_t6.txt","_cola.txt"))))
