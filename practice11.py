import cv2
def callback1(val):
    global x
    x=val
def callback2(val):
    global y
    y=val
def callback3(val):
    width=val
    height=int(width*9/16)
    cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
    cam.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
width=640
height=360
x=0
y=0
cam=cv2.VideoCapture(0, cv2.CAP_DSHOW)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
cam.set(cv2.CAP_PROP_FPS, 30)
cam.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))
cv2.namedWindow('trackbar')
cv2.moveWindow('trackbar', width, 0)
cv2.resizeWindow('trackbar', 400, 160)
cv2.createTrackbar('x', 'trackbar', 0,2000, callback1)
cv2.createTrackbar('y', 'trackbar', 0,1000, callback2)
cv2.createTrackbar('width', 'trackbar', width,1920, callback3)
while True:
    ignore, frame = cam.read()
    cv2.imshow('my cam', frame)
    cv2.moveWindow('my cam', x,y)
    if cv2.waitKey(1) & 0xff == ord('q'):
        break
cam.release()