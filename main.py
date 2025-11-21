from operator import truediv

from canvas import Canvas
from shapes import rectangle,Squares
# get the height and width of canvas
height=int(input("enter height of the canvas"))
width=int(input("enter width of the canvas"))
#dictionary of color codes
color= {"white" :(255,255,255),"black":(0,0,0)}
canvas_color=input("enter canvas_color (white or black)")

#create a canvas with a user data
canvas=Canvas(height=height,width=width,color=color[canvas_color])


while True:
    shape_type=input("enter shape type (rectangle or Squares)? Or else enter quit to quit")
    #for rectangle
    if shape_type == "rectangle":
        rec_x=int(input("enter x coordinate of the rectangle"))
        rec_y=int(input("enter y coordinate of the rectangle"))
        rec_width=int(input("enter width of the rectangle"))
        rec_height=int(input("enter height of the rectangle"))
        red=int(input("How much red should the rectangle have?"))
        green=int(input("How much green should the rectangle have?"))
        blue=int(input("How much blue should the rectangle have?"))
        r1=rectangle(rec_x,rec_y,rec_width,rec_height,color=(red,green,blue))
        r1.draw(canvas)
    #for square
    if shape_type.lower() == "squares":
        square_x=int(input("enter x coordinate of the squares"))
        square_y=int(input("enter y coordinate of the squares"))
        square_side=int(input("enter side of the squares"))
        red=int(input("How much red should the squares have?"))
        green=int(input("How much green should the squares have?"))
        blue=int(input("How much blue should the squares have?"))
        s1=Squares(square_x,square_y,square_side,color=(red,green,blue))
        s1.draw(canvas)

        #if quit is entered
    if shape_type=='quit':
            break

canvas.make('canvas.png')






# canvas = Canvas(100,100,(255,255,255))
# R1=rectangle(1,10,10,100,(25,180,92))
# R1.draw(canvas)
# s1=Squares(x=10,y=10,side=10,color=(25,0,55))
# s1.draw(canvas)
# canvas.make('canvas.png')
