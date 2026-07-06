from tkinter import *

window = Tk() 
window.title('First!')
window.geometry('800x640')

icon = PhotoImage(file='icon.png')
window.iconphoto(True,icon)
window.config(background="LightBlue")
window.mainloop()