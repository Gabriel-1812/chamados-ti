from chamados.excecoes import DadosInvalidos
from chamados.dominio.enums import Perfil, StatusUsuario
from datetime import datetime

class Usuario():
    def __init__(self, 
                 nome: str, 
                 email: str, 
                 senha_hash: str, 
                 perfil: Perfil = Perfil.SOLICITANTE, 
                 status: StatusUsuario = StatusUsuario.ATIVO, 
                 id: int = None, 
                 criado_em: datetime = None) -> None:

        self._nome = self._validar_nome(nome)
        self._email = self._validar_email(email)
        self._senha_hash = self._validar_senha(senha_hash)
        self._perfil = self._validar_perfil(perfil)
        self._status = self._validar_status(status)
        self._id = id
        self._criado_em = criado_em

    @property
    def nome(self):
        return self._nome
     
    @property
    def email(self):
        return self._email
    
    @property
    def senha_hash(self):
        return self._senha_hash
    
    @property
    def perfil(self):
        return self._perfil
    
    @property
    def status(self):
        return self._status
    
    @property
    def id(self):
        return self._id
    
    @property
    def criado_em(self):
        return self._criado_em
    
    def _validar_nome(self, nome) -> str:
        if not isinstance(nome, str) or nome.strip() == "":
            raise DadosInvalidos("O campo de nome não pode estar vazio ou só com espaços")
        
        nome = nome.strip()
        if len(nome) > 80:
            raise DadosInvalidos("O conteúdo do campo nome não pode conter mais de 80 caracteres")
        return nome
    
    def _validar_email(self, email) -> str:
        if not isinstance(email, str) or email.strip() == "":
            raise DadosInvalidos("O campo de e-mail não pode estar vazio ou só com espaços")
            
        email = email.strip().lower()
        if '@' not in email:
            raise DadosInvalidos("O campo de e-mail deve conter '@'")
        
        if len(email) > 150:
            raise DadosInvalidos("O conteúdo do campo e-mail não pode conter mais de 150 caracteres")
        return email

    def _validar_senha(self, senha) -> str:
        if not isinstance(senha, str) or senha.strip() == "":
            raise DadosInvalidos("O campo de senha não pode estar vazio ou só com espaços")
        return senha

    def _validar_perfil(self, perfil) -> Perfil:
        if not isinstance(perfil, Perfil):
            raise DadosInvalidos("Perfil inválido")
        return perfil

    def _validar_status(self, status) -> StatusUsuario:
        if not isinstance(status, StatusUsuario):
            raise DadosInvalidos("Status inválido")
        return status

    def desativar(self):
        #Desativa o status do usuário se ele estiver ativo
        self._status = StatusUsuario.INATIVO

    def reativar(self):
        #Reativa o usuário se ele estiver desativo
        self._status = StatusUsuario.ATIVO

    def __repr__(self):
        return f"Usuario(id={self._id}, nome='{self._nome}', email='{self._email}', perfil={self._perfil.value}, status={self._status.value})"