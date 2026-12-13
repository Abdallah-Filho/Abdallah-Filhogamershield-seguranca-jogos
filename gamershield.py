import hashlib
import re

def verificar_senha(senha):
    pontos = 0
    feedback = []

    if len(senha) >= 12:
        pontos += 2
    elif len(senha) >= 8:
        pontos += 1
    else:
        feedback.append("- Muito curta! Use pelo menos 12 caracteres.")

    if re.search(r"[A-Z]", senha):
        pontos += 1
    else:
        feedback.append("- Adicione letras maiúsculas.")

    if re.search(r"[0-9]", senha):
        pontos += 1
    else:
        feedback.append("- Adicione números.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", senha):
        pontos += 1
    else:
        feedback.append("- Adicione símbolos especiais (ex: @, #, $).")

    print("\n--- RESULTADO DA ANÁLISE ---")
    if pontos >= 5:
        print("Status: SENHA FORTE (Nível Boss!)")
    elif pontos >= 3:
        print("Status: SENHA MÉDIA (Vulnerável a ataques de força bruta)")
    else:
        print("Status: SENHA FRACA (Conta em alto risco!)")

    for dica in feedback:
        print(dica)

    # Demonstração de Hash SHA-256 (como servidores protegem a senha)
    hash_senha = hashlib.sha256(senha.encode()).hexdigest()
    print(f"\n[Info Técnica] Como o servidor salva sua senha (SHA-256):\n{hash_senha}")

def checklist_gamer():
    print("\n--- CHECKLIST DE SEGURANÇA GAMER ---")
    perguntas = [
        "1. Você usa Autenticação de Dois Fatores (2FA) na sua conta principal? (s/n): ",
        "2. Você usa uma senha diferente para o e-mail e para a plataforma de jogos? (s/n): ",
        "3. Você evita clicar em links de 'skins grátis' ou torneios desconhecidos no Discord/chat? (s/n): ",
        "4. Você verifica o cadeado/domínio do site antes de fazer login com sua conta Steam/Riot/Epic? (s/n): "
    ]
    
    acertos = 0
    for p in perguntas:
        resp = input(p).strip().lower()
        if resp == 's':
            acertos += 1

    print(f"\nSua pontuação de proteção: {acertos}/4")
    if acertos == 4:
        print("Excelente! Sua conta tem boas defesas contra phishing e invasões.")
    else:
        print("Atenção! Revise os itens marcados com 'n' para evitar roubo de inventário ou conta.")

def menu():
    while True:
        print("\n=== GAMERSHIELD - SEGURANÇA PARA JOGADORES ===")
        print("1. Testar força da senha e ver Hash SHA-256")
        print("2. Fazer Checklist Anti-Phishing Gamer")
        print("3. Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            senha = input("Digite uma senha fictícia para testar: ")
            verificar_senha(senha)
        elif opcao == "2":
            checklist_gamer()
        elif opcao == "3":
            print("Encerrando GamerShield. Mantenha suas contas seguras!")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    menu()
