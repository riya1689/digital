import cv2
original_img = cv2.imread('BetterU_hidingFace.png')
gray_image = cv2.imread('BetterU_hidingFace.png',0)
if original_img is None and gray_image is None:
    print("Could not load image")
else:
    cv2.imwrite('output.png', gray_image)
    cv2.imshow('Original image', original_img)
    cv2.imshow('Gray Scale', gray_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

