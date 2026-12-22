import tkinter as tk
from calculator import calculate

root = tk.Tk()

root.title("Python Calculator")
root.geometry("270x500")
root.resizable(False, False)
root.configure(bg="#1E1E1E")

display_frame = tk.Frame(root, bg="#1E1E1E")
display_frame.pack(padx=15, pady=20, fill="x")

display = tk.Entry(
    display_frame,
    font=("Arial", 15),
    bg = "#2D2D2D",
    fg = "white",
    bd = 0,
    justify = "right"
)

display.pack(fill="x", ipady = 15)

#declaration of variables
first_number = None
operator = None
second_number = None
result = None

def equals():
    global second_number, first_number, operator, result
    
    if display.get() == "":
        return
    
    try:
        second_number = float(display.get())
        
        result = calculate(first_number, second_number, operator)
        display.delete(0, tk.END)
        display.insert(tk.END, str(result))
                    
    except ZeroDivisionError:
            display.delete(0, tk.END)
            display.insert(tk.END, "Error: Division by Zero")
                
                
def addition():
    global first_number, operator, second_number
    
    if display.get() == "":
            return
    
    first_number = float(display.get())
    operator = "+"
    
    display.delete(0, tk.END)

def subtraction():
    global first_number, operator,second_number
    
    if display.get() == "":
            return
        
    first_number = float(display.get())
    operator = "-"
    
    display.delete(0, tk.END)

def multiplication():
    global first_number, operator,second_number
    
    if display.get() == "":
            return
        
    first_number = float(display.get())
    operator = "*"
    
    display.delete(0, tk.END)

def division():
    global first_number, operator, second_number
    
    if display.get() == "":
            return
        
    first_number = float(display.get())
    operator = "/"
    
    display.delete(0, tk.END)

def clear():
    global first_number, second_number, operator, result
    
    first_number = None
    second_number = None
    operator = None
    result = None
    
    display.delete(0, tk.END)
    
def decimal():
    current_value = display.get()
    if "." not in current_value:
        if current_value == "":
            display.insert(tk.END, "0.")
        else:
            display.insert(tk.END, ".")
    
    

button_frame = tk.Frame(root, bg = "#1E1E1E")
button_frame.pack(padx=15, pady=10, fill="both", expand= True)

button = tk.Button(button_frame, text = "7", font = ("Arial", 18), bg="#414141", fg="white", bd=0, command = lambda: display.insert(tk.END, "7"))
button.grid(row = 0, column = 0, padx = 5, pady= 5, ipadx = 10, ipady= 10)

button = tk.Button(button_frame, text = "8", font = ("Arial", 18), bg="#414141", fg="white", bd=0, command = lambda: display.insert(tk.END, "8"))
button.grid(row = 0, column = 1, padx = 5, pady= 5, ipadx = 10, ipady= 10)

button = tk.Button(button_frame, text = "9", font = ("Arial", 18), bg="#414141", fg="white", bd=0, command = lambda: display.insert(tk.END, "9"))
button.grid(row = 0, column = 2, padx = 5, pady= 5, ipadx = 10, ipady= 10)

button = tk.Button(button_frame, text = "÷", font = ("Arial", 18), bg="#E88735", fg="white", bd=0, command = division)
button.grid(row = 0, column = 3, padx = 5, pady= 5, ipadx = 10, ipady= 10)

button = tk.Button(button_frame, text = "4", font = ("Arial", 18), bg="#414141", fg="white", bd=0, command = lambda: display.insert(tk.END, "4"))
button.grid(row = 1, column = 0, padx = 5, pady= 5, ipadx = 10, ipady= 10)

button = tk.Button(button_frame, text = "5", font = ("Arial", 18), bg="#414141", fg="white", bd=0, command = lambda: display.insert(tk.END, "5"))
button.grid(row = 1, column = 1, padx = 5, pady= 5, ipadx = 10, ipady= 10)

button = tk.Button(button_frame, text = "6", font = ("Arial", 18), bg="#414141", fg="white", bd=0, command = lambda: display.insert(tk.END, "6"))
button.grid(row = 1, column = 2, padx = 5, pady= 5, ipadx = 10, ipady= 10)

button = tk.Button(button_frame, text = "×", font = ("Arial", 18), bg="#E88735", fg="white", bd=0, command = multiplication)
button.grid(row = 1, column = 3, padx = 5, pady= 5, ipadx = 10, ipady= 10)

button = tk.Button(button_frame, text = "1", font = ("Arial", 18), bg="#414141", fg="white", bd=0, command = lambda: display.insert(tk.END, "1"))
button.grid(row = 2, column = 0, padx = 5, pady= 5, ipadx = 10, ipady= 10)

button = tk.Button(button_frame, text = "2", font = ("Arial", 18), bg="#414141", fg="white", bd=0, command = lambda: display.insert(tk.END, "2"))
button.grid(row = 2, column = 1, padx = 5, pady= 5, ipadx = 10, ipady= 10)

button = tk.Button(button_frame, text = "3", font = ("Arial", 18), bg="#414141", fg="white", bd=0, command = lambda: display.insert(tk.END, "3"))
button.grid(row = 2, column = 2, padx = 5, pady= 5, ipadx = 10, ipady= 10)

button = tk.Button(button_frame, text = "-", font = ("Arial", 18), bg="#E88735", fg="white", bd=0, command = subtraction)
button.grid(row = 2, column = 3, padx = 5, pady= 5, ipadx = 10, ipady= 10)

button = tk.Button(button_frame, text = "C", font = ("Arial", 18), bg="#414141", fg="white", bd=0, command = clear )
button.grid(row = 3, column = 0, padx = 5, pady= 5, ipadx = 10, ipady= 10)

button = tk.Button(button_frame, text = "0", font = ("Arial", 18), bg="#414141", fg="white", bd=0, command = lambda: display.insert(tk.END, "0"))
button.grid(row = 3, column = 1, padx = 5, pady= 5, ipadx = 10, ipady= 10)

button = tk.Button(button_frame, text = ".", font = ("Arial", 18), bg="#E88735", fg="white", bd=0, command = decimal)
button.grid(row = 3, column = 2, padx = 5, pady= 5, ipadx = 10, ipady= 10)

button = tk.Button(button_frame, text = "+", font = ("Arial", 18), bg="#E88735", fg="white", bd=0, command = addition)
button.grid(row = 3, column = 3, padx = 5, pady= 5, ipadx = 10, ipady= 10)

button = tk.Button(button_frame, text = "=", font = ("Arial", 18), bg="#E88735", fg="white", bd=0, command = equals)
button.grid(row = 4, column = 0, columnspan = 4, sticky = "nsew", padx = 5, pady = 5)


root.mainloop()