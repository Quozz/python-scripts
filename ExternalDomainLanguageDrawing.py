from turtle import Turtle

input = """ P 2
D
W 2
N 1
E 2
S 1
U""" 


# P 2 select pen 2
# D pen down
# W 2 draw west 2cm
# N 1 draw north 1cm
# E 2 draw east 2cm
# S 1 draw south 1cm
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


def main():
    lines = input.strip().splitlines();
    turtle = Turtle();
    for line in lines:
        print(line);
        if line.startswith("P"):
            print("Select pen " + line[2]);
            color = getPenColor(int(line[2]));
            turtle.color(color);
        elif line.startswith("D"):
            print("Pen down");
            turtle.pendown();
        elif line.startswith("U"):
            print("Pen up");
            turtle.penup();
        elif line.startswith("W"):
            print("Draw west " + line[2] + "cm");
            turtle.setheading(180);
            turtle.forward(int(line[2])/0.0154);
        elif line.startswith("N"):
            print("Draw north " + line[2] + "cm");
            turtle.setheading(90);
            turtle.forward(int(line[2])/0.0154);
        elif line.startswith("E"):
            print("Draw east " + line[2] + "cm");
            turtle.setheading(0);
            turtle.forward(int(line[2])/0.0154);
        elif line.startswith("S"):
            print("Draw south " + line[2] + "cm");
            turtle.setheading(270);
            turtle.forward(int(line[2])/0.0154);

if __name__ == "__main__":    main();