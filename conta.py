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