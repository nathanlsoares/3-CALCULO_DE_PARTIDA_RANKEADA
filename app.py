def calcular_saldo_e_nivel():
    """Calcula o saldo e o nível do herói com base nas vitórias e derrotas."""
    try:
        vitorias = int(input("Digite o número de Vitórias: "))
        derrotas = int(input("Digite o número de Derrotas: "))
        
        # O cálculo do saldo deve usar as variáveis de entrada.
        saldo = vitorias - derrotas

        # Lógica de classificação
        if saldo <= 10:
            nivel = "Ferro"
        elif saldo <= 20:
            nivel = "Bronze"
        elif saldo <= 50:
            nivel = "Prata" 
        elif saldo <= 80:
            nivel = "Ouro"
        elif saldo <= 90:  
            nivel = "Diamante"
        elif saldo <= 100:
            nivel = "Lendário"  
        else:
            nivel = "Imortal"
        
        print(f"O Herói tem saldo de {saldo} está no nível {nivel}.")

    except ValueError:
        print("Entrada inválida. Por favor, digite apenas números inteiros.")

def iniciar_sistema_herois():
    """Inicia o sistema de classificação de heróis e permite repetição."""
    print("Bem-vindo ao sistema de classificação de heróis!")
    
    while True:
        calcular_saldo_e_nivel()

        # Pergunta ao usuário se ele deseja continuar
        resposta = input("Deseja classificar outro herói? (s/n): ").lower()
        if resposta == 'n':
            print("Encerrando o sistema de classificação de heróis. Até mais!")
            break
        elif resposta != 's':
            print("Resposta inválida. Por favor, digite 's' para sim ou 'n' para não.")

# Inicia o aplicativo
iniciar_sistema_herois()