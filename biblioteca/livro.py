class Livro:
    """Representa um livro no acervo da biblioteca."""

    def __init__(self, titulo: str, autor: str, isbn: str):
        if not titulo or not titulo.strip():
            raise ValueError("O título do livro não pode ser vazio.")
        if not autor or not autor.strip():
            raise ValueError("O autor do livro não pode ser vazio.")
        if not isbn or not isbn.strip():
            raise ValueError("O ISBN do livro não pode ser vazio.")

        self.titulo = titulo.strip()
        self.autor = autor.strip()
        self.isbn = isbn.strip()
        self.disponivel = True

    def __repr__(self) -> str:
        status = "disponível" if self.disponivel else "emprestado"
        return f"Livro('{self.titulo}', autor='{self.autor}', {status})"
