"""Instala apenas a Super Centelha. Preserva instalações diferentes e configurações do cliente."""
import argparse
import shutil
from pathlib import Path


def conteudo(pasta: Path) -> dict[Path, bytes]:
    return {p.relative_to(pasta): p.read_bytes() for p in pasta.rglob("*")
            if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"}


def instalar(base: Path, alvos: list[str]) -> None:
    fonte = Path(__file__).resolve().parent / "skills" / "super-centelha"
    pacote = conteudo(fonte)
    if not {Path("SKILL.md"), Path("VERSAO.txt"), Path("references/entrevista.md"),
            Path("references/especialistas.json"), Path("references/estudio/indice.json")} <= pacote.keys():
        raise FileNotFoundError("O pacote da Super Centelha está incompleto.")
    clientes = {".claude" if nome == "claude" else ".agents" for nome in alvos}
    base = base.expanduser().resolve()
    destinos = [base / d / "skills" / "super-centelha" for d in sorted(clientes)]
    for dst in destinos:
        if not dst.resolve().is_relative_to(base):
            raise ValueError(f"Destino fora da pasta selecionada. Confira {dst}")
        if dst.exists() and conteudo(dst) != pacote:
            raise FileExistsError(f"Há outra instalação em {dst}. Arquivos preservados.")
    for dst in destinos:
        if dst.exists():
            print("Instalação já conferida em", dst)
            continue
        shutil.copytree(fonte, dst, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        if conteudo(dst) != pacote:
            raise OSError(f"Falha ao conferir {dst}")
        print("Super Centelha instalada e conferida em", dst)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--base", type=Path, default=Path.cwd(), help="Diretório do projeto ou perfil")
    p.add_argument("--alvos", nargs="+", choices=["codex", "claude", "gemini"],
                   default=["codex", "claude", "gemini"])
    args = p.parse_args()
    instalar(args.base, args.alvos)
