from chamados.dominio.usuario import Usuario
from chamados.dominio.enums import Perfil, StatusUsuario


class UsuarioRepository:
    def __init__(self, db):
        self._db = db

    def inserir(self, usuario):
        sql = "INSERT INTO usuarios (nome, email, senha_hash, perfil, status) VALUES (%s, %s, %s, %s, %s);"
        param = (usuario.nome, usuario.email, usuario.senha_hash, usuario.perfil.value, usuario.status.value)

        cursor = self._db.cursor()
        cursor.execute(sql, param)
        return cursor.lastrowid

    def buscar_por_id(self, id_usuario):
        sql = "SELECT * FROM usuarios WHERE id= %s;"
        param = (id_usuario,)

        cursor = self._db.cursor()
        cursor.execute(sql, param)
        linha = cursor.fetchone()
        if linha is None:
            return None

        return self._para_objeto(linha)

    def listar_todos(self):
        sql = "SELECT * FROM usuarios ORDER BY nome;"
        
        cursor = self._db.cursor()
        cursor.execute(sql)
        linhas = cursor.fetchall()

        usuarios = []
        for linha in linhas:
            usuarios.append(self._para_objeto(linha))

        return usuarios

    def atualizar(self, usuario):
        sql = "UPDATE usuarios SET nome = %s, email = %s, senha_hash = %s, perfil = %s, status = %s WHERE id = %s;"
        param = (usuario.nome, usuario.email, usuario.senha_hash, usuario.perfil.value, usuario.status.value, usuario.id)

        if self.buscar_por_id(usuario.id) is None:
            raise ValueError("ID não existe")
        
        cursor = self._db.cursor()
        cursor.execute(sql, param)

    def _para_objeto(self, linha):
        nome = linha["nome"]
        email = linha["email"]
        senha_hash = linha["senha_hash"]
        perfil = Perfil(linha["perfil"])
        status = StatusUsuario(linha["status"])
        id = linha["id"]
        criado_em = linha["criado_em"]

        return Usuario(nome=nome, email=email, senha_hash=senha_hash, perfil=perfil, status=status, id=id, criado_em=criado_em)