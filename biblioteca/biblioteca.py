from .livro import Livro
from .usuario import Usuario


class Biblioteca:
    """Sistema simples de gerenciamento de biblioteca."""

    def __init__(self, nome: str):
        self.nome = nome
        self.livros: dict[str, Livro] = {}
        self.usuarios: dict[str, Usuario] = {}

    def cadastrar_livro(self, livro: Livro) -> None:
        if livro.isbn in self.livros:
            raise ValueError(f"Livro com ISBN {livro.isbn} já cadastrado.")
        self.livros[livro.isbn] = livro

    def cadastrar_usuario(self, usuario: Usuario) -> None:
        if usuario.matricula in self.usuarios:
            raise ValueError(f"Usuário com matrícula {usuario.matricula} já cadastrado.")
        self.usuarios[usuario.matricula] = usuario

    def buscar_livro_por_titulo(self, titulo: str) -> list[Livro]:
        titulo_lower = titulo.lower()
        return [
            livro
            for livro in self.livros.values()
            if titulo_lower in livro.titulo.lower()
        ]

    def listar_livros_disponiveis(self) -> list[Livro]:
        return [livro for livro in self.livros.values() if livro.disponivel]

    def emprestar_livro(self, isbn: str, matricula: str) -> str:
        if isbn not in self.livros:
            raise ValueError("Livro não encontrado no acervo.")

        if matricula not in self.usuarios:
            raise ValueError("Usuário não encontrado.")

        livro = self.livros[isbn]
        usuario = self.usuarios[matricula]

        if not livro.disponivel:
            raise ValueError("Livro não está disponível para empréstimo.")

        if not usuario.pode_emprestar():
            raise ValueError("Usuário atingiu o limite de empréstimos.")

        livro.disponivel = False
        usuario.livros_emprestados.append(isbn)

        return f"Empréstimo realizado: '{livro.titulo}' para {usuario.nome}."

    def devolver_livro(self, isbn: str, matricula: str) -> str:
        if isbn not in self.livros:
            raise ValueError("Livro não encontrado no acervo.")

        if matricula not in self.usuarios:
            raise ValueError("Usuário não encontrado.")

        livro = self.livros[isbn]
        usuario = self.usuarios[matricula]

        if isbn not in usuario.livros_emprestados:
            raise ValueError("Este usuário não possui este livro emprestado.")

        livro.disponivel = True
        usuario.livros_emprestados.remove(isbn)

        return f"Devolução registrada: '{livro.titulo}' por {usuario.nome}."
