"""Lance chaque script de seo/verifications/ : un par texte, qui recalcule par la machine les
résultats chiffrés, exemples et contre-exemples du texte (seo/PROCEDURE.md, « Rien d'inventé »).

    python seo/verifier.py            # tous
    python seo/verifier.py wilson     # ceux dont le nom contient « wilson »

Un script réussit s'il se termine sans erreur ; chaque « assert » est un fait du texte.
Il peut utiliser SymPy (et mpmath, livré avec).
"""

import subprocess
import sys
from pathlib import Path

CHECKS = Path(__file__).resolve().parent / "verifications"


def main(argv):
    wanted = argv[1] if len(argv) > 1 else ""
    scripts = sorted(path for path in CHECKS.glob("*.py") if wanted in path.stem)
    failed = []
    for script in scripts:
        result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, timeout=300)
        if result.returncode == 0:
            print(f"[ok] {script.stem}")
        else:
            failed.append(script.stem)
            print(f"[x] {script.stem}\n{(result.stdout + result.stderr).strip()}")
    print(f"{len(scripts) - len(failed)}/{len(scripts)} textes vérifiés.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
