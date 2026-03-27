#!/usr/bin/env python3
import subprocess
import sys

def run(cmd: list[str], desc: str) -> None:
    print(f"\n🔹 {desc}...")
    result = subprocess.run(cmd)
    if result.returncode != 0:
        print(f"❌ Falha em: {desc}")
        sys.exit(result.returncode)
    print(f"✅ {desc} concluído com sucesso.")

def main() -> None:
    run(["poetry", "run", "black", "src", "tests"], "Formatação Black")
    run(["poetry", "run", "flake8", "src", "tests"], "Lint Flake8")
    run(["poetry", "run", "pylint", "src"], "Lint Pylint")
    run(["poetry", "run", "mypy", "src", "tests"], "Verificação de tipos Mypy")
    # run(["poetry", "run", "pyright", "src", "tests"], "Verificação de tipos Pyright")
    # run(["poetry", "run", "pytest"], "Testes Pytest")

if __name__ == "__main__":
    main()
