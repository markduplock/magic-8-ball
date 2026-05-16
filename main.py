import json
import random
from tkinter import Tk, ttk


def handle_question(thinking_label, answer_label):

    with open("responses.json", "r") as file:
        responses = json.load(file)

    if responses:
        thinking_label.config(text="Thinking...")
        answer_label.config(text=random.choice(responses))
    # else:
    #     print("the JSON list is empty")

    # except FileNotFoundError:
    #     print("responses.json was not found")
    # except json.JSONDecodeError:
    #     print("responses.json is not valid JSON")
    # except TypeError:
    #     print("responses.json should contain a list of responses")


def show_menu(root):
    frame = ttk.Frame(root, padding=10)
    frame.grid()
    ttk.Label(frame, text="Magic 8 Ball").grid(column=0, row=0)
    user_input = ttk.Entry(frame)
    user_input.grid(column=0, row=1)
    thinking_label = ttk.Label(frame, text="")
    thinking_label.grid(column=0, row=2)
    answer_label = ttk.Label(frame, text="")
    answer_label.grid(column=0, row=3)
    ttk.Button(
        frame, text="Ask", command=lambda: handle_question(thinking_label, answer_label)
    ).grid(column=1, row=1)
    ttk.Button(frame, text="Quit", command=root.destroy).grid(column=0, row=4)


def build_gui():
    root = Tk()
    root.title("Magic 8 Ball")
    show_menu(root)
    root.mainloop()


def main():
    build_gui()


if __name__ == "__main__":
    main()
