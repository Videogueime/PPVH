"""Conferência de integridade local, nunca uma prova de autoria."""
from pathlib import Path
import re, hashlib, sys
ROOT = Path(__file__).resolve().parent
EXPECTED = {"PPVH_v1.2.pdf","PPVH_v1.2.json","PPVH_v1.2.md","FONTES.txt","LEIA-ME.txt","verificar.py"}
def main():
    entries={}
    try:
        for line in (ROOT/"SHA256SUMS.txt").read_text(encoding="ascii").splitlines():
            m=re.fullmatch(r"([0-9a-f]{64})  ([A-Za-z0-9_.-]+)",line)
            if not m or m[2] not in EXPECTED or m[2] in entries:
                raise ValueError("manifesto com entrada inválida, duplicada ou inesperada")
            entries[m[2]]=m[1]
        if set(entries)!=EXPECTED:
            raise ValueError("manifesto incompleto")
        for name, value in entries.items():
            path=ROOT/name
            if path.is_symlink() or not path.is_file():
                raise ValueError(f"arquivo ausente ou link: {name}")
            actual=hashlib.sha256(path.read_bytes()).hexdigest()
            if actual!=value:
                raise ValueError(f"hash incorreto: {name}")
            print("OK",name)
    except (OSError,UnicodeError,ValueError) as error:
        print("FALHA:",error,file=sys.stderr)
        return 1
    print("Hashes íntegros. Identidade NÃO verificada; valide assinatura e chave com GPG.")
    return 0
if __name__=="__main__":
    sys.exit(main())
