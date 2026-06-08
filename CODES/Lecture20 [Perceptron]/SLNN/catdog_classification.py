# Import Library
import os
import cv2
import numpy as np
from sklearn.neural_network import MLPClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from PIL import Image, ImageTk
import tkinter as tk

# Load data cat & dog
def load_images_from_folder(folder, label):
    images = []
    labels = []
    for filename in os.listdir(folder):
        img_path = os.path.join(folder, filename)
        img = cv2.imread(img_path)
        if img is not None:
            img = cv2.resize(img, (64, 64))  # Resize to 64x64 pixels
            img = img.flatten()  # Flatten the image into a 1D array
            images.append(img)
            labels.append(label)
    return images, labels

# Path dataset kucing dan anjing
cat_images, cat_labels = load_images_from_folder('dataset/cats', 0)  # Label 0 untuk kucing
dog_images, dog_labels = load_images_from_folder('dataset/dogs', 1)  # Label 1 untuk anjing

# join gambar kucing dan anjing
X = np.array(cat_images + dog_images)
y = np.array(cat_labels + dog_labels)

# Normalisasi data
X = X / 255.0

# Training Model Single Layer Neural Network
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Create model Single Layer Neural Network
model = MLPClassifier(hidden_layer_sizes=(100,), max_iter=50, alpha=1e-4,
                      solver='sgd', verbose=10, random_state=1, learning_rate_init=0.1)

# Training model
model.fit(X_train, y_train)

# output predict
y_pred = model.predict(X_test)
print(f'Akurasi: {accuracy_score(y_test, y_pred)}')

# GUI with Tkinter & Camera with OpenCV
class CatDogCameraApp:
    def __init__(self, window, window_title, model):
        self.window = window
        self.window.title(window_title)

        # Disable maximize option
        self.window.resizable(False, False)

        self.model = model
        self.video_source = 0

        # Video Capture
        self.vid = cv2.VideoCapture(self.video_source)

        # Frame layout
        self.frame = tk.Frame(window)
        self.frame.pack(side=tk.TOP, padx=10, pady=10)

        # Canvas menampilkan video
        self.canvas = tk.Canvas(self.frame, width=self.vid.get(cv2.CAP_PROP_FRAME_WIDTH), 
                                       height=self.vid.get(cv2.CAP_PROP_FRAME_HEIGHT))
        self.canvas.grid(row=0, column=0)

        # Frame
        self.bottom_frame = tk.Frame(window)
        self.bottom_frame.pack(side=tk.TOP, padx=10, pady=10)

        # Button
        self.btn_snapshot = tk.Button(self.bottom_frame, text="Take Picture", 
                                        font=("Arial", 12), command=self.snapshot, width=20, height=5)
        self.btn_snapshot.grid(row=0, column=0, padx=10)

        # Frame output
        self.output_frame = tk.Frame(self.bottom_frame)
        self.output_frame.grid(row=0, column=1, sticky=tk.W)  # Use sticky to align to the left
        self.label = tk.Label(self.output_frame, text="", font=("Arial", 24))
        self.label.pack()

        # Label probabilitas
        self.probability_label = tk.Label(self.output_frame, text="", font=("Arial", 14))
        self.probability_label.pack()

        self.update()
        self.window.mainloop()

    def snapshot(self):
        ret, frame = self.vid.read()
        if ret:
            img = cv2.resize(frame, (64, 64))  # Resize frame ke ukuran dataset
            img = img.flatten().reshape(1, -1) / 255.0  # Flatten and normalize
            prediction = self.model.predict(img)
            probabilities = self.model.predict_proba(img)  # Probabilitas prediksi
            
            # probabilitas dalam format persentase
            prob_cat = probabilities[0][0] * 100
            prob_dog = probabilities[0][1] * 100

            # Hasil prediksi dengan probabilitas lebih dari 57%
            threshold = 57
            if prob_cat > threshold:
                self.label.config(text="Kucing")
            elif prob_dog > threshold:
                self.label.config(text="Anjing")
            else:
                self.label.config(text="Tidak Dikenali")

            self.probability_label.config(text=f"Kucing: {prob_cat:.2f}%  |  Anjing: {prob_dog:.2f}%")

    def update(self):
        ret, frame = self.vid.read()
        if ret:
            self.photo = ImageTk.PhotoImage(image=Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)))
            self.canvas.create_image(0, 0, image=self.photo, anchor=tk.NW)
        self.window.after(10, self.update)

    def __del__(self):
        if self.vid.isOpened():
            self.vid.release()

# Tkinter
window = tk.Tk()
app = CatDogCameraApp(window, "Cat & Dog Classification", model)
