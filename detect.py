import cv2

img = cv2.imread("dataset/parking.jpg")

if img is None:
    print("Image not found")
else:
    cv2.imshow("Smart Parking", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
