from tkinter import *

window = Tk() 
window.title('Hello World!')
window.geometry('300x200')
# ICON FILE NEEDED
# icon = PhotoImage(file='icon.png')
# window.iconphoto(True,icon)
#window.config(background="LightBlue")
label = Label(window, text="Welcome World" , fg="aliceblue",bg="#286985", font="C059")
label = Label(windows, text="Hello World!" , fg="green")
label.pack(expand=True, fill='both')

window.after(2700,window.destroy)
window.mainloop()
