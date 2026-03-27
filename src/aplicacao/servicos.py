from src.dominio.entidades import Entidade
from src.infra.repositorio import Repositorio


def executar_servico(entidade: Entidade, repo: Repositorio) -> None:
    repo.salvar(entidade)
