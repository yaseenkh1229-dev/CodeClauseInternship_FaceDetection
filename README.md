# Face Detection using OpenCV (Python)

## 📌 Project Overview
This project implements a simple face detection system using Python and OpenCV.  
It detects human faces in an image and highlights them using bounding boxes.

The project uses a pre-trained Haar Cascade classifier to perform face detection.

---

## 🛠️ Technologies Used
- Python 3.11
- OpenCV
- NumPy

---

## 📂 Project Structure
image-recognition-opencv/
│
├── images/
│ └── test.png
├── face_detection.py
├── haarcascade_frontalface_default.xml
├── requirements.txt
└── README.md



---

## ▶️ How to Run the Project

1. Clone or download the project.
2. Install dependencies:
pip install -r requirements.txt
3. Place an image inside the `images` folder and name it `test.png`.
4. Run the program:
py -3.11 face_detection.py




---

## 📊 Output
- Detects faces in the input image
- Draws bounding boxes around detected faces
- Displays the total number of faces detected

---

## ⚠️ Notes
- Works best with clear, front-facing human faces.
- Detection accuracy may vary based on lighting and image quality.

---

## 👤 Author
Yaseen 