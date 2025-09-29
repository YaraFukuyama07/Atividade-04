# 1 - Calculadora com operações básicas
def calculadora():
    print("Calculadora Simples")
    n1 = float(input("Digite o primeiro número: "))
    op = input("Escolha a operação (+, -, *, /): ")
    n2 = float(input("Digite o segundo número: "))
    if op == "+":
        resultado = n1 + n2
    elif op == "-":
        resultado = n1 - n2
    elif op == "*":
        resultado = n1 * n2
    elif op == "/":
        if n2 != 0:
            resultado = n1 / n2
        else:
            return print("Erro: divisão por zero!")
    else:
        return print("Operação inválida!")
    print(f"Resultado: {resultado}\n")

# 2 - Registrar notas de alunos e calcular média da turma
def media_turma():
    print("Registro de Notas")
    notas = []
    while True:
        nota = input("Digite a nota do aluno (ou 'sair' para finalizar): ")
        if nota.lower() == "sair":
            break
        try:
            notas.append(float(nota))
        except ValueError:
            print("Digite um valor válido.")
    if notas:
        media = sum(notas) / len(notas)
        print(f"Média da turma: {media:.2f}\n")
    else:
        print("Nenhuma nota registrada.\n")

# 3 - Verificador de senha segura
def senha_segura():
    print("Verificador de Senha")
    senha = input("Digite uma senha: ")
    tem_numero = any(char.isdigit() for char in senha)
    if len(senha) >= 8 and tem_numero:
        print("Senha válida!\n")
    else:
        print("Senha inválida! Deve ter pelo menos 8 caracteres e conter pelo menos um número.\n")

# 4 - Analisador de números pares e ímpares
def analisar_pares_impares():
    print("Analisador de Pares e Ímpares")
    pares = 0
    impares = 0
    while True:
        valor = input("Digite um número (ou 'sair' para finalizar): ")
        if valor.lower() == "sair":
            break
        try:
            num = int(valor)
            if num % 2 == 0:
                pares += 1
            else:
                impares += 1
        except ValueError:
            print("Digite um número inteiro válido.")
    print(f"Quantidade de pares: {pares}")
    print(f"Quantidade de ímpares: {impares}\n")

# Menu para executar as funções
def main():
    while True:
        print("Escolha uma opção:")
        print("1 - Calculadora")
        print("2 - Média da turma")
        print("3 - Verificador de senha")
        print("4 - Analisar pares e ímpares")
        print("0 - Sair")
        escolha = input("Opção: ")
        if escolha == "1":
            calculadora()
        elif escolha == "2":
            media_turma()
        elif escolha == "3":
            senha_segura()
        elif escolha == "4":
            analisar_pares_impares()
        elif escolha == "0":
            print("Encerrando o programa.")
            break
        else:
            print("Opção inválida!\n")

if __name__ == "__main__":
    main()  
