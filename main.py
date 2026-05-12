import turtle



def rewrite(axiom: str, rules: dict, iterations: int):
    """
    Rewrites an input string based on a rules dictionary.
    
    axiom = the starting string passed in by the caller\n
    rules = dictionary that defines the rules that transform the axiom\n
    iterations = how many iterations that occur
    """
    current = axiom
    next_string: str

    for i in range(iterations):
        next_string = ""
        
        # iterates over every character in 'current' and build next string from it
        # we do this so we can do simultaneous replacement of the characters in 'current'
        for char in current:
            next_string += rules.get(char, char)

        current = next_string
    
    return current


def render(lstring: str, step_size: int, angle: int):
    """
    Renders an image based on an inputed lstring and rules (step_size and angle)
    """
    # creates the screen for the render
    screen = turtle.Screen()
    screen.bgcolor("white")
    screen.tracer(0)
    # creates the turtle to render the lines with
    t = turtle.Turtle()
    t.hideturtle()
    t.left(90) # sets up the turtle to start facing up

    stack = [] # used to store positions and headings

    # iterates through the lstring and applies the rules
    for char in lstring:
        if char in ("F", "X"):
            t.forward(step_size)
        elif char == "+":
            t.right(angle)
        elif char == "-":
            t.left(angle)
        elif char == "[":
            state = (t.pos(), t.heading())
            stack.append(state)
        elif char == "]":
            pos, heading = stack.pop()

            t.penup()
            t.setpos(pos)
            t.setheading(heading)
            t.pendown()

    # performs the drawing and displays the screen
    screen.update()
    screen.mainloop()


if __name__ == "__main__":
    
    axiom = "-X"
    # + is a right turn, - is a left turn
    rules = {
        "F": "FF",
        "X": "F+[[X]-X]-F[-FX]+X",
        "step_size": 5,
        "angle": 25,
        "iterations": 5,
    }
    
    iterations = rules["iterations"]
    result = rewrite(axiom, rules, iterations)
    
    step_size = rules["step_size"]
    angle = rules["angle"]
    render(result, step_size, angle)
