import cv2
original_img1= cv2.imread('BetterU_hidingFace.png')
gray_img1= cv2.imread('BetterU_hidingFace.png', 0)

sec_original_img = cv2.imread('BetterU_hiding_face_girl-removebg-preview.png')
gray_img2 = cv2.imread('BetterU_hiding_face_girl-removebg-preview.png',0)

gray_img2 = cv2.resize(gray_img2,(gray_img1.shape[1], gray_img1.shape[0]))

result = cv2.absdiff(gray_img1, gray_img2)
cv2.imshow('Subtraction', result)
cv2.imshow('Original image', original_img1)
cv2.waitKey(0)
cv2.destroyAllWindows()

