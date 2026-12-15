import numpy as np
import cv2 as cv

capture = cv.VideoCapture(0)

if not capture.isOpened():
    print("Unable to open capture")
    exit()
while True:
    ret, frame = capture.read()         #ret is a bool which returns true when it gets valid frame, frame is the image as np array

    if not ret:
        print("Frame not recived")
        break

    frame = cv.flip(frame, 1)           # mirror 
    colour = cv.cvtColor(frame, cv.COLOR_BGR2RGB)   #pass this to Mediapipe as it expecxts rgb
    cv.imshow("Camera", frame)          # show the original BGR frame to display proper colours
    if cv.waitKey(1) == ord('q'):       #if q key is pressed, stop. Also helps refresh the window
        break

capture.release()
cv.destroyAllWindows()