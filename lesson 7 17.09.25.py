import cv2


forest=cv2.imread(r"C://Users//olada//OneDrive\Desktop//Opencv//opencvimages//forest image.jpg")
(row,column)=forest.shape[:2]
position=cv2.getRotationMatrix2D((column/2,row/2),45,0.5) #0.5 (zooms in to half size)
result=cv2.warpAffine(forest,position,(column,row))
cv2.imshow("rotated forest",result)

position=cv2.getRotationMatrix2D((column/2,row/2),45,1) #1 (keep as same size)
result=cv2.warpAffine(forest,position,(column,row))
cv2.imshow("rotated forest",result)

position=cv2.getRotationMatrix2D((column/2,row/2),45,2) #2 (zoom out to double the size)
result=cv2.warpAffine(forest,position,(column,row))
cv2.imshow("rotated forest",result)
cv2.waitKey(0)
cv2.destroyAllWindows()

#convert an image from rgb to hsv
import cv2

forest=cv2.imread(r"C://Users//olada//OneDrive\Desktop//Opencv//opencvimages//forest image.jpg")
hsvimg=cv2.cvtColor(forest,cv2.COLOR_BGR2HSV)
cv2.imshow("rgb to hsv",hsvimg)
cv2.waitKey(0)
cv2.destroyAllWindows()

