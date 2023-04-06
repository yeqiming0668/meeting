from PIL import Image
from PIL import ImageFilter
import numpy as np
import matplotlib.pyplot as plt


im = Image.open('lx.jpg')
print(im.format, im.size, im.mode)#size width, height
im.show()

array = np.asarray(im)
print(array.shape)
#print(array)

box = (10, 10, 250, 250)
region = im.crop(box)
region.show()

size = (128, 128)
resize = im.resize((128, 128))
resize.show()

angle = 45 #逆时针
rotate = im.rotate(angle)
rotate.show()






