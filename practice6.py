import cv2
import time
height=360
width=640
cam=cv2.VideoCapture(0)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
cam.set(cv2.CAP_PROP_FPS, 30)
cam.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))
myText='hello'
tLast=time.time()
fpsFILT=30
time.sleep(.1)
while True:
    dT=time.time()-tLast
    tLast=time.time()
    fps=1/dT
    fpsFILT=fpsFILT*.99+fps*.01
    print(fps)
    ignore, frame=cam.read()
    frame[140:220, 250:390]=(240,0,0)
    cv2.rectangle(frame,(250,140),(390,220),(0,250,0),4)
    cv2.circle(frame,(320,180),25,(0,0,0),-1)
    cv2.putText(frame, myText,(120,60),cv2.FONT_HERSHEY_COMPLEX,2,(255,0,0),2)
    cv2.rectangle(frame, (0,0),(120,40),(255,0,255),-1)
    cv2.putText(frame,str(int(fpsFILT))+' fps',(0,25),cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),1)
    cv2.imshow('window', frame)
    cv2.moveWindow('window', 0,0)
    if cv2.waitKey(1) & 0xff==ord('q'):
        break
cam.release()