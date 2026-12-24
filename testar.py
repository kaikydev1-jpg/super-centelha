"""Verificações locais da Super Centelha. Sem acesso à rede ou a um projeto real."""
from __future__ import annotations

import contextlib
import io
import json
import re
import struct
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any

from instalar import conteudo, instalar

BASE = Path(__file__).resolve().parent
SKILL = BASE / "skills" / "super-centelha"
REF = SKILL / "references"
sys.path.insert(0, str(SKILL / "scripts"))
from estudio import ANTIGOS, consultar, papeis
from revisar import revisar
from sonda import inspecionar


def ler(path: Path) -> str:
    return path.read_text("utf-8")


class Conferir(unittest.TestCase):
    def setUp(self) -> None:
        pasta = tempfile.TemporaryDirectory()
        self.addCleanup(pasta.cleanup)
        self.dir = Path(pasta.name)
        self.ficha: dict[str, Any] = json.loads(ler(REF / "ficha.md").split("```json")[1].split("```")[0])

    def test_entrada(self) -> None:
        self.assertTrue(ler(SKILL / "SKILL.md").startswith("---\nname: super-centelha\n"))
        self.assertIn("$super-centelha", ler(SKILL / "agents/openai.yaml"))
        self.assertEqual(ler(SKILL / "VERSAO.txt").strip(), "2.0.0")
        self.assertIn("Me surpreenda", ler(SKILL / "SKILL.md"))

    def test_links_internos(self) -> None:
        for arquivo in [BASE / "README.md", SKILL / "SKILL.md", *REF.glob("*.md")]:
            for item in re.findall(r"\]\(([^)]+)\)", ler(arquivo)):
                if item.startswith(("https://", "http://", "#")):
                    continue
                caminho = (arquivo.parent / item.split("#")[0]).resolve()
                self.assertTrue(caminho.is_relative_to(BASE) and caminho.is_file(), (arquivo, item))

    def test_catalogo(self) -> None:
        modulos = json.loads(ler(REF / "estudio" / "indice.json"))
        self.assertEqual(len(modulos), 75)
        mapa = ler(REF / "producao.md")
        for nome in modulos:
            self.assertIn("`" + nome + "`", mapa)
            self.assertTrue(consultar(nome, trechos=True).startswith("# Consulta"))
            self.assertIn(nome, consultar(nome, revisar=True))
        for antigo, atual in ANTIGOS.items():
            self.assertEqual(consultar(antigo), consultar(atual))
        with self.assertRaises(ValueError):
            consultar("../fora")

    def test_especialidades(self) -> None:
        fichas = json.loads(ler(REF / "especialistas.json"))
        modulos = json.loads(ler(REF / "estudio" / "indice.json"))
        self.assertEqual(len(fichas), 49)
        for nome, ficha in fichas.items():
            self.assertIn(ficha["pergunta"], papeis(nome))
            self.assertTrue(ficha["prova"].strip() and ficha["modulos"])
            for modulo in ficha["modulos"]:
                self.assertIn(modulo, modulos)
                self.assertIn(ficha["prova"], consultar(modulo, revisar=True))

    def test_conversa(self) -> None:
        self.assertEqual(revisar(self.ficha, self.dir), [])
        for r in [[], self.ficha["rodadas"] * 2, [self.ficha["rodadas"][0] * 5], [[{}]]]:
            self.assertTrue(revisar(dict(self.ficha, rodadas=r), self.dir))
        parcial = dict(self.ficha, delegados=["história"])
        self.assertTrue(revisar(parcial, self.dir))
        parcial["tratamento"] = "Reservar o desfecho para o final da fase."
        self.assertEqual(revisar(parcial, self.dir), [])

    def test_modos(self) -> None:
        for modo in ["continuação", "definido", "sem_interlocutor", "direto", "surpresa"]:
            d = dict(self.ficha, modo=modo, rodadas=[], motivo="Caso de teste")
            if modo == "surpresa":
                self.assertTrue(revisar(d, self.dir))
                d["tratamento"] = "Guardar a descoberta até o primeiro trecho jogável."
            self.assertEqual(revisar(d, self.dir), [])

    def test_provas(self) -> None:
        d = self.ficha
        self.assertTrue(revisar(d, self.dir, True))
        # Arquivo temporário para validar apenas a existência da evidência.
        p = self.dir / "testes" / "painel.png"
        p.parent.mkdir()
        p.write_bytes(b"teste de caminho")
        self.assertEqual(revisar(d, self.dir, True), [])
        self.assertTrue(revisar(dict(d, controles=d["controles"] * 2), self.dir, True))
        self.assertTrue(revisar(dict(d, criterios=["inexistente"]), self.dir, True))
        d["testes"][0]["prova"] = str(BASE / "README.md")
        self.assertTrue(revisar(d, self.dir, True))

    def test_sonda_glb(self) -> None:
        p = self.dir / "amostra.glb"
        dados = json.dumps({"meshes": [{}], "animations": [{"name": "teste"}]}).encode()
        dados += b" " * (-len(dados) % 4)
        p.write_bytes(struct.pack("<4sIII4s", b"glTF", 2, len(dados)+20, len(dados), b"JSON") + dados)
        self.assertEqual(inspecionar(p)["animacoes"], ["teste"])
        p.write_bytes(b"!" * 20)
        with self.assertRaises(ValueError):
            inspecionar(p)

    def test_instalacao(self) -> None:
        with contextlib.redirect_stdout(io.StringIO()):
            for _ in range(2):
                instalar(self.dir, ["codex", "claude", "gemini"])
            for pasta in (".agents", ".claude"):
                self.assertEqual(conteudo(self.dir / pasta / "skills" / SKILL.name), conteudo(SKILL))
            alterada = self.dir / ".claude" / "skills" / SKILL.name / "VERSAO.txt"
            alterada.write_text("outra versão", encoding="utf-8")
            with self.assertRaises(FileExistsError):
                instalar(self.dir, ["claude"])
            self.assertEqual(ler(alterada), "outra versão")


if __name__ == "__main__":
    unittest.main(verbosity=2)
