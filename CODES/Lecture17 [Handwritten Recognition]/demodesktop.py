# Load Python Packages
import tensorflow as tf
from tensorflow.keras import layers, models
from tkinter import *
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image, ImageOps, ImageDraw  # Import ImageDraw

# Load the MNIST dataset
mnist = tf.keras.datasets.mnist
(x_train, y_train), (x_test, y_test) = mnist.load_data()
x_train, x_test = x_train / 255.0, x_test / 255.0

# Build a simple CNN model
model = models.Sequential([
    layers.Conv2D(32, (3, 3), activation='relu', input_shape=(28, 28, 1)),
    layers.MaxPooling2D((2, 2)),
    layers.Conv2D(64, (3, 3), activation='relu'),
    layers.MaxPooling2D((2, 2)),
    layers.Conv2D(64, (3, 3), activation='relu'),
    layers.Flatten(),
    layers.Dense(64, activation='relu'),
    layers.Dense(10, activation='softmax')
])

# Compile model
model.compile(optimizer='adam',
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])

# Train model
model.fit(x_train[..., np.newaxis], y_train, epochs=5, validation_data=(x_test[..., np.newaxis], y_test))

# Python GUI
class DigitRecognizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Handwritten Digit Recognition")
        self.canvas = Canvas(self.root, width=400, height=400, bg='white')
        self.canvas.grid(row=0, column=0, padx=20, pady=20)
        self.canvas.bind("<B1-Motion>", self.draw_digit)
        
        self.predict_button = Button(self.root, text="Predict", command=self.predict_digit)
        self.predict_button.grid(row=1, column=0)
        
        self.clear_button = Button(self.root, text="Clear", command=self.clear_canvas)
        self.clear_button.grid(row=2, column=0)
        
        self.result_label = Label(self.root, text="Draw a digit and press Predict")
        self.result_label.grid(row=3, column=0)
        
        self.image = Image.new("L", (28, 28), color=255)
        self.draw = ImageDraw.Draw(self.image)  # Create the drawing tool

    def draw_digit(self, event):
        x, y = event.x, event.y
        self.canvas.create_oval(x, y, x + 8, y + 8, fill='black')
        self.draw.ellipse([x//7, y//7, (x+8)//7, (y+8)//7], fill='black')

    def predict_digit(self):
        img = self.image.resize((28, 28))
        img = ImageOps.invert(img)
        img_array = np.array(img)
        img_array = img_array.reshape(1, 28, 28, 1) / 255.0
        
        prediction = model.predict(img_array)
        digit = np.argmax(prediction)
        self.result_label.config(text=f"Predicted digit: {digit}")
        
    def clear_canvas(self):
        self.canvas.delete("all")
        self.image = Image.new("L", (28, 28), color=255)
        self.draw = ImageDraw.Draw(self.image)

# Main loop
root = Tk()
app = DigitRecognizer(root)
root.mainloop()


