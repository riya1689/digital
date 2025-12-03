import cv2
import numpy as np

img = cv2.imread('BetterU_hiding_face_girl-removebg-preview.png', 0)

# Generate Gaussian noise
mean = 0
std_dev = 50
noise = np.random.normal(mean, std_dev, img.shape).astype('uint8')

# Add noise
noisy_img = cv2.add(img, noise)

cv2.imshow('Original', img)
cv2.imshow('Noisy', noisy_img)
cv2.waitKey(0)
cv2.destroyAllWindows()