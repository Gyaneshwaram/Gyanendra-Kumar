from turtle import *
tracer(10)
bgcolor('yellowgreen')
col = ('gray','black','green','gold','blue')
for i in range(270):
        pencolor(col[i%5])
        forward(i*2)
        right(1000)
        hideturtle()
done()
