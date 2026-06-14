import cv2  
import matplotlib.pyplot as plt
image = cv2.imread('abc.jpg')
if image is  None:
    print("Error:Could not load image.")
    exit()
image_rgb = cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
cv2.rectangle(image_rgb,
              (50,50),
              (250,200),
              (255,0,0),
              3)
center = (350,50)
radius = 50
color = (255,0,0)
thickness = 3
cv2.circle(image_rgb,center,radius,color,thickness)
plt.figure(figsize=(8,6))
plt.imshow(image_rgb)
plt.title("Image with Circle")
plt.imshow(image_rgb)
plt.axis('off')
plt.title('Image with Rectangle')
start_point = (300,200)
end_point = (600,500)
color = (255,0,0)
thickness = 5
cv2.line(image_rgb,start_point,end_point,color,thickness)
plt.figure(figsize = (8,6))
plt.imshow(image_rgb)
plt.title("Image with Line")
plt.show()