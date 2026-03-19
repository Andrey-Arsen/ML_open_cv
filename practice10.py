import cv2
def callback(val):
    global xPos
    print('xPos: ',val)
    xPos=val
def callback2(val):
    global yPos
    print('yPos: ',val)
    yPos=val
def callback3(val):
    global Rad
    print('R: ',val)
    Rad=val
def callback4(val):
    global thick
    print('R: ',val)
    thick=val
width=640
height=360
Rad=25
xPos=320
yPos=180
thick=2
cam=cv2.VideoCapture(0, cv2.CAP_DSHOW)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
cam.set(cv2.CAP_PROP_FPS, 30)
cam.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))
cv2.namedWindow('Trackbar')
cv2.resizeWindow('Trackbar',400,170)
cv2.moveWindow('Trackbar',width, 0)
cv2.createTrackbar('xPos','Trackbar',xPos,640,callback)
cv2.createTrackbar('yPos','Trackbar',yPos,340,callback2)
cv2.createTrackbar('R', 'Trackbar', Rad, 400, callback3)
cv2.createTrackbar('Thick', 'Trackbar', thick, 50, callback4)
while True:
    ignore, frame = cam.read()
    if thick==0:
        thick=-1
    cv2.circle(frame,(xPos, yPos), Rad, (255,0,0), thick)
    cv2.imshow('my cam', frame)
    cv2.moveWindow('my cam', 0,0)
    if cv2.waitKey(1) & 0xff == ord('q'):
        break
cam.release()