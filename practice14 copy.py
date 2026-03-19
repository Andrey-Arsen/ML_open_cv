import cv2
import numpy as np
import serial
import time

arduino = serial.Serial('COM6', 9600, timeout=1)
time.sleep(2)

current_task = None

def send_command(command):
    global current_task
    if current_task is None:
        arduino.write(command.encode())
        current_task = command

def ontrack1(val):
    global hl 
    hl=val
    print('hl ',hl)
def ontrack2(val):
    global hh 
    hh=val
    print('hh ',hh)
def ontrack3(val):
    global sl 
    sl=val
    print('sl ',sl)
def ontrack4(val):
    global sh 
    sh=val
    print('sh ',sh)
def ontrack5(val):
    global vl 
    vl=val
    print('vl ',vl)
def ontrack6(val):
    global vh 
    vh=val
    print('vh ',vh)
    
def ontrack7(val):
    global hl2
    hl2=val
    print('hl2',hl2)
def ontrack8(val):
    global hh2 
    hh2=val
    print('hh2',hh2)
    
width=640
height=360
cam=cv2.VideoCapture(0, cv2.CAP_DSHOW)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
cam.set(cv2.CAP_PROP_FPS, 30)
cam.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))
cv2.namedWindow('trackbar')
cv2.moveWindow('trackbar', width, 0)
cv2.resizeWindow('trackbar', 300, 300)
hl=10
hh=20
hl2 = 10
hh2 = 20
sl=10
sh=250
vl=10
vh=250
cv2.createTrackbar('Hue Low', 'trackbar',49,179,ontrack1)
cv2.createTrackbar('Hue High', 'trackbar',179,179,ontrack2)
cv2.createTrackbar('Hue Low 2', 'trackbar',10,179,ontrack7)
cv2.createTrackbar('Hue High 2', 'trackbar',51,179,ontrack8)
cv2.createTrackbar('Sat Low', 'trackbar',118,255,ontrack3)
cv2.createTrackbar('Sat High', 'trackbar',255,255,ontrack4)
cv2.createTrackbar('Val Low', 'trackbar',140,255,ontrack5)
cv2.createTrackbar('Val High', 'trackbar',255,255,ontrack6)
while True:
    ignore, frame = cam.read()
    frameHSV=cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lowerBound=np.array([hl,sl,vl])
    upperBound=np.array([hh,sh,vh])
    lowerBound2=np.array([hl2,sl,vl])
    upperBound2=np.array([hh2,sh,vh])
    
    mymask=cv2.inRange(frameHSV, lowerBound, upperBound)
    mymask2=cv2.inRange(frameHSV, lowerBound2, upperBound2)
    maskcomp=mymask | mymask2
    #maskcomp=cv2.add(mymask,mymask)
    object=cv2.bitwise_and(frame,frame, mask=maskcomp)
    objectsmall=cv2.resize(object,(int(width/2),int(height/2)))
    cv2.imshow('object', objectsmall)
    cv2.moveWindow('object',int(width/2), int(height))
    masksmall=cv2.resize(mymask,(int(width/2),int(height/2)))
    cv2.imshow('masksmall', masksmall)
    cv2.moveWindow('masksmall',0,height)
    masksmall2=cv2.resize(mymask2,(int(width/2),int(height/2)))
    cv2.imshow('masksmall2', masksmall2)
    cv2.moveWindow('masksmall2',0,height+int(height/2)+30)
    
    cv2.imshow('my cam', frame)
    cv2.moveWindow('my cam', 0,0)
    
    center_x=masksmall.shape[1]//2
    center_y=masksmall.shape[0]//2
    
    center_x2=masksmall2.shape[1]//2
    center_y2=masksmall2.shape[0]//2
    
        
    if current_task is None:
        if masksmall[center_y, center_x]==255:
            send_command('R')
        elif masksmall2[center_y2, center_x2]==255:
            send_command('Y')

    if arduino.in_waiting > 0:
        response = arduino.readline().decode().strip()
        if response == "Done":
            current_task = None 
    
    if cv2.waitKey(1) & 0xff == ord('q'):
        break
cam.release() 
cv2.destroyAllWindows()
arduino.close()