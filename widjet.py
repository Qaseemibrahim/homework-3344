# Import necessary libaries
from tkinter import *
from datetime import date

# Create window
root = Tk()
root.title("Getting started with Widget")
root.geometry("400x300")

# Add widgets
# Add Label
lbl = Label(text="Full name", bg="#389503")


# Add label for getting name as input from user
# Use Entry widget to ceate a text box fow user to enter details
name_lbl = Label(text="Enter your name", bg="#389503")
name_entry = Entry()

# Function to display a message
def display():
     # Read inpit given by user
     name = name_entry.get()
     # Declaring a global variable
     # to make it acessible anyway in the program
     global message
     message = "Welcome to the application! "
     greet = "Hello "+name+"\n"
     # Display details in text box
     # Specify where to add the details inside the text box
     text_box.insert(END, greet)
     text_box.insert(END, message)
     text_box.insert(END, date.today())

# Add a Text widget to displaty information/message
text_box = Text(height=3)

# Add button and giv e value of command as name of the function
# Press button, display function will be called automatically
btn = Button(text="Begin", command=display, height=1, bg="#1261A0", fg="white")

# Organize all the widgets in the window
lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()

# Start the main event loop
root.mainloop()