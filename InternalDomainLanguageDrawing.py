from turtle import Turtle

input = """ P(2)
D
W(2)
N(1)
E(2)
S(1)
U""" 


turtle = Turtle();


# P(2) select pen 2
# D pen down
# W(2) draw west 2cm
# N(1) draw north 1cm
# E(2) draw east 2cm
# S(1) draw south 1cm
# U pen up

def getPenColor(penNumber: int):
    if penNumber == 1:
        return "red";
    elif penNumber == 2:
        return "blue";
    elif penNumber == 3:
        return "green";
    else:
        return "black";

def P(penNumber: int):
    print("Select pen " + str(penNumber));
    color = getPenColor(penNumber);
    turtle.color(color);

def D():
    print("Pen down");
    turtle.pendown();

def U():
    print("Pen up");
    turtle.penup();

def W(distance: int):
    print("Draw west " + str(distance) + "cm");
    turtle.setheading(180);
    turtle.forward(distance/0.0154);

def N(distance: int):
    print("Draw north " + str(distance) + "cm");
    turtle.setheading(90);
    turtle.forward(distance/0.0154);

def E(distance: int):
    print("Draw east " + str(distance) + "cm");
    turtle.setheading(0);
    turtle.forward(distance/0.0154);

def S(distance: int):
    print("Draw south " + str(distance) + "cm");
    turtle.setheading(270);
    turtle.forward(distance/0.0154);

def main():
    exec(input.strip());

if __name__ == "__main__":    main();