import tkinter as tk
from tkinter import messagebox
import random

# Function to determine the winner
def determine_winner(user_choice):
    choices = ['Rock', 'Paper', 'Scissors']
    computer_choice = random.choice(choices)
    
    if user_choice == computer_choice:
        result = "It's a tie!"
    elif (user_choice == 'Rock' and computer_choice == 'Scissors') or \
         (user_choice == 'Paper' and computer_choice == 'Rock') or \
         (user_choice == 'Scissors' and computer_choice == 'Paper'):
        result = "You win!"
    else:
        result = "You lose!"
    
    messagebox.showinfo("Result", f"You chose: {user_choice}\nComputer chose: {computer_choice}\n{result}")

# Function to handle button clicks
def on_button_click(choice):
    determine_winner(choice)

# Initialize the main window
root = tk.Tk()
root.title("Rock-Paper-Scissors")

# Create buttons for Rock, Paper, and Scissors
rock_button = tk.Button(root, text="Rock", command=lambda: on_button_click('Rock'))
paper_button = tk.Button(root, text="Paper", command=lambda: on_button_click('Paper'))
scissors_button = tk.Button(root, text="Scissors", command=lambda: on_button_click('Scissors'))

# Pack the buttons
rock_button.pack(pady=10)
paper_button.pack(pady=10)
scissors_button.pack(pady=10)

# Start the main loop
root.mainloop()
