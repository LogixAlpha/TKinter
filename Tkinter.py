from tkinter import *

window = Tk() 
window.title('First!')
window.geometry('800x640')
# ICON FILE NEEDED
# icon = PhotoImage(file='icon.png')
# window.iconphoto(True,icon)
window.config(background="LightBlue")
window.after(2500,window.destroy)
window.mainloop()
