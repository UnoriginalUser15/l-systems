# l-system 2D renderer
L-system procedural generator and renders it in 2D using Python turtle

## Demo rulesets

to change size, increase or decrease the 'iterations' value

### Koch Snowflake:

axiom = "F--F--F"
rules = {
    "F": "F+F--F+F",
    "step_size": 5,
    "angle": 60,
    "iterations": 4, 
}

### Fern

axiom = "-X"
rules = {
    "F": "FF",
    "X": "F+[[X]-X]-F[-FX]+X",
    "step_size": 5,
    "angle": 25,
    "iterations": 4,
}