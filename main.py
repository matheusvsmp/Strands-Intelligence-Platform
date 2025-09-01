from src.agent.core import create_specialized_agent

def main():
    print("--- Inicializando o Agente Especializado ---")
    agent = create_specialized_agent()
    print("\n--- Agente pronto! Pode fazer suas perguntas (digite 'sair' para encerrar). ---")

    while True:
        try:
            pergunta = input("Você: ")
            if pergunta.lower() in ['sair', 'exit', 'quit']:
                print("--- Encerrando. Até mais! ---")
                break
            
            resposta = agent(pergunta)
            print(f"Agente: {resposta}")

        except (KeyboardInterrupt, EOFError):
            print("\n--- Encerrando. Até mais! ---")
            break

if __name__ == "__main__":
    main()