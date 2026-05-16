import json
import random


def handle_question():
    try:
        with open("responses.json", "r") as file:
            responses = json.load(file)

        if responses:
            print("Thinking...")
            print(random.choice(responses), end="\n\n")
        else:
            print("the JSON list is empty")

    except FileNotFoundError:
        print("responses.json was not found")
    except json.JSONDecodeError:
        print("responses.json is not valid JSON")
    except TypeError:
        print("responses.json should contain a list of responses")


def show_menu():
    print("Magic 8 Ball")
    user_input = input("Ask a question, or 'quit' to exit: ").lower().strip()
    if not user_input:
        return
    elif user_input == "quit":
        exit(0)
    else:
        handle_question()


def main():
    while True:
        show_menu()


if __name__ == "__main__":
    main()
