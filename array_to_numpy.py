from PIL import Image
import numpy as np

data=np.zeros((5,4,3,),dtype=np.uint8)
data[:]=[255,255,0]
print(data)
data[1:3]=[255,0,255]
img=Image.fromarray(data,'RGB')
img.save('canvas.png')
