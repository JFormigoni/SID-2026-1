import socket

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.bind(('127.0.0.1', 5000))
servidor.listen(1)

print("Servidor aguardando conexão...")

while True:
    cliente, endereco = servidor.accept()
    print(f"Cliente conectado: {endereco}")
    
    dados = cliente.recv(1024).decode()
    print(f"Recebido: {dados}")
    
    # Processa os dados
    try:
        num1, operador, num2 = dados.split()
        n1, n2 = float(num1), float(num2)
        
        if operador == '+':
            resultado = n1 + n2
        elif operador == '-':
            resultado = n1 - n2
        elif operador == '*':
            resultado = n1 * n2
        elif operador == '/':
            resultado = n1 / n2 if n2 != 0 else "Erro: divisão por zero"
        else:
            resultado = "Operador inválido"
        
        resposta = f"Resultado: {resultado}"
    except:
        resposta = "Erro: formato inválido. Use: numero operador numero"
    
    cliente.send(resposta.encode())
    cliente.close()
