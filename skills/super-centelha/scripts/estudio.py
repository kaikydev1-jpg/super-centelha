"""Navega pelas referências de desenvolvimento e revisão sem executar agentes ou exemplos."""
import argparse
import json
from pathlib import Path
from typing import Any

RAIZ = Path(__file__).resolve().parents[1] / "references"
PASTA = RAIZ / "estudio"
ANTIGOS = {"help": "next-step", "settings": "project-settings", "changelog": "write-changelog"}


def carregar(nome: Path) -> dict[str, Any]:
    return json.loads(nome.read_text("utf-8"))


def papeis(termo: str = "") -> str:
    fichas = carregar(RAIZ / "especialistas.json")
    if not termo:
        return "\n".join(f"{k}   {v['papel']}" for k, v in sorted(fichas.items()))
    if termo not in fichas:
        raise ValueError("Especialidade desconhecida. Consulte --papeis.")
    item = fichas[termo]
    return "\n".join((item["papel"], item["pergunta"], item["prova"],
                      "Módulos   " + " · ".join(item["modulos"])))


def consultar(termo: str, trechos: bool = False, revisar: bool = False) -> str:
    itens = carregar(PASTA / "indice.json")
    termo = termo.lstrip("/").lower()
    nome = ANTIGOS.get(termo, termo)
    if not nome:
        grupos: dict[str, list[str]] = {}
        for chave, item in itens.items():
            grupos.setdefault(item["grupo"], []).append(chave)
        return "\n".join(f"{k}   {' · '.join(v)}" for k, v in grupos.items())
    if nome not in itens:
        raise ValueError("Módulo ausente. Rode sem parâmetro para listar os nomes.")
    item = itens[nome]
    path = PASTA / (nome + ".md")
    texto = path.read_text("utf-8")
    titulos = [l for l in texto.splitlines() if l.startswith("## ")]
    parte = texto if trechos else "\n".join([nome, item["grupo"], item["resumo"], str(path), *titulos[:18]])
    if revisar:
        fichas = carregar(RAIZ / "especialistas.json")
        partes = [papeis(k) for k in fichas if nome in fichas[k]["modulos"]]
        if not partes:
            partes = ["Use os critérios de produção e teste da etapa correspondente em references/producao.md."]
        parte += "\n\n" + "\n\n".join(partes)
    return parte


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("nome", nargs="?", default="")
    parser.add_argument("--texto", action="store_true", help="Exibir a referência completa")
    parser.add_argument("--revisar", action="store_true", help="Incluir os critérios das especialidades relacionadas")
    parser.add_argument("--papeis", action="store_true", help="Listar as especialidades ou abrir uma ficha pelo nome")
    args = parser.parse_args()
    try:
        print(papeis(args.nome) if args.papeis else consultar(args.nome, args.texto, args.revisar))
    except (ValueError, OSError) as exc:
        parser.exit(1, str(exc) + "\n")
