import cv2
import os 

#open the image in colour format
pikachu1 = cv2.imread("pikachu.jpg",1)

cv2.imshow("pikachu image",pikachu1)
cv2.waitKey(0)
cv2.destroyAllWindows()

#open the image in greyscale/black and white
greyscale = cv2.imread("pikachu.jpg",0)

cv2.imshow("grey scale pikachu image",greyscale)
cv2.waitKey(0)
cv2.destroyAllWindows()

unchanged = cv2.imread("pikachu.jpg",-1)

cv2.imshow("unchanged pikachu image",unchanged)
cv2.waitKey(0)
cv2.destroyAllWindows()

saveimage = "C:\\Users\\chami\\OneDrive\\Desktop\\OPENCV"
imagename = cv2.imread("pikachu.jpg",1)

cv2.imshow("pikachu",imagename)
cv2.waitKey(0)
cv2.destroyAllWindows()

os.chdir(saveimage)
#save the image 

cv2.imwrite("saved image.jpg",imagename)

rgb = cv2.imread("pikachu.jpg",1)
b,g,r = cv2.split(rgb)
cv2.imshow("blue image",b)
cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.imshow("green image",g)
cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.imshow("red image",r)
cv2.waitKey(0)
cv2.destroyAllWindows()












