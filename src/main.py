from src.agent.jarvis import Jarvis


def main():
    jarvis = Jarvis()
    print(f"[{jarvis.name}] Online. Scrivi 'exit' per uscire.\n")

    while True:
        user_input = input("Tu: ").strip()

        if not user_input:
            continue
        if user_input.lower() in ("exit", "quit", "q"):
            print("Jarvis offline.")
            break

        response = jarvis.jarvis_chat(user_input)
        print(f"Jarvis: {response}\n")


if __name__ == "__main__":
    main()