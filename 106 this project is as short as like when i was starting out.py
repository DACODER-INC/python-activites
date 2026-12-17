import cv2
image = cv2.imread(r"C:\Users\Navraj- PC\Downloads\meme-emoji-discord-emoji-dank-discord-emoji-funny-laughing-emoji-11553546508lnhqnilidc.png")
cv2.namedWindow('Loaded Image', cv2.WINDOW_NORMAL)
cv2.resizeWindow('Loaded Image', 1080, 500)
cv2.imshow('Loaded Image', image)
cv2.waitKey(0)
cv2.destroyAllWindows()
print(f'Image Dimensions: {image.shape}')