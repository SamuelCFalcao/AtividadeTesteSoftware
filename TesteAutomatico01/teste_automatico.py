"""
TesteAutomatico01 - Testes Unitários (unittest)

Demonstra testes unitários: cada caso verifica uma unidade isolada
do sistema (Livro, Usuario ou Biblioteca) sem depender dos demais.
"""

import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from biblioteca.biblioteca import Biblioteca
from biblioteca.livro import Livro
from biblioteca.usuario import Usuario


class TesteUnitarioBiblioteca(unittest.TestCase):
    """Testes unitários do sistema de biblioteca."""

    def test_criar_livro_valido(self):
        livro = Livro("Dom Casmurro", "Machado de Assis", "978-8535910557")

        self.assertEqual(livro.titulo, "Dom Casmurro")
        self.assertTrue(livro.disponivel)

    def test_rejeita_livro_com_titulo_vazio(self):
        with self.assertRaises(ValueError):
            Livro("", "Autor", "978-1234567890")

    def test_usuario_respeita_limite_de_emprestimos(self):
        usuario = Usuario("Ana Silva", "2026001")
        usuario.livros_emprestados = ["isbn1", "isbn2", "isbn3"]

        self.assertFalse(usuario.pode_emprestar())

    def test_buscar_livro_por_titulo(self):
        biblioteca = Biblioteca("Biblioteca Central UFC")
        biblioteca.cadastrar_livro(Livro("Grande Sertão", "Guimarães Rosa", "978-2222222222"))

        resultados = biblioteca.buscar_livro_por_titulo("sertão")

        self.assertEqual(len(resultados), 1)
        self.assertEqual(resultados[0].titulo, "Grande Sertão")


if __name__ == "__main__":
    unittest.main(verbosity=2)
