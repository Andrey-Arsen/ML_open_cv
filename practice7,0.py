import cv2
width=640
height=360
cam=cv2.VideoCapture(0, cv2.CAP_DSHOW)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
cam.set(cv2.CAP_PROP_FPS, 30)
cam.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))
while True:
    ignore, frame = cam.read()
    frameROI=frame[150:210, 250:390]
    frameROIGray=cv2.cvtColor(frameROI,cv2.COLOR_BGR2GRAY)
    frameROIbgr=cv2.cvtColor(frameROIGray, cv2.COLOR_GRAY2BGR)
    cv2.imshow('bgrROI', frameROIbgr)
    cv2.moveWindow('bgrROI',650,180)
    frame[0:60,0:140]=frameROIbgr
    cv2.imshow('grayROI', frameROIGray)
    cv2.moveWindow('grayROI',650,90)
    cv2.imshow('ROI', frameROI)
    cv2.moveWindow('ROI', 650,0)
    cv2.imshow('my cam', frame)
    cv2.moveWindow('my cam', 0,0)
    if cv2.waitKey(1) & 0xff == ord('q'):
        break
cam.release()