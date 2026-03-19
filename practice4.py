import cv2
import numpy as np
while True:
    frame=np.zeros([250,250,3], dtype=np.uint8)
    frame[:, 0:125]=(150,100,200)
    frame[:, 125: 250]=(0,255,0)
    cv2.imshow('window', frame)
    if cv2.waitKey(1) & 0xff == ord('q'):
        break
    