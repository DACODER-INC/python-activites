import cv2
import numpy as np
import matplotlib.pyplot as plt
image = cv2.imread(r"C:\Users\Navraj- PC\Downloads\meme-emoji-discord-emoji-dank-discord-emoji-funny-laughing-emoji-11553546508lnhqnilidc.png")
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
(h, w) = image.shape[:2]
center = (w//2, h//2)
M = cv2.getRotationMatrix2D(center, 90, 1.0)
rotated = cv2.warpAffine(image, M, (w, h))
rotated_rgb = cv2.cvtColor(rotated, cv2.COLOR_BGR2RGB)
plt.imshow(rotated_rgb)
plt.title('Rotated image')
plt.show()
cropped_image = image[150:350, 250:450]
cropped_rgb = cv2.cvtColor(cropped_image, cv2.COLOR_BGR2RGB)
plt.imshow(cropped_rgb)
plt.title('Cropped region')
plt.show()
bright_matrix = np.ones(image.shape, dtype='uint8') * 70
brighter = cv2.add(image, bright_matrix)
brighter_rgb = cv2.cvtColor(brighter, cv2.COLOR_BGR2RGB)
plt.imshow(brighter_rgb)
plt.title('Brighter image')
plt.show()