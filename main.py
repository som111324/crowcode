
from agent.model import ask_gemini



def main():
    print("╭──────────────────────╮")
    print("│       CrowCode       │")
    print("│   AI Coding Agent    │")
    print("╰──────────────────────╯")

    while True:
        user_input = input("\nCrowCode > ")

        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        
        response = ask_gemini(user_input)

        print(f"\nCrowCode: {response}")


if __name__ == "__main__":
    main()