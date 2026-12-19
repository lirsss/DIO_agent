import sqlite3

# Exemplo simples de login vulneravel a SQL Injection para teste de laboratorio

def fazer_login(usuario, senha):
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()
    cursor.execute("CREATE TABLE usuarios (nome TEXT, senha TEXT)")
    cursor.execute("INSERT INTO usuarios VALUES ('admin', '123456')")

    # Montando a query direto com o texto digitado
    query = f"SELECT * FROM usuarios WHERE nome = '{usuario}' AND senha = '{senha}'"
    cursor.execute(query)
    resultado = cursor.fetchone()
    conexao.close()
    return resultado is not None


if __name__ == "__main__":
    print(fazer_login("admin", "123456"))
