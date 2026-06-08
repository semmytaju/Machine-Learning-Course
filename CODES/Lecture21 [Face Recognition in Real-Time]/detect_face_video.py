# Import Package
import numpy as np
import cv2

# Set Current Working Directory
work_dir = "D:/UNKLAB CLASSES/UNKLAB TEACHING/CLASS/Computer Vision/CODE/Lecture15";

# Define Video Capture Object
faceCascade = cv2.CascadeClassifier('{0}/cascades/haarcascade_frontalface_default.xml'.format(work_dir))
cap = cv2.VideoCapture(0)
cap.set(3, 640) # set Width
cap.set(4, 480) # set Height

while True:
    # Capture video frame by frame
    ret, img = cap.read()
    img = cv2.flip(img, 1) # Video property 'Rotation'
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Classifier function with very important parameters
    faces = faceCascade.detectMultiScale(gray, scaleFactor=1.2, minNeighbors=5, minSize=(20, 20))
    
    # Mark faces in the image using blue rectangle
    for (x, y, w, h) in faces:
        cv2.rectangle(img, (x,y), (x+w,y+h), (255,0,0), 2)
        roi_gray = gray[y:y+h, x:x+w] # Region of Interest (ROI)
        roi_color = img[y:y+h, x:x+w] # Region of Interest (ROI)
    
        print("x = {0}, y = {1}, w = {2}, h = {3}".format(x, y, w, h));
    
    # Show video
    cv2.imshow('Object Detection Live Streaming',img)
    
    # # Handle ESC key press
    k = cv2.waitKey(30) & 0xff
    if k == 27: # press 'ESC' to quit
        break
 
# Destroy all windows
cap.release()
cv2.destroyAllWindows()