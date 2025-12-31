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
