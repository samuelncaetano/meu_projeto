from src.dominio.entidades import Entidade


def test_entidade_nome() -> None:
    e = Entidade("Teste")
    assert e.nome == "Teste"
