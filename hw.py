import cv2

img1 = cv2.imread("food.jpeg")
cv2.imshow("fod", img1)
img2 = cv2.imread("morefood.jpeg")
cv2.imshow("fodod", img2)

heavy = cv2.addWeighted(img1, 0.5, img2, 0.5, 0)
cv2.imshow("fodododododof", heavy)

cv2.waitKey(0)
cv2.destroyAllWindows()