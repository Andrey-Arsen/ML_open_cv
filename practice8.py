import cv2
evt=0
def mouseClick(event,x,y,flags,params):
    global evt
    global pnt
    if event==cv2.EVENT_LBUTTONDOWN:
        print('Mouse Event Was ', event)
        print('at Position ',x, y)
        evt=event
        pnt=(x,y)
    if event==cv2.EVENT_LBUTTONUP:
        print('Mouse Event Was ', event)
        print('at Position ',x, y)
        evt=event
        pnt=(x,y)
    if event==cv2.EVENT_RBUTTONUP:
        print('Right Button up ', event)
        evt=event
        pnt=(x,y)
height=360
width=480
cam=cv2.VideoCapture(0, cv2.CAP_DSHOW)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cam.set(cv2.CAP_PROP_FPS, 30)
cam.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))
cv2.namedWindow('my cam')
cv2.setMouseCallback('my cam',mouseClick)
while True:
    ignore, frame = cam.read()
    if evt==1 or evt==4:
        cv2.circle(frame, pnt, 30, (255,0,0), 2)
    cv2.imshow('my cam', frame)
    cv2.moveWindow('my cam', 0,0)
    if cv2.waitKey(1) & 0xff == ord('q'):
        break
cam.release()
