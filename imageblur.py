import cv2 
import numpy as np


image1 = cv2.imread("apple.jpg")
image2 = cv2.imread("banana.jpg")

# adding two images
addedimage = cv2.addWeighted(image1,0.8,image2,1.0,0)
cv2.imshow("addition of images", addedimage)
cv2.waitKey()
cv2.destroyAllWindows()

#substracting two images

subtractedimage = cv2.subtract(image1,image2)
cv2.imshow("subtracting of images",subtractedimage)
cv2.waitKey()
cv2.destroyAllWindows()

# image resizing

pikachu = cv2.imread("pikachu.jpg")
cv2.imshow("original pikachu image",pikachu)

resized_p = cv2.resize(pikachu,(800,800))
cv2.imshow("resized pikachu image",resized_p)
cv2.waitKey()
cv2.destroyAllWindows()

# erosion-corners are trimmed
kernel = np.ones((5,5),np.uint8)
erosion =  cv2.erode(pikachu,kernel)
cv2.imshow("eroded image of pikachu",erosion)
cv2.waitKey()
cv2.destroyAllWindows()

#blur techniques
#gaussian blur 
g = cv2.GaussianBlur(pikachu,(7,7),0)
cv2.imshow("Gaussian blurred image of pikachu",g)

#median blur
m = cv2.medianBlur(pikachu,5)
cv2.imshow("Median blurred image of pikachu",m)

#bilateral blur 
b = cv2.bilateralFilter(pikachu,9,75,75)
cv2.imshow("Bilateral blurred image of pikachu",b)
cv2.waitKey()
cv2.destroyAllWindows()

















