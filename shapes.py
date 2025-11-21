class Squares:
    def __init__(self,x,y,side,color):
        self.x=x
        self.y=y
        self.side=side
        self.color=color

    def draw(self,canvas):
        canvas.data[self.x:self.x + self.side, self.y:self.y + self.side] = self.color

class rectangle:
    def __init__(self,x,y,height,width,color):
        self.height=height
        self.width=width
        self.color=color
        self.x=x
        self.y=y

    def draw(self,canvas):
        canvas.data[self.x:self.x+self.height,self.y:self.y+self.width]=self.color