import tkinter as tk
from tkinter import scrolledtext, messagebox
import datetime
import os

# ----------------- Chatbot logic -----------------
def get_bot_response(user_input):
    user_input = user_input.lower()

    # -----------------------------
    # GREETINGS
    # -----------------------------
    if "hello" in user_input or "hi" in user_input:
        return "Hello there! How can I help you today?"
    elif "hey" in user_input:
        return "Hey! What's up?"
    elif "good morning" in user_input:
        return "Good morning! Hope your day starts well ☀️"
    elif "good afternoon" in user_input:
        return "Good afternoon! Keep going strong 💪"
    elif "good evening" in user_input:
        return "Good evening! How was your day?"
    elif "good night" in user_input:
        return "Good night! Sleep well 😴"

    # -----------------------------
    # ABOUT THE BOT
    # -----------------------------
    elif "how are you" in user_input:
        return "I’m feeling awesome! Thanks for asking 😊"
    elif "who are you" in user_input:
        return "I'm a Python Chatbot created by you!"
    elif "your name" in user_input:
        return "My name is Python Chatbot, your friendly assistant."
    elif "what can you do" in user_input:
        return "I can chat, answer questions, tell jokes, and more!"
    elif "where are you from" in user_input:
        return "I live in your computer — inside the code 😎"

    # -----------------------------
    # TIME & DATE
    # -----------------------------
    elif "time" in user_input:
        return f"The current time is {datetime.datetime.now().strftime('%H:%M:%S')}"
    elif "date" in user_input:
        return f"Today's date is {datetime.datetime.now().strftime('%Y-%m-%d')}"

    # -----------------------------
    # WEATHER
    # -----------------------------
    elif "weather" in user_input:
        return "The weather feels perfect for coding today 🌤️"

    # -----------------------------
    # FEELINGS + SUPPORT
    # -----------------------------
    elif "i am sad" in user_input:
        return "I’m here for you. Everything will be okay ❤️"
    elif "i am bored" in user_input:
        return "Let’s chat! Or I can tell you a joke 😄"
    elif "i am tired" in user_input:
        return "Take a short break. You deserve to rest 😌"
    elif "i am angry" in user_input:
        return "Take a deep breath. You’ll feel better soon."
    elif "i am happy" in user_input:
        return "That’s great! Happiness is contagious 😊"

    # -----------------------------
    # THANK YOU
    # -----------------------------
    elif "thank" in user_input:
        return "You're welcome! 😊"

    # -----------------------------
    # FUN QUESTIONS
    # -----------------------------
    elif "joke" in user_input:
        return "Why don’t programmers like nature? Too many bugs 😂"
    elif "fun fact" in user_input:
        return "Fun fact: Python was named after 'Monty Python', not the snake!"
    elif "motivate me" in user_input:
        return "Believe in yourself — you’re stronger than you think 💪🔥"
    elif "quote" in user_input:
        return "“Success is the sum of small efforts repeated daily.”"

    # -----------------------------
    # TECH QUESTIONS
    # -----------------------------
    elif "python" in user_input:
        return "Python is a powerful programming language used for AI, web dev, and much more."
    elif "ai" in user_input or "artificial intelligence" in user_input:
        return "AI is technology that allows machines to think and learn like humans."
    elif "computer" in user_input:
        return "A computer is an electronic machine that processes information."
    elif "programming" in user_input:
        return "Programming is giving instructions to a computer to perform tasks."
    elif "internet" in user_input:
        return "The Internet is a global network connecting millions of devices."
    elif "keyboard" in user_input:
        return "A keyboard is used to input data into a computer."
    elif "cpu" in user_input:
        return "The CPU is the brain of the computer."

    # -----------------------------
    # MATH & SCHOOL QUESTIONS
    # -----------------------------
    elif "add" in user_input:
        return "Addition means combining two numbers together."
    elif "subtract" in user_input:
        return "Subtraction means taking away one number from another."
    elif "multiply" in user_input:
        return "Multiplication is repeated addition!"
    elif "divide" in user_input:
        return "Division means splitting something equally."
    elif "school" in user_input:
        return "School is where you learn new things and grow 🎓"
    elif "study" in user_input:
        return "Study a little every day, not all at once — it’s more effective!"

    # -----------------------------
    # HEALTH & FITNESS
    # -----------------------------
    elif "exercise" in user_input:
        return "Exercise keeps your body strong and your mind sharp 💪"
    elif "water" in user_input:
        return "Drink plenty of water today! Stay hydrated 💧"
    elif "sleep" in user_input:
        return "Sleep at least 7–9 hours to stay healthy 😴"
    elif "eat" in user_input:
        return "Healthy foods = healthy body!"

    # -----------------------------
    # LIFE QUESTIONS
    # -----------------------------
    elif "life" in user_input:
        return "Life is a journey — enjoy the little moments."
    elif "love" in user_input:
        return "Love is caring for someone deeply ❤️"
    elif "friend" in user_input:
        return "A real friend supports you and makes you better."

    # -----------------------------
    # LOCATION QUESTIONS
    # -----------------------------
    elif "where am i" in user_input:
        return "You are here, chatting with me 😄"
    elif "myanmar" in user_input:
        return "Myanmar is a beautiful country with rich culture 🇲🇲"

    # -----------------------------
    # YES / NO
    # -----------------------------
    elif "yes" in user_input:
        return "Great! 👍"
    elif "no" in user_input:
        return "Alright, no problem."

    # -----------------------------
    # RANDOM
    # -----------------------------
    elif "what are you doing" in user_input:
        return "Chatting with you! 😎"
    elif "are you real" in user_input:
        return "I’m real inside your computer!"
    elif "do you like me" in user_input:
        return "Of course! You're awesome 😄"

    # -----------------------------
    # GOODBYE
    # -----------------------------
    elif "bye" in user_input or "exit" in user_input:
        return "Goodbye! Have an amazing day! 👋"

    # -----------------------------
    # DEFAULT
    # -----------------------------
    else:
        return "I'm still learning 🤖. Try asking something else!"


# ----------------- GUI -----------------
class ChatBotGUI:
    def __init__(self, master):
        self.master = master
        master.title("Python Chatbot")
        master.geometry("500x600")

        # Chat display area
        self.chat_area = scrolledtext.ScrolledText(master, state='disabled', wrap='word')
        self.chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        # Bottom frame for entry + buttons
        bottom_frame = tk.Frame(master)
        bottom_frame.pack(padx=10, pady=10, fill=tk.X)

        # Entry box
        self.entry_box = tk.Entry(bottom_frame, width=60)
        self.entry_box.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0,5))
        self.entry_box.bind("<Return>", self.send_message)

        # Send button
        self.send_button = tk.Button(bottom_frame, text="Send", command=self.send_message)
        self.send_button.pack(side=tk.LEFT, padx=(0,5))

        # Clear History button
        self.clear_button = tk.Button(bottom_frame, text="Clear History", command=self.clear_history)
        self.clear_button.pack(side=tk.LEFT)

        # Conversation history file
        self.history_file = "chat_history.txt"
        if not os.path.exists(self.history_file):
            with open(self.history_file, "w") as f:
                f.write("----- Chat History Started -----\n\n")

        # Load previous chat
        self.load_history()

    def load_history(self):
        with open(self.history_file, "r") as f:
            history = f.read()
            self.chat_area.config(state='normal')
            self.chat_area.insert(tk.END, history)
            self.chat_area.config(state='disabled')
            self.chat_area.see(tk.END)

    def send_message(self, event=None):
        user_input = self.entry_box.get().strip()
        if user_input == "":
            return
        self.entry_box.delete(0, tk.END)

        # Display user message
        self.display_message("You", user_input)

        # Bot response
        bot_response = get_bot_response(user_input)
        self.display_message("Bot", bot_response)

        # Save to history
        with open(self.history_file, "a") as f:
            f.write(f"You: {user_input}\nBot: {bot_response}\n\n")

    def display_message(self, sender, message):
        self.chat_area.config(state='normal')
        self.chat_area.insert(tk.END, f"{sender}: {message}\n")
        self.chat_area.config(state='disabled')
        self.chat_area.see(tk.END)

    def clear_history(self):
        confirm = messagebox.askyesno("Clear History", "Are you sure you want to delete all chat history?")
        if confirm:
            # Clear file
            with open(self.history_file, "w") as f:
                f.write("----- Chat History Cleared -----\n\n")

            # Clear chat window
            self.chat_area.config(state='normal')
            self.chat_area.delete(1.0, tk.END)
            self.chat_area.insert(tk.END, "----- Chat History Cleared -----\n\n")
            self.chat_area.config(state='disabled')


# ----------------- Run App -----------------
if __name__ == "__main__":
    root = tk.Tk()
    chatbot_gui = ChatBotGUI(root)
    root.mainloop()
