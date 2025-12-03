import cv2
# Removed matplotlib because it was causing errors

# Read the image
img = cv2.imread('BetterU_question_bg.jpg', 0)

if img is None:
    print("Error: Could not read image. Make sure 'low_contrast.jpg' is in the same folder.")
else:
    # 1. Perform Histogram Equalization
    equ = cv2.equalizeHist(img)

    # 2. Display the images (This is the required part)
    cv2.imshow('Original', img)
    cv2.imshow('Equalized Image', equ)

    # Wait for a key press to close
    cv2.waitKey(0)
    cv2.destroyAllWindows()