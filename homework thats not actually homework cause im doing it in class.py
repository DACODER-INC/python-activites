import cv2
image = cv2.imread(r"C:\Users\Navraj- PC\Downloads\meme-emoji-discord-emoji-dank-discord-emoji-funny-laughing-emoji-11553546508lnhqnilidc.png")
resized_image = cv2.resize(image, (80, 80))
re_resized_image = cv2.resize(image, (90, 90))
re_re_resized_image = cv2.resize(image, (100, 100))
cv2.imshow('80x80 Image', resized_image)
cv2.imshow('90x90 Image', re_resized_image)
cv2.imshow('100x100 Image', re_re_resized_image)
key = cv2.waitKey(0)
if key == ord('s') or key == ord('S'):
    cv2.imwrite('resized_image.jpg', resized_image)
    cv2.imwrite('re_resized_image.jpg', re_resized_image)
    cv2.imwrite('re_re_resized_image.jpg', re_re_resized_image)
    print('All resized images have been saved')
    cv2.destroyAllWindows()
else:
    print('Image not saved')
    cv2.destroyAllWindows()

print(f'Resized Images Dimensions in order: {resized_image.shape}, {re_resized_image.shape}, {re_re_resized_image.shape}')