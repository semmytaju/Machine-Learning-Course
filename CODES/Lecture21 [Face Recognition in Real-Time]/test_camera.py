# -*- coding: utf-8 -*-
"""
    Created : Wed Jun 17 05:58:23 2021
    @author : Semmy Wellem Taju
    Desc    : Computer Vision Library
"""

import numpy as np
import cv2
from cv2 import waitKey
from cv2 import destroyAllWindows

cap = cv2.VideoCapture(0)
cap.set(3,640) # set Width
cap.set(4,480) # set Height

while(True):
    # Read webcam
    ret, frame = cap.read()
    
    # Create two frames
    frame = cv2.flip(frame, 1) # Video property 'Rotation'
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY) # Gray color
    
    cv2.imshow('Normal Frame', frame)
    cv2.imshow('GRB Gray Frame', gray)
    
    # Handle key press
    k = cv2.waitKey(30) & 0xff
    if k == 27: # press 'ESC' to quit
        break

# Close capture camera
cap.release()

# Close all windows
cv2.destroyAllWindows()




