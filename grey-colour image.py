import cv2

# FIX: Add 'r' before the path to make it a raw string
IMG_PATH = r"C:\Users\dvasa\OneDrive\Pictures\numplate.jpg"

img = cv2.imread(IMG_PATH)

if img is None:
    print("Error: Could not load image! Check the file path.")
    exit()

img = cv2.resize(img, (200,200)) 

cv2.imshow("Original (BGR)", img)
cv2.waitKey(0)  

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imshow("Grayscale", gray)
cv2.waitKey(0)  

small = cv2.resize(img, dsize=(0,0), fx=0.5, fy=0.5)
cv2.imshow("Resized", small)
cv2.waitKey(0)  

cv2.destroyAllWindows()