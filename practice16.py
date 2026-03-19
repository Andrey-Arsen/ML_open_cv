import cv2
import numpy as np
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
cv2.createTrackbar('Hue Low', 'trackbar',58,179,ontrack1)
cv2.createTrackbar('Hue High', 'trackbar',138,179,ontrack2)
cv2.createTrackbar('Hue Low 2', 'trackbar',10,179,ontrack7)
cv2.createTrackbar('Hue High 2', 'trackbar',20,179,ontrack8)
cv2.createTrackbar('Sat Low', 'trackbar',102,255,ontrack3)
cv2.createTrackbar('Sat High', 'trackbar',255,255,ontrack4)
cv2.createTrackbar('Val Low', 'trackbar',198,255,ontrack5)
cv2.createTrackbar('Val High', 'trackbar',255,255,ontrack6)

Xpos=0
Ypos=0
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
    
    contours,junk=cv2.findContours(maskcomp,cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    #cv2.drawContours(frame, contours, -1,(255,0,0),3)
    for contour in contours:
        area=cv2.contourArea(contour)
        if area>=200:
            myContour=[contour]
            #cv2.drawContours(frame,myContour,0,(255,0,0),0)
            x,y,w,h=cv2.boundingRect(contour)
            cv2.rectangle(frame,(x,y),(x+w,y+h),(0,0,255),3)
            Xpos=x
            Ypos=y
            Xpos=int(Xpos/width*1920)
            Ypos=int(Ypos/height*700)
    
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
    cv2.moveWindow('my cam', Xpos,Ypos)
    if cv2.waitKey(1) & 0xff == ord('q'):
        break
cam.release() 