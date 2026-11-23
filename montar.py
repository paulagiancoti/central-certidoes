"""Monta o index.html a partir do modelo e dos dados.

Uso (na pasta raiz do repositório):
    python fonte/montar.py

Junta fonte/template.html + fonte/fornecedores.json + fonte/municipios-ibge.json
em um único index.html, que funciona sozinho (online ou baixado no computador).
"""
from pathlib import Path

raiz = Path(__file__).resolve().parent.parent
fonte = raiz / "fonte"

modelo = (fonte / "template.html").read_text(encoding="utf-8")
fornecedores = (fonte / "fornecedores.json").read_text(encoding="utf-8").strip()
municipios = (fonte / "municipios-ibge.json").read_text(encoding="utf-8").strip()

html = modelo.replace("__SUP__", fornecedores).replace("__MUN__", municipios)
(raiz / "index.html").write_text(html, encoding="utf-8")
print("index.html atualizado")
