import cv2
image = cv2.imread(r"C:\Users\Navraj- PC\Downloads\meme-emoji-discord-emoji-dank-discord-emoji-funny-laughing-emoji-11553546508lnhqnilidc.png")
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
resized_image = cv2.resize(gray_image, (224, 224))
cv2.imshow('Processed Image', resized_image)
key = cv2.waitKey(0)
if key == ord('s') or key == ord('S'):
    cv2.imwrite('random meme resized and is now black and white image.jpg', resized_image)
    print('Image is saved as random meme resized and is now black and white image.jpg')
else:
    print('Image not saved')
cv2.destroyAllWindows()
print(f'Processed Image Dimensions: {resized_image.shape}')
