"""Comprueba la web antes de publicar: páginas presentes, enlaces internos válidos, icono 1024x1024 y ningún secreto."""
import pathlib, re, struct, sys
R = pathlib.Path(__file__).resolve().parent.parent
fallos = []
for p in ("index.html", "privacidad.html", "condiciones.html", "estilo.css", "icono.png", ".nojekyll"):
    if not (R / p).exists():
        fallos.append(f"falta {p}")
for h in R.glob("*.html"):
    t = h.read_text(encoding="utf-8")
    for enlace in re.findall(r'(?:href|src)="([^"#:]+)"', t):
        if not (R / enlace).exists():
            fallos.append(f"{h.name}: enlace roto {enlace}")
    if re.search(r"sk-ant-|ghp_|github_pat_|AIza|AKIA|xox.-|PRIVATE KEY|EAA[A-Za-z0-9]{10}|act\.[A-Za-z0-9]{10}|rft\.|@gmail\.com", t):
        fallos.append(f"{h.name}: posible secreto o correo")
ic = (R / "icono.png").read_bytes() if (R / "icono.png").exists() else b""
if ic and struct.unpack(">II", ic[16:24]) != (1024, 1024):
    fallos.append("icono.png no es 1024x1024")
print("\n".join(fallos) or "OK: web lista para publicar")
sys.exit(1 if fallos else 0)
