import cv2
import numpy as np
board=int(input('board '))
sumSquares=int(input('sumS '))
squareSize=int(board/sumSquares)
dark=(0,0,0)
light=(0,0,255)
nowColor=dark
while True:
    frame=np.zeros([board, board,3], dtype=np.uint8)
    for i in range(0,sumSquares):
        for j in range(0, sumSquares):
            frame[squareSize*i:squareSize*(i+1), squareSize*j:squareSize*(j+1)]=nowColor
            if nowColor==dark:
                nowColor=light
            else:
                nowColor=dark
        if nowColor==dark:
            nowColor=light
        else:
            nowColor=dark
    cv2.imshow('window', frame)
    if cv2.waitKey(1) & 0xff == ord('q'):
        break