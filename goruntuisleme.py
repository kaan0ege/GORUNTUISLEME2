import cv2
import numpy as np
resim=cv2.imread("pist.jpg")
cv2.imshow("resim",resim)
resim2=cv2.cvtColor(resim,cv2.COLOR_BGR2HSV)
cv2.imshow("resim2",resim2)
alt=np.array([6,20,120])
ust=np.array([26,80,200])
resim3=cv2.inRange(resim2,alt,ust)
cv2.imshow("resim3",resim3)
resim4=cv2.bitwise_and(resim2,resim2,mask=resim3)
cv2.imshow("resim4",resim4)



cv2.waitKey()