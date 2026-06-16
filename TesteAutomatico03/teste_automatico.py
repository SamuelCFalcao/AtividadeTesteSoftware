"""
TesteAutomatico03 - Testes de Integração (unittest)

Demonstra testes de integração: vários componentes do sistema
trabalham juntos em um fluxo completo (cadastro → empréstimo → devolução).
"""

import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from biblioteca.biblioteca import Biblioteca
from biblioteca.livro import Livro
from biblioteca.usuario import Usuario


class TesteIntegracaoBiblioteca(unittest.TestCase):
    """Testes de integração do fluxo completo da biblioteca."""

    def test_fluxo_cadastro_emprestimo_devolucao(self):
        biblioteca = Biblioteca("Biblioteca Integrada")
        livro = Livro("A Hora da Estrela", "Clarice Lispector", "978-6666666666")
        usuario = Usuario("Fernanda", "2026300")

        biblioteca.cadastrar_livro(livro)
        biblioteca.cadastrar_usuario(usuario)

        msg_emprestimo = biblioteca.emprestar_livro("978-6666666666", "2026300")
        self.assertIn("Empréstimo realizado", msg_emprestimo)
        self.assertFalse(biblioteca.livros["978-6666666666"].disponivel)

        msg_devolucao = biblioteca.devolver_livro("978-6666666666", "2026300")
        self.assertIn("Devolução registrada", msg_devolucao)
        self.assertTrue(biblioteca.livros["978-6666666666"].disponivel)

    def test_limite_de_tres_emprestimos_por_usuario(self):
        biblioteca = Biblioteca("Biblioteca Central")
        biblioteca.cadastrar_usuario(Usuario("Ricardo", "2026400"))

        for i in range(4):
            biblioteca.cadastrar_livro(Livro(f"Livro {i + 1}", f"Autor {i + 1}", f"978-777777777{i}"))

        for i in range(3):
            biblioteca.emprestar_livro(f"978-777777777{i}", "2026400")

        with self.assertRaises(ValueError):
            biblioteca.emprestar_livro("978-7777777773", "2026400")


if __name__ == "__main__":
    unittest.main(verbosity=2)
