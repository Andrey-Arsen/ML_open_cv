import cv2 
print(cv2.__version__)
cam=cv2.VideoCapture(0)
while True:
    ignore, frame=cam.read()
    grayFrame=cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    hlsFrame=cv2.cvtColor(frame, cv2.COLOR_RGB2HLS)
    labFrame=cv2.cvtColor(frame, cv2.COLOR_RGB2LAB)
    cv2.imshow('cam1', frame)
    cv2.moveWindow('cam1',0,0)
    
    cv2.imshow('cam2', grayFrame)
    cv2.moveWindow('cam2', 0, 450)
    
    cv2.imshow('cam3', hlsFrame)
    cv2.moveWindow('cam3', 750, 0)
    
    cv2.imshow('cam4', labFrame)
    cv2.moveWindow('cam4', 750, 450)
    if cv2.waitKey(1) & 0xff==ord('q'):
        break
    
cam.release()