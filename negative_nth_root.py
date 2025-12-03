import cv2
import numpy as np

img = cv2.imread('BetterU_hiding_face_girl-removebg-preview.png', 0)

# 1. Digital Negative
negative = 255 - img

# 2. Nth Root (e.g., Square root -> 2nd root)
# Normalize to 0-1, apply root, scale back to 0-255
img_float = img / 255.0
nth_root_img = np.power(img_float, 1/2) * 255
nth_root_img = np.uint8(nth_root_img)

cv2.imshow('Negative', negative)
cv2.imshow('Nth Root', nth_root_img)
cv2.waitKey(0)
cv2.destroyAllWindows()