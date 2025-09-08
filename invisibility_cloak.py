import cv2
import numpy as np
import time

# Initialize the camera
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

# Give the camera a moment to warm up
time.sleep(2)
background = 0

# Capture a clean background
print("Background capture started. Please step out of the frame.")
for i in range(60):
    ret, background = cap.read()
    if not ret:
        continue
    background = np.flip(background, axis=1)

print("Background captured ✅")
print("Please step back into the frame wearing the red cloak.")

# Start the main loop
while cap.isOpened():
    ret, img = cap.read()
    if not ret:
        break
    
    # Flip the image horizontally for a mirror effect
    img = np.flip(img, axis=1)
    
    # Convert to HSV color space for better color detection
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    
    # Define color ranges for red
    lower_red1 = np.array([0, 120, 70])
    upper_red1 = np.array([10, 255, 255])
    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    
    lower_red2 = np.array([170, 120, 70])
    upper_red2 = np.array([180, 255, 255])
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
    
    # Combine the masks
    mask = mask1 + mask2
    
    # Apply morphological operations to remove noise
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8), iterations=2)
    mask = cv2.dilate(mask, np.ones((3, 3), np.uint8), iterations=1)
    
    # Create an inverse mask
    mask_inv = cv2.bitwise_not(mask)
    
    # Use the masks to combine the background and the current frame
    res1 = cv2.bitwise_and(background, background, mask=mask)
    res2 = cv2.bitwise_and(img, img, mask=mask_inv)
    final_output = cv2.addWeighted(res1, 1, res2, 1, 0)
    
    # Display the result
    cv2.imshow("🪄 Invisibility Cloak", final_output)
    
    # Exit when the ESC key is pressed
    if cv2.waitKey(1) == 27:
        break

# Clean up
cap.release()
cv2.destroyAllWindows()