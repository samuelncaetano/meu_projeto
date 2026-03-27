#!/usr/bin/env python3
import os
from pathlib import Path

# Caminho raiz
ROOT = Path.cwd()

# Estrutura de pastas
folders = [
    "src",
    "src/dominio",
    "src/aplicacao",
    "src/infra",
    "tests",
]

# Arquivos do projeto
files = {
    "pyproject.toml": """[tool.poetry]
name = "meu_projeto"
version = "0.1.0"
description = "Projeto Python tipado como TypeScript"
authors = ["Seu Nome <seu@email.com>"]
readme = "README.md"
license = "MIT"

[tool.poetry.dependencies]
python = "^3.11"
requests = "^2.31"

[tool.poetry.dev-dependencies]
pytest = "^7.0"
black = "^24.0"
mypy = "^1.5"
flake8 = "^7.0"
pylint = "^3.0"
pyright = "^2.3.0"

[tool.poetry.scripts]
start = "src.meu_arquivo:main"
dev = "dev:main"

[build-system]
requires = ["poetry-core>=1.6.0"]
build-backend = "poetry.core.masonry.api"
""",
    "mypy.ini": """[mypy]
python_version = 3.11
files = src, tests
ignore_missing_imports = True
strict = True
check_untyped_defs = True
disallow_untyped_defs = True
disallow_incomplete_defs = True
warn_unused_ignores = True
warn_redundant_casts = True
warn_return_any = True
warn_unreachable = True
show_error_codes = True
""",
    ".flake8": """[flake8]
max-line-length = 88
extend-ignore = E203, W503
exclude = .venv,venv,build,dist,__pycache__
max-complexity = 10
""",
    ".pylintrc": """[MASTER]
ignore=venv,.venv,build,dist
init-hook='import sys; sys.path.append("src")'

[MESSAGES CONTROL]
disable=C0114,C0115,C0116

[FORMAT]
max-line-length=88

[TYPECHECK]
generated-members=
""",
    "pyrightconfig.json": """{
  "include": ["src", "tests"],
  "exclude": ["venv", ".venv", "__pycache__"],
  "pythonVersion": "3.11",
  "typeCheckingMode": "strict",
  "reportMissingImports": true,
  "reportUnusedVariable": true
}
""",
    "dev.py": """#!/usr/bin/env python3
import subprocess
import sys

def run(cmd: list[str], desc: str) -> None:
    print(f"\\n🔹 {desc}...")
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
    run(["poetry", "run", "pyright", "src", "tests"], "Verificação de tipos Pyright")
    run(["poetry", "run", "pytest"], "Testes Pytest")

if __name__ == "__main__":
    main()
""",
    "run_dev.sh": """#!/bin/bash
echo "🚀 Iniciando fluxo de desenvolvimento Python (TypeScript-like)"
poetry run python dev.py
""",
    "run_dev.bat": """@echo off
echo 🚀 Iniciando fluxo de desenvolvimento Python (TypeScript-like)
poetry run python dev.py
pause
""",
    "src/__init__.py": "",
    "src/meu_arquivo.py": """from aplicacao.servicos import executar_servico
from dominio.entidades import Entidade
from infra.repositorio import Repositorio

def main() -> None:
    repo: Repositorio = Repositorio()
    entidade: Entidade = Entidade("Exemplo")
    executar_servico(entidade, repo)
    print("Software iniciado com sucesso!")

if __name__ == "__main__":
    main()
""",
    "src/dominio/__init__.py": "",
    "src/dominio/entidades.py": """from dataclasses import dataclass

@dataclass
class Entidade:
    nome: str
""",
    "src/aplicacao/__init__.py": "",
    "src/aplicacao/servicos.py": """from dominio.entidades import Entidade
from infra.repositorio import Repositorio

def executar_servico(entidade: Entidade, repo: Repositorio) -> None:
    repo.salvar(entidade)
""",
    "src/infra/__init__.py": "",
    "src/infra/repositorio.py": """from dominio.entidades import Entidade

class Repositorio:
    def salvar(self, entidade: Entidade) -> None:
        print(f"Salvando entidade: {entidade.nome}")
""",
    "tests/test_entidades.py": """from dominio.entidades import Entidade

def test_entidade_nome() -> None:
    e = Entidade("Teste")
    assert e.nome == "Teste"
""",
}

# Criar pastas
for folder in folders:
    path = ROOT / folder
    path.mkdir(parents=True, exist_ok=True)

# Criar arquivos
for file_path, content in files.items():
    full_path = ROOT / file_path
    full_path.parent.mkdir(parents=True, exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)

# Tornar scripts executáveis
(os.chmod(ROOT / "run_dev.sh", 0o755))
(os.chmod(ROOT / "dev.py", 0o755))

print("✅ Projeto Python pronto com fluxo TypeScript-like criado com sucesso!")
