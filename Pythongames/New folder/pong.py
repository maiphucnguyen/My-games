import turtle
import time
import random

sc = turtle.Screen()
sc.title('Pong Game')
sc.bgcolor('white')
sc.setup(width=1000,height=600)

lp = turtle.Turtle()
lp.color('red')
lp.speed(0)
lp.shape('square')
lp.shapesize(stretch_wid = 6, stretch_len = 0.5)
lp.penup()
lp.goto(-400,0)

rp = turtle.Turtle()
rp.color('blue')
rp.speed(0)
rp.shape('square')
rp.shapesize(stretch_wid = 6, stretch_len = 0.5)
rp.penup()
rp.goto(400,0)

c = turtle.Turtle()
c.color("#3B9011")
c.speed(0)
c.shape('circle')
c.shapesize(stretch_wid=2, stretch_len=2)
c.penup()
c.goto(0,0)
c.dx = 1.5
c.dy = random.uniform(-5,5)

def lpup() :
    y = lp.ycor()
    if y < 200 or y == 200:
        y += 20
        lp.sety(y)
def lpdown() :
    y = lp.ycor()
    if y > -200 or y == -200:
        y -= 20
        lp.sety(y)

def rpup() :
    y = rp.ycor()
    if y < 200 or y == 200:
        y += 20
        rp.sety(y)
def rpdown() :
    y = rp.ycor()
    if y > -200 or y == -200:
        y -= 20
        rp.sety(y)
sc.listen()
sc.onkeypress(lpup,'w')
sc.onkeypress(lpdown,'s')
sc.onkeypress(rpup,'Up')
sc.onkeypress(rpdown,'Down')

player1score = 0
player2score = 0
pen = turtle.Turtle()
pen.color('black')
pen.speed(0)
pen.penup()
pen2 = turtle.Turtle()
pen2.color('black')
pen2.speed(0)
pen2.penup()
pen.hideturtle()
pen2.hideturtle()
pen.goto(-300,200)
pen.write(f"Player 1 Score : {player1score}",align="center",font=("Arial",15,"normal"))
pen2.goto(300,200)
pen2.write(f"Player 2 Score : {player2score}",align="center",font=("Arial",15,"normal"))
while True:
    sc.update()
    sc.tracer(0)
    time.sleep(0.001)
    
    
    
    c.setx(c.xcor() + c.dx)
    c.sety(c.ycor() + c.dy)
    if c.ycor() > 280 or c.ycor() < -280:
        c.dy *= -1
    if c.xcor() < -500:
        player2score += 1
        c.goto(0,0)
        pen2.clear()
        pen2.write(f"Player 2 Score : {player2score}",align="center",font=("Arial",15,"normal"))
    if c.xcor() > 500:
        player1score += 1
        c.goto(0,0)
        pen.clear()
        pen.write(f"Player 1 Score : {player1score}",align="center",font=("Arial",15,"normal"))
    if c.ycor() < rp.ycor() + 70 and c.ycor() > rp.ycor() - 70 and c.xcor() > 0:
        if c.xcor() + 20 > rp.xcor() - 6 and c.xcor() + 20 < rp.xcor() - 3:
            c.setx(rp.xcor() - 30)
            c.dx = -abs(c.dx )
            
    if c.ycor() < lp.ycor() + 70 and c.ycor() > lp.ycor() - 70 and c.xcor() < 0:
        if c.xcor() - 20 < lp.xcor() + 6 and c.xcor() - 20 > lp.xcor() + 3:
            c.setx(lp.xcor() + 30)
            c.dx = abs(c.dx)