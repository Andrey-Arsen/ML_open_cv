import cv2
import numpy as np
evt=0
xPos=0
yPos=0
"""H: Hue (Color type)
S: Saturation (Color purity)
V (Intensity): Brightness
"""
width=640
height=360
cam=cv2.VideoCapture(0, cv2.CAP_DSHOW)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
cam.set(cv2.CAP_PROP_FPS, 30)
cam.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))
while True:
    ignore, frame = cam.read()
    frame2=cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    cv2.imshow('my cam', frame)
    cv2.imshow('my cam2', frame2)
    cv2.moveWindow('my cam', 0,0)
    cv2.moveWindow('my cam2', 640,0)
    
    
    if cv2.waitKey(1) & 0xff == ord('q'):
        break
cam.release()