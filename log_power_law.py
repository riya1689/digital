import cv2
import numpy as np

img = cv2.imread('BetterU_hidingFace.png', 0)

if img is None:
    print("Error: Could not read image.")
else:
   
    img_float = np.float32(img)

    # Log Transform
    # Use img_float instead of img
    c = 255 / np.log(1 + np.max(img_float)) 
    log_img = c * (np.log(img_float + 1))
    
    # Convert back to uint8 for display
    log_img = np.array(log_img, dtype=np.uint8)
    # --- FIX ENDS HERE ---

    # Power Law (Gamma)
    gamma = 2.0 
    # This line worked before because division (/ 255) auto-converts to float
    power_img = np.array(255 * (img / 255) ** gamma, dtype='uint8')

    cv2.imshow('Log', log_img)
    cv2.imshow('Power Law', power_img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()