from src.dominio.entidades import Entidade


class Repositorio:
    def salvar(self, entidade: Entidade) -> None:
        print(f"Salvando entidade: {entidade.nome}")

    def listar(self) -> list[Entidade]:
        return []
