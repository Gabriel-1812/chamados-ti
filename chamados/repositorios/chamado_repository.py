from chamados.dominio.chamado import Chamado
from chamados.dominio.enums import StatusChamado, Prioridade


class ChamadoRepository:
    def __init__(self, db):
        self._db = db

    def inserir(self, chamado):
        sql = "INSERT INTO chamados (id_solicitante, id_atendente, status, prioridade, titulo, descricao) VALUES (%s, %s, %s, %s, %s, %s);"
        param = (chamado.id_solicitante, chamado.id_atendente, chamado.status.value, chamado.prioridade.value, chamado.titulo, chamado.descricao)

        cursor = self._db.cursor()
        cursor.execute(sql, param)
        return cursor.lastrowid

    def buscar_por_id(self, id_chamado):
        sql = "SELECT * FROM chamados WHERE id=%s;"
        param = (id_chamado,)

        cursor = self._db.cursor()
        cursor.execute(sql, param)
        linha = cursor.fetchone()
        if linha is None:
            return None
        
        return self._para_objeto(linha)

    def atualizar(self, chamado):
        sql = "UPDATE chamados SET id_atendente = %s, status = %s, prioridade = %s, titulo = %s, descricao = %s WHERE id = %s;"
        param = (chamado.id_atendente, chamado.status.value, chamado.prioridade.value, chamado.titulo, chamado.descricao, chamado.id)

        if self.buscar_por_id(chamado.id) is None:
            raise ValueError("ID não existe")

        cursor = self._db.cursor()
        cursor.execute(sql, param)

    def listar_todos(self):
        sql =  "SELECT * FROM chamados ORDER BY aberto_em DESC, id DESC;"

        cursor = self._db.cursor()
        cursor.execute(sql)
        linhas = cursor.fetchall()

        chamados = []
        for linha in linhas:
            chamados.append(self._para_objeto(linha))

        return chamados
    
    def listar_por_solicitante(self, id_solicitante):
        sql =  "SELECT * FROM chamados WHERE id_solicitante = %s ORDER BY aberto_em DESC, id DESC;"
        param = (id_solicitante,)

        cursor = self._db.cursor()
        cursor.execute(sql, param)
        linhas = cursor.fetchall()

        chamados = []
        for linha in linhas:
            chamados.append(self._para_objeto(linha))

        return chamados

    def _para_objeto(self, linha):
        id = linha["id"]
        id_solicitante = linha["id_solicitante"]
        id_atendente = linha["id_atendente"]
        status = StatusChamado(linha["status"])
        prioridade = Prioridade(linha["prioridade"])  
        titulo = linha["titulo"]
        descricao = linha["descricao"]
        aberto_em = linha["aberto_em"]
        atualizado_em = linha["atualizado_em"]

        return Chamado(id=id, id_solicitante=id_solicitante, id_atendente=id_atendente, status=status, prioridade=prioridade, titulo=titulo, descricao=descricao, aberto_em=aberto_em, atualizado_em=atualizado_em)