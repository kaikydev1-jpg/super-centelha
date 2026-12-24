"""Verifica a ficha de decisões e os caminhos de evidência de um jogo. Não executa o jogo."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

REF = Path(__file__).resolve().parents[1] / "references"
MODOS = {"guiado", "surpresa", "direto", "sem_interlocutor", "continuação", "definido"}


def texto(v: Any) -> bool:
    return isinstance(v, str) and bool(v.strip())


def lista(item: Any) -> list[Any]:
    return item if isinstance(item, list) else []


def campos(item: Any, nomes: tuple[str, ...]) -> bool:
    return isinstance(item, dict) and all(texto(item.get(k)) for k in nomes)


def local(raiz: Path, nome: Any) -> bool:
    if not texto(nome) or Path(nome).is_absolute():
        return False
    arq = (raiz / nome).resolve()
    return arq.is_relative_to(raiz) and arq.is_file() and arq.stat().st_size > 0


def revisar(d: dict[str, Any], raiz: Path, entrega: bool = False) -> list[str]:
    erros: list[str] = []
    raiz = raiz.resolve()
    modo = d.get("modo")
    if not texto(modo) or modo not in MODOS:
        erros.append("Indique o modo de trabalho.")
    if not campos(d, ("assinatura", "objetivo", "conceito")):
        erros.append("Falta assinatura, objetivo ou conceito.")
    rs = lista(d.get("rodadas"))
    if modo == "guiado" and not rs:
        erros.append("Modo guiado sem perguntas e respostas registradas.")
    if modo != "guiado" and not texto(d.get("motivo")):
        erros.append("Documente o motivo do modo escolhido.")
    if len(rs) > 2:
        erros.append("A entrevista passou de duas rodadas.")
    vistos: set[str] = set()
    for i, r in enumerate(rs, 1):
        if not 1 <= len(lista(r)) <= 4:
            erros.append(f"Rodada {i} deve ter de uma a quatro perguntas.")
        for item in lista(r):
            if not campos(item, ("pergunta", "resposta")):
                erros.append(f"Pergunta ou resposta ausente na rodada {i}.")
                continue
            chave = " ".join(item["pergunta"].casefold().split())
            if chave in vistos:
                erros.append(f"Pergunta repetida na rodada {i}.")
            vistos.add(chave)
    if not campos(d.get("identidade"), ("forma", "efeito", "interface")):
        erros.append("Defina forma, efeito e material da interface.")
    if (modo == "surpresa" or d.get("delegados")) and not texto(d.get("tratamento")):
        erros.append("Indique como respeitar as decisões delegadas sem revelar a surpresa.")
    if not entrega:
        return erros
    modulos = json.loads((REF / "estudio" / "indice.json").read_text("utf-8"))
    acoes = lista(d.get("aplicacoes"))
    if not acoes:
        erros.append("Falta ligar um módulo do estúdio a uma decisão.")
    for item in acoes:
        if not campos(item, ("modulo", "decisao", "prova")) or item["modulo"] not in modulos:
            erros.append("Aplicação incompleta ou nome de módulo inválido.")
        elif not local(raiz, item["prova"]):
            erros.append(f"Evidência ausente ou externa ao projeto para {item['modulo']}.")
    vinculos: set[tuple[str, ...]] = set()
    for controle in lista(d.get("controles")):
        if not campos(controle, ("acao", "dispositivo", "contexto", "entrada")):
            erros.append("Vínculo de controle incompleto.")
            continue
        chave_c = tuple(str(controle[x]).strip().casefold() for x in ("dispositivo", "contexto", "entrada"))
        if chave_c in vinculos:
            erros.append("Entrada repetida no mesmo contexto " + " / ".join(chave_c))
        vinculos.add(chave_c)
    if not vinculos:
        erros.append("Falta o mapa de ações.")
    exigidos = lista(d.get("criterios"))
    if not exigidos or not all(texto(x) for x in exigidos):
        erros.append("Declare os critérios combinados antes de avaliar a entrega.")
    cobertos: set[str] = set()
    for t in lista(d.get("testes")):
        if not campos(t, ("criterio", "esperado", "observado", "estado")):
            erros.append("Teste sem critério, expectativa, observação ou estado.")
            continue
        c = t["criterio"]
        if c in cobertos:
            erros.append("Critério duplicado no resultado final " + c)
        cobertos.add(c)
        if t["estado"] != "passou":
            erros.append(f"{c} pendente ou reprovado ({t['estado']}).")
        if not local(raiz, t.get("prova")):
            erros.append(f"Prova ausente ou externa ao projeto para {c}.")
    erros.extend("Critério sem teste " + str(c) for c in exigidos if texto(c) and c not in cobertos)
    return erros


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("ficha", type=Path)
    p.add_argument("--entrega", action="store_true", help="Conferir controles, módulos e evidências da entrega")
    op = p.parse_args()
    try:
        dados = json.loads(op.ficha.read_text("utf-8-sig"))
        if not isinstance(dados, dict):
            raise ValueError("A ficha precisa ser um objeto JSON.")
        falhas = revisar(dados, op.ficha.resolve().parent, op.entrega)
    except (OSError, ValueError, RuntimeError) as exc:
        p.exit(2, f"Erro ao ler a ficha ou evidência. {exc}\n")
    if falhas:
        print("\n".join(falhas))
        raise SystemExit(1)
    print("Ficha consistente. Verifique o conteúdo das evidências e a partida separadamente.")
