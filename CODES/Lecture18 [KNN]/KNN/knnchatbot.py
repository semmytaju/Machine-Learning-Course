# Load packages
import json
import numpy as np
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime

# Load data from JSON file
def load_data():
    with open('chatbot_data.json', 'r') as file:
        dataset = json.load(file)["data"]
    return dataset

dataset = load_data()

# Extract questions and answers
questions = [item["question"] for item in dataset]
answers = [item["answer"] for item in dataset]

# Vectorize the questions
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(questions)  # Features
y = np.array(answers)  # Labels

# Train KNN model
knn = KNeighborsClassifier(n_neighbors=1)
knn.fit(X, y)

# Function to get time-based greeting
def get_greeting():
    current_hour = datetime.now().hour
    if 5 <= current_hour < 12:
        return "Good morning!"
    elif 12 <= current_hour < 17:
        return "Good afternoon!"
    elif 17 <= current_hour < 21:
        return "Good evening!"
    else:
        return "Good night!"

# Function to handle time-based responses
def get_time_response(user_input):
    now = datetime.now()
    if "time" in user_input.lower():
        return f"The current time is {now.strftime('%H:%M:%S')}."
    elif "date" in user_input.lower():
        return f"Today's date is {now.strftime('%Y-%m-%d')}."
    return None

# Function to get response from KNN model
def get_response(query):
    # Check for time or date query
    time_response = get_time_response(query)
    if time_response:
        return time_response

    # Use KNN for a general response
    query_vec = vectorizer.transform([query])
    predicted_answer = knn.predict(query_vec)
    return predicted_answer[0]

# Function to calculate accuracy
def get_accuracy(user_input, predicted_answer):
    query_vec = vectorizer.transform([user_input])
    pred_proba = knn.predict_proba(query_vec)
    accuracy = np.max(pred_proba) * 100
    return accuracy

# Build GUI with Tkinter
def on_send(event=None):
    user_input = input_box.get()
    if user_input.strip() == "":
        return

    chat_display.config(state=tk.NORMAL)
    chat_display.insert(tk.END, "User: " + user_input + "\n")
    
    # Get chatbot response
    response = get_response(user_input)
    
    # Get prediction accuracy
    accuracy = get_accuracy(user_input, response)
    
    chat_display.insert(tk.END, "Bot: " + response + "\n\n")
    print(f"Prediction accuracy: {accuracy:.2f}%\n")
    chat_display.config(state=tk.DISABLED)
    input_box.delete(0, tk.END)

# Init & set up UI window
window = tk.Tk()
window.title("KNN Chatbot")
window.resizable(False, False)

# Chat Display
chat_display = scrolledtext.ScrolledText(window, state='disabled', width=50, height=20, bg="light gray", fg="black")
chat_display.grid(row=0, column=0, columnspan=2, padx=10, pady=2)

# Insert greeting
chat_display.config(state=tk.NORMAL)
chat_display.insert(tk.END, f"Bot: {get_greeting()} How can I assist you?\n\n")
chat_display.config(state=tk.DISABLED)

# Input Box
input_box = tk.Entry(window, width=60)
input_box.grid(row=1, column=0, padx=10, pady=10)

# Enter key handler
input_box.bind("<Return>", on_send)

# Send Button
send_button = tk.Button(window, text="Send", command=on_send)
send_button.grid(row=1, column=1, padx=10, pady=10)

# Adjust alignment
input_box.grid(sticky="W")
send_button.grid(sticky="E")

# Start GUI
window.mainloop()
