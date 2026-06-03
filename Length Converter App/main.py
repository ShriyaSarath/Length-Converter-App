from tkinter import *


window = Tk()
window.geometry("400x400")
window.title("Length Converter App")

def convert():
  inches = float(entry.get())
  cm = inches * 2.54
  result =  result.config(text=f"{inches} inches is equal to {cm} centimeters")
  result.pack()

label = Label(window, text="Enter length to convert in inches:")
label.pack()

entry = Entry(window)
entry.pack()

button = Button(window, text="Convert", command=convert)
button.pack()  

window.mainloop()
