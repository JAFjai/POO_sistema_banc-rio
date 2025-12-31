class Usuário:
  def __init__(self,nome,cpf, data_nascimento, endereco):
    self.nome = nome
    self.cpf = cpfself.data_nascimento = data_nascimento
    self.endereco = endereco
  def __str__(self):
    return f"nome: {self.nome} | CPF: {self.cpf}"

class Conta:
      LIMITE_SAQUES = 3

  def __init__(self, agencia, cliente, numero, usuario):
    self.agencia = agencia
    self.numero = numero
    self.usuario = usuario
    self.saldo = 0
    self.limite = 500
    self.extrato = ""
    self.numero_saques = 0

  def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            self.extrato += f"Depósito:\tR$ {valor:.2f}\n"
            print("=== Depósito realizado com sucesso! ===")
        else:
            print("@@@ Valor inválido @@@")

    def sacar(self, valor):
        if valor > self.saldo:
            print("@@@ Saldo insuficiente @@@")

        elif valor > self.limite:
            print("@@@ Excedeu o limite @@@")

        elif self.numero_saques >= self.LIMITE_SAQUES:
            print("@@@ Número máximo de saques excedido @@@")

        elif valor > 0:
            self.saldo -= valor
            self.extrato += f"Saque:\t\tR$ {valor:.2f}\n"
            self.numero_saques += 1
            print("=== Saque realizado com sucesso! ===")

        else:
            print("@@@ Valor inválido @@@")

    def exibir_extrato(self):
        print("\n====== EXTRATO ======")
        print(self.extrato if self.extrato else "Sem movimentações")
        print(f"Saldo: R$ {self.saldo:.2f}")
        print("=====================")

class Banco:   
    def _init_(self):
        self.usuarios = []
        self.contas = []

    def criar_usuario(self, nome, cpf, data_nascimento, endereco):
        if self.buscar_usuario(cpf):
            print("@@@ Usuário já existe @@@")
            return
        self.usuarios.append(Usuario(nome, cpf, data_nascimento, endereco))
        print("=== Usuário criado com sucesso ===")

    def buscar_usuario(self, cpf):
        for usuario in self.usuarios:
            if usuario.cpf == cpf:
                return usuario
        return None

    def criar_conta(self, agencia, cpf):
        usuario = self.buscar_usuario(cpf)
        if not usuario:
            print("@@@ Usuário não encontrado @@@")
            return

        numero = len(self.contas) + 1
        conta = Conta(agencia, numero, usuario)
        self.contas.append(conta)
        print("=== Conta criada com sucesso ===")

    def listar_contas(self):
        for conta in self.contas:
            print(f"""
Agência: {conta.agencia}
Conta: {conta.numero}
Titular: {conta.usuario.nome}
""")    
banco = Banco()

banco.criar_usuario(
    nome="Jaine",
    cpf="00000000000",
    data_nascimento="01-01-1997",
    endereco="Rua X"
)

banco.criar_conta("0001", "00000000000")

conta = banco.contas[0]
conta.depositar(1000)
conta.sacar(200)
conta.exibir_extrato()
