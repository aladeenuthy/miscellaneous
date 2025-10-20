import cv2
#img = cv2.imread("gambino.jpg", 0)  # reading an image file
#resized = cv2.resize(img, (600, 500))  # resizing an image
#cv2.imshow("Gambino", resized)  # displaying image in a window
#cv2.waitKey(2000)  # delay time image take to close
#cv2.destroyAllWindows()

img = cv2.imread("../html/gambino.JPG")
cv2.imshow("Gambino", img)
k = cv2.waitKey(0)  # saves ascii code of input from keyboard
if k == ord("c"):
    cv2.imwrite("color.JPG", img)
    print("Image saved as colored image")
    cv2.destroyAllWindows()
elif k == ord("g"):
    cv2.imwrite("../gray.JPG", cv2.imread("html/gambino.JPG", 0))
    print("Image saved as B&W image")
    cv2.destroyAllWindows()
