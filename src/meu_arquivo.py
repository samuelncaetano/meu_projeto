from src.aplicacao.servicos import executar_servico
from src.dominio.entidades import Entidade
from src.infra.repositorio import Repositorio


def main() -> None:
    repo: Repositorio = Repositorio()
    entidade: Entidade = Entidade("Exemplo")
    executar_servico(entidade, repo)
    print("Software iniciado com sucesso!")


if __name__ == "__main__":
    main()
