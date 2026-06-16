class Usuario:
    """Representa um usuário cadastrado na biblioteca."""

    MAX_EMPRESTIMOS = 3

    def __init__(self, nome: str, matricula: str):
        if not nome or not nome.strip():
            raise ValueError("O nome do usuário não pode ser vazio.")
        if not matricula or not matricula.strip():
            raise ValueError("A matrícula do usuário não pode ser vazia.")

        self.nome = nome.strip()
        self.matricula = matricula.strip()
        self.livros_emprestados: list[str] = []

    def pode_emprestar(self) -> bool:
        return len(self.livros_emprestados) < self.MAX_EMPRESTIMOS

    def __repr__(self) -> str:
        return f"Usuario('{self.nome}', matricula='{self.matricula}')"
