"""Sonda local de capacidades da Fornalha e estrutura glTF. Não altera o projeto."""
import argparse
import http.client
import json
import struct
from pathlib import Path
from typing import Any


def inspecionar(path: Path) -> dict[str, Any]:
    with path.open("rb") as stream:
        magic, rev, tamanho, n, tipo = struct.unpack("<4sIII4s", stream.read(20))
        if (magic, rev, tamanho, tipo) != (b"glTF", 2, path.stat().st_size, b"JSON") or n > 64 << 20:
            raise ValueError("Cabeçalho GLB inválido ou JSON acima de 64 MiB")
        doc = json.loads(stream.read(n))
        imgs = doc.get("images", [])
        return {"arquivo": path.name, "malhas": len(doc.get("meshes", [])),
                "ossos_por_skin": [len(s["joints"]) for s in doc.get("skins", [])],
                "animacoes": [a.get("name", "?") for a in doc.get("animations", [])],
                "imagens": len(imgs), "jpeg": sum(i.get("mimeType") == "image/jpeg" for i in imgs)}


def consultar(porta: int) -> dict[str, Any]:
    def ler(acao: str = "") -> dict[str, Any]:
        conn = http.client.HTTPConnection("127.0.0.1", porta, timeout=5)
        try:
            conn.request("POST" if acao else "GET", "/fornalha/ferramentas" + acao,
                         b"{}" if acao else None, {"Content-Type": "application/json"})
            resposta = conn.getresponse()
            if resposta.status != 200:
                raise ValueError(f"Fornalha respondeu HTTP {resposta.status}")
            return json.loads(resposta.read(4 << 20))
        finally:
            conn.close()
    nomes = sorted(t["nome"] for t in ler()["ferramentas"])
    status = ler("/get_status")["resultado"] if "get_status" in nomes else {}
    return {"fornalha": status.get("versao"), "nivel": status.get("nivel_sugerido"),
            "programas": {k: v.get("versao") for k, v in status.get("programas", {}).items()
                          if v.get("achado")}, "ferramentas": nomes}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--porta", type=int, default=11480)
    p.add_argument("--glb", type=Path, nargs="+")
    args = p.parse_args()
    try:
        dados = [inspecionar(path) for path in args.glb] if args.glb else consultar(args.porta)
        print(json.dumps(dados, ensure_ascii=False, indent=2))
    except (OSError, http.client.HTTPException, KeyError, ValueError, struct.error, TypeError) as exc:
        p.exit(1, f"Não foi possível inspecionar a entrada. {exc}\n")
