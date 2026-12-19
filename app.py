import sqlite3

# Exemplo simples de login corrigido com consulta parametrizada

def fazer_login(usuario, senha):
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()
    cursor.execute("CREATE TABLE usuarios (nome TEXT, senha TEXT)")
    cursor.execute("INSERT INTO usuarios VALUES ('admin', '123456')")

    # Usando consulta parametrizada para evitar SQL Injection
    query = "SELECT * FROM usuarios WHERE nome = ? AND senha = ?"
    cursor.execute(query, (usuario, senha))
    resultado = cursor.fetchone()
    conexao.close()
    return resultado is not None


if __name__ == "__main__":
    print(fazer_login("admin", "123456"))
