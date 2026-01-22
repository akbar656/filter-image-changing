import cv2
import numpy as np
import matplotlib.pyplot as plt

#load the image

image = cv2.imread('human.png')

#convert to rgb for displaying matplotlib
image_rgb = cv2.cvtColor(image,cv2.COLOR_BGR2RGB)

#show the original image
plt.imshow(image_rgb)
plt.title("human.png")
plt.show()

#convert to grayscale
gray_image = cv2.cv2Color(image,cv2.COLOR_BGR2GRAY)
plt.imshow(gray_image, cmap='gray')
plt.title("GRAYscale Image")
plt.show()

#crop the image (assuming we want the region from 100:300, 200:400)

cropped_rgb = cv2.cvtColor(cropped_image,cv2_COLOR_BGRRGB)

plt.imshow(cropped_rgb)
plt.title("cropped region")
plt.show()

#rotate the image by 45 degrees
(h, w) = image.shape[:2]
center = (w// 2, h// 2)
M = cv2.warpAFFINE(image, M,(w,h))
rotated = cv2.cvtColor(rotated, cv2.COLOR_BGR2RGB)

plt.imshow(rotated_rgb)

plt.title("rotated image")

plt.show()


#increase the brightness by adding 50 to all pixel values

brightness_matrix = np.ones(image.shape, dtype="unit8") *50

brighter = cv2.add(imagex, brightness_matrix)

brighter = cv2.add(image, brightness_matrix)

brighter_rgb = cv2.cvtColor(brighter, cv2.COLOR_BGR2RGB)

plt.imshow(brighter_rgb)
plt.title("Brighter image")
plt.show()


