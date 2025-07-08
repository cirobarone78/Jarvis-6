# import cv2
#
# # Load the known face image
# known_face_image = cv2.imread("known_face.jpg")
# # Convert the known face image to grayscale
# known_face_gray = cv2.cvtColor(known_face_image, cv2.COLOR_BGR2GRAY)
#
# # Load the pre-trained Haar cascade for face detection
# face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
#
# # Initialize the video capture
# cap = cv2.VideoCapture(0)
#
# # Initialize variables
# locked = True
#
# while locked:  # Modified: loop runs while locked is True
#     # Capture frame-by-frame
#     ret, frame = cap.read()
#
#     # Convert the frame to grayscale
#     gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
#
#     # Detect faces in the frame
#     faces = face_cascade.detectMultiScale(gray_frame, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
#
#     for (x, y, w, h) in faces:
#         # Extract the face region from the frame
#         face_roi = gray_frame[y:y+h, x:x+w]
#
#         # Resize the face region to match the size of the known face image
#         face_roi_resized = cv2.resize(face_roi, (known_face_gray.shape[1], known_face_gray.shape[0]))
#
#         # Compare the face region with the known face using normalized cross-correlation (template matching)
#         match = cv2.matchTemplate(face_roi_resized, known_face_gray, cv2.TM_CCOEFF_NORMED)
#         match_loc = cv2.minMaxLoc(match)[1]
#
#         # If the match score is above a certain threshold, consider the face recognized
#         if match_loc > 0.8:
#             locked = False  # Modified: Unlock the app by setting locked to False
#             print("Face recognized. App unlocked.")
#             break  # Modified: Break out of the inner loop when face is recognized
#
#     # Draw rectangles around the detected faces
#     for (x, y, w, h) in faces:
#         cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
#
#     # Display the resulting frame
#     cv2.imshow('Face Recognition', frame)
#
#     # Check if the user pressed the 'q' key to quit
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break
#
# # Release the video capture and close all OpenCV windows
# cap.release()
# cv2.destroyAllWindows()

'''import cv2
import os

# Load pre-trained face recognition model
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Function to recognize faces
def recognize_faces(image, captured_image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5, minSize=(30, 30))

    for (x, y, w, h) in faces:
        face_roi = gray[y:y+h, x:x+w]
        captured_face_resized = cv2.resize(captured_image, (w, h))  # Resize captured face to match detected face size
        face_roi_resized = cv2.resize(face_roi, (w, h))  # Resize detected face to match captured face size
        difference = cv2.norm(face_roi_resized, captured_face_resized, cv2.NORM_L2)
        if difference < 1000:
            print("App unlocked")
            return True
    print("Face not recognized")
    return False


# Initialize camera
cap = cv2.VideoCapture(0)

# Capture an image
def capture_image():
    ret, frame = cap.read()
    if ret:
        cv2.imwrite("captured_image.jpg", frame)
        print("Image captured")

while True:
    ret, frame = cap.read()

    # Show live camera feed
    cv2.imshow('Camera Feed', frame)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

    # Capture image if 'c' is pressed
    if cv2.waitKey(1) & 0xFF == ord('c'):
        capture_image()

    # Recognize faces if 'u' is pressed
    if cv2.waitKey(1) & 0xFF == ord('u'):
        if os.path.exists("captured_image.jpg"):
            captured_image = cv2.imread("captured_image.jpg", cv2.IMREAD_GRAYSCALE)
            if recognize_faces(frame, captured_image):
                break
        else:
            print("No captured image found")

# Release camera and close windows
cap.release()
cv2.destroyAllWindows()'''


#Tkinter using Fsce Recognition library

# import tkinter as tk
# from tkinter import messagebox
# import cv2
# import os
# import numpy as np
# import face_recognition
#
# class FaceRecognitionApp:
#     def __init__(self, master):
#         self.master = master
#         self.master.title("Face Recognition App")
#
#         self.new_user_button = tk.Button(master, text="New User", command=self.capture_image)
#         self.new_user_button.pack()
#
#         self.login_button = tk.Button(master, text="Login", command=self.login)
#         self.login_button.pack()
#
#     def capture_image(self):
#         face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
#
#         cam = cv2.VideoCapture(0)
#         while True:
#             ret, frame = cam.read()
#             if not ret:
#                 break
#
#             gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
#             faces = face_cascade.detectMultiScale(gray, 1.3, 5)
#
#             for (x, y, w, h) in faces:
#                 cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
#                 roi_gray = gray[y:y + h, x:x + w]
#                 roi_color = frame[y:y + h, x:x + w]
#
#             cv2.imshow('Capture Image', frame)
#             if cv2.waitKey(1) & 0xFF == ord('q'):
#                 if len(faces) == 1:
#                     cv2.imwrite('captured_image.jpg', frame)
#                     messagebox.showinfo("Success", "Image Captured Successfully!")
#                     cam.release()
#                     cv2.destroyAllWindows()
#                     return
#                 else:
#                     messagebox.showerror("Error", "Please make sure your face is clearly visible in the camera!")
#                     cam.release()
#                     cv2.destroyAllWindows()
#                     return
#
#     def login(self):
#         if not os.path.exists('captured_image.jpg'):
#             messagebox.showerror("Error", "No image available. Please capture an image first!")
#             return
#
#         known_image = face_recognition.load_image_file("captured_image.jpg")
#         known_encoding = face_recognition.face_encodings(known_image)[0]
#
#         cam = cv2.VideoCapture(0)
#         while True:
#             ret, frame = cam.read()
#             if not ret:
#                 break
#
#             face_locations = face_recognition.face_locations(frame)
#             if len(face_locations) == 1:
#                 face_encodings = face_recognition.face_encodings(frame, face_locations)[0]
#
#                 matches = face_recognition.compare_faces([known_encoding], face_encodings)
#                 if True in matches:
#                     messagebox.showinfo("Success", "Login Successful!")
#                     cam.release()
#                     cv2.destroyAllWindows()
#                     return
#
#             cv2.imshow('Login', frame)
#             if cv2.waitKey(1) & 0xFF == ord('q'):
#                 break
#
#         messagebox.showerror("Error", "Failed to recognize face!")
#         cam.release()
#         cv2.destroyAllWindows()
#
#
# def main():
#     root = tk.Tk()
#     app = FaceRecognitionApp(root)
#     root.mainloop()
#
#
# if __name__ == "__main__":
#     main()


import tkinter as tk
from tkinter import messagebox
import cv2
import os

class FaceRecognitionApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Face Recognition App")

        self.new_user_button = tk.Button(master, text="New User", command=self.capture_image)
        self.new_user_button.pack()

        self.login_button = tk.Button(master, text="Login", command=self.login)
        self.login_button.pack()

    def capture_image(self):
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

        cam = cv2.VideoCapture(0)
        while True:
            ret, frame = cam.read()
            if not ret:
                break

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, 1.3, 5)

            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
                roi_gray = gray[y:y + h, x:x + w]
                roi_color = frame[y:y + h, x:x + w]

                # Save only the detected face
                cv2.imwrite('captured_image.jpg', roi_color)

            cv2.imshow('Capture Image', frame)
            key = cv2.waitKey(1)
            if key == ord('q'):
                break
            elif key == ord('c'):
                if len(faces) == 1:
                    messagebox.showinfo("Success", "Image Captured Successfully!")
                    cam.release()
                    cv2.destroyAllWindows()
                    return
                else:
                    messagebox.showerror("Error", "Please make sure your face is clearly visible in the camera!")
                    cam.release()
                    cv2.destroyAllWindows()
                    return


    def histogram_distance(self, image1, image2):
        hist1 = cv2.calcHist([image1], [0], None, [256], [0, 256])
        hist2 = cv2.calcHist([image2], [0], None, [256], [0, 256])
        return cv2.compareHist(hist1, hist2, cv2.HISTCMP_CORREL)

    def login(self):
        if not os.path.exists('captured_image.jpg'):
            messagebox.showerror("Error", "No image available. Please capture an image first!")
            return

        known_image = cv2.imread("captured_image.jpg", cv2.IMREAD_GRAYSCALE)

        cam = cv2.VideoCapture(0)
        while True:
            ret, frame = cam.read()
            if not ret:
                break

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
            faces = face_cascade.detectMultiScale(gray, 1.3, 5)

            if len(faces) == 1:
                (x, y, w, h) = faces[0]
                roi_gray = gray[y:y + h, x:x + w]
                roi_gray_resized = cv2.resize(roi_gray, (known_image.shape[1], known_image.shape[0]))

                similarity = self.histogram_distance(known_image, roi_gray_resized)
                if similarity > 0.8:
                    print("Similarity:", similarity)
                    print("Login Successful!")
                    cam.release()
                    cv2.destroyAllWindows()
                    return
                else:
                    print("Similarity:", similarity)


            cv2.imshow('Login', frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        messagebox.showerror("Error", "Failed to recognize face!")
        cam.release()
        cv2.destroyAllWindows()

def main():
    root = tk.Tk()
    app = FaceRecognitionApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()


