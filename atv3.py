import sqlite3

def criar_banco():
    conexao = sqlite3.connect("banco.db")
    cursor = conexao.cursor()

    # Criar tabela
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        usuario TEXT UNIQUE,
        senha TEXT
    )
    """)

    # Verifica se o usuário já existe
    cursor.execute("SELECT * FROM users WHERE usuario = ?", ("admin",))
    usuario_existe = cursor.fetchone()

    # Insere apenas se não existir
    if not usuario_existe:
        cursor.execute(
            "INSERT INTO users (usuario, senha) VALUES (?, ?)",
            ("admin", "1234")
        )

    conexao.commit()
    conexao.close()


def login(usuario, senha):
    if not usuario or not senha:
        print("Usuário e senha não podem estar vazios.")
        return None

    try:
        conexao = sqlite3.connect("banco.db")
        cursor = conexao.cursor()

        query = "SELECT * FROM users WHERE usuario = ? AND senha = ?"
        cursor.execute(query, (usuario, senha))

        resultado = cursor.fetchone()
        conexao.close()

        return resultado

    except sqlite3.Error as erro:
        print("Erro no banco:", erro)
        return None


def main():
    criar_banco()

    usuario = input("Digite o usuário: ")
    senha = input("Digite a senha: ")

    resultado = login(usuario, senha)

    if resultado:
        print("Login realizado com sucesso!")
    else:
        print("Usuário ou senha incorretos.")


if __name__ == "__main__":
    main()