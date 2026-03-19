import cv2
import numpy as np
evt=0
xPos=0
yPos=0
def mouse(event, x,y, flags, params):
    global evt
    global xPos
    global yPos
    if event==cv2.EVENT_LBUTTONDOWN:
        print(event)
        xPos=x
        yPos=y
        evt=event
    if event==cv2.EVENT_RBUTTONUP:
        evt=event
        print(event)
        xPos=x
        yPos=y
width=640
height=360
cam=cv2.VideoCapture(0, cv2.CAP_DSHOW)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
cam.set(cv2.CAP_PROP_FPS, 30)
cam.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))
cv2.namedWindow('my cam')
cv2.setMouseCallback('my cam', mouse)
while True:
    ignore, frame = cam.read()
    cv2.imshow('my cam', frame)
    cv2.moveWindow('my cam', 0,0)
    if evt==1:
        x=np.zeros([250,250,3], dtype=np.uint8)
        y=cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        clr=y[yPos,xPos]
        print(clr)
        x[:,:]=clr
        cv2.putText(x,str(clr),(0,50), cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,0),1)
        cv2.imshow('color', x)
        cv2.moveWindow('color',width,0)
        evt=0
    if cv2.waitKey(1) & 0xff == ord('q'):
        break
cam.release()