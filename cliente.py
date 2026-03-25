import socket

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
cliente.connect(('127.0.0.1', 5000))

print("Calculadora em Rede")
print("Formato: numero operador numero")
print("Exemplo: 10 + 5\n")

mensagem = input("Digite a operação: ")
cliente.send(mensagem.encode())

resposta = cliente.recv(1024).decode()
print(resposta)

cliente.close()
