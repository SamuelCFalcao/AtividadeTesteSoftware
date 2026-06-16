"""
TesteAutomatico02 - Testes com pytest

Demonstra testes automáticos com pytest, usando fixtures e asserts
simples para validar empréstimo e devolução de livros.
"""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from biblioteca.biblioteca import Biblioteca
from biblioteca.livro import Livro
from biblioteca.usuario import Usuario


@pytest.fixture
def biblioteca_pronta():
    biblioteca = Biblioteca("Biblioteca do Campus")
    biblioteca.cadastrar_livro(Livro("Capitães da Areia", "Jorge Amado", "978-3333333333"))
    biblioteca.cadastrar_usuario(Usuario("Pedro", "2026100"))
    return biblioteca


def test_emprestimo_realizado_com_sucesso(biblioteca_pronta):
    mensagem = biblioteca_pronta.emprestar_livro("978-3333333333", "2026100")

    assert "Empréstimo realizado" in mensagem
    assert biblioteca_pronta.livros["978-3333333333"].disponivel is False


def test_emprestimo_falha_livro_indisponivel(biblioteca_pronta):
    biblioteca_pronta.emprestar_livro("978-3333333333", "2026100")

    with pytest.raises(ValueError, match="não está disponível"):
        biblioteca_pronta.emprestar_livro("978-3333333333", "2026100")


def test_devolucao_realizada_com_sucesso(biblioteca_pronta):
    biblioteca_pronta.emprestar_livro("978-3333333333", "2026100")

    mensagem = biblioteca_pronta.devolver_livro("978-3333333333", "2026100")

    assert "Devolução registrada" in mensagem
    assert biblioteca_pronta.livros["978-3333333333"].disponivel is True
