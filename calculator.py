import tkinter

button_values = [
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

right_symbols = ["÷", "×", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]

row_count = len(button_values)
column_count = len(button_values[0])

color_light_pink = "#FCE4EC"   # Background
color_black = "#AD1457"        # Text
color_dark_pink = "#F4AFC7"    # Buttons
color_hot_pink = "#FF69B4"     # Operator buttons (=, +, -, ×, ÷)
color_white = "#EADADA"        # Button text
color_pink = "#AD1457"         # display text

window = tkinter.Tk()
window.title("calculator")

frame = tkinter.Frame(window)
frame.pack(fill="both", expand=True)

label = tkinter.Label(
    frame,
    text="0",
    font=("Arial", 45),
    background=color_white,
    foreground=color_pink,
    anchor="e", width=column_count
)
label.grid(row=0, column=0, columnspan=column_count, sticky="nswe")

A = "0"
operator = None
B = None


def clear_all():
    global A, B, operator, label
    A = "0"
    B = None
    operator = None
    label["text"] = "0"


def clear_state_only():
    global A, B, operator
    A = "0"
    B = None
    operator = None


def remove_decimal_zero(num):
    if num % 1 == 0:
        num = int(num)
    return str(num)


def button_clicked(value):
    global right_symbols, label, A, B, operator

    if value in right_symbols:

        if value == "=":
            if operator is not None:
                B = label["text"]

                numA = float(A)
                numB = float(B)

                if operator == "+":
                    label["text"] = remove_decimal_zero(numA + numB)
                elif operator == "-":
                    label["text"] = remove_decimal_zero(numA - numB)
                elif operator == "×":
                    label["text"] = remove_decimal_zero(numA * numB)
                elif operator == "÷":
                    if numB != 0:
                        label["text"] = remove_decimal_zero(numA / numB)
                    else:
                        label["text"] = "Error"

                clear_state_only()

        else:
            if operator is None:
                A = label["text"]
                label["text"] = "0"

            operator = value

    elif value in top_symbols:

        if value == "AC":
            clear_all()

        elif value == "+/-":
            result = float(label["text"]) * -1
            label["text"] = remove_decimal_zero(result)

        elif value == "%":
            result = float(label["text"]) / 100
            label["text"] = remove_decimal_zero(result)

    else:

        if value == ".":
            if "." not in label["text"]:
                label["text"] += value

        elif value in "0123456789":
            if label["text"] == "0":
                label["text"] = value
            else:
                label["text"] += value


for row in range(row_count):
    for column in range(column_count):
        value = button_values[row][column]

        button = tkinter.Button(
            frame,
            text=value,
            font=("Arial", 30),
            width=column_count - 1,
            height=1,
            command=lambda value=value: button_clicked(value)
        )
        if value in top_symbols:
            button.config(foreground=color_black, background=color_light_pink)
        elif value in right_symbols:
            button.config(foreground=color_white, background=color_hot_pink)
        else:
            button.config(foreground=color_white, background=color_dark_pink)

        button.grid(row=row + 1, column=column, sticky="nsew")

for i in range(row_count + 1):
    frame.grid_rowconfigure(i, weight=1)
for i in range(column_count):
    frame.grid_columnconfigure(i, weight=1)

window.mainloop()