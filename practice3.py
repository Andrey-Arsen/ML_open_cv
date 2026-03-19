import cv2
rows=int(input('rows: '))
columns=int(input('coloumns: '))


height=720
width=1280
cam=cv2.VideoCapture(0, cv2.CAP_DSHOW)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cam.set(cv2.CAP_PROP_FPS, 30)
cam.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))

while True:
    ignore, frame=cam.read()
    frame=cv2.resize(frame,(int(width/columns), int(height/columns)))
    
    for i in range(0, rows):
        for j in range(0, columns):
            name='window '+str(i)+','+str(j)
            cv2.imshow(name, frame)
            cv2.moveWindow(name, int(width/columns)*j, int(height/columns)*i)
    if cv2.waitKey(1) & 0xff == ord('q'):
        break
cam.release()