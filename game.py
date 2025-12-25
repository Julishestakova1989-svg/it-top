import random
import tkinter
from math import radians
from threading import Thread
from time import sleep

from tkinter import Canvas
from submarine import Submarine
from bubble import Bubble
window = tkinter.Tk()

window.geometry('800x600')
window.title('Bubble Haunter')

canvas = Canvas(window, background='#000485', height=600, width=800)
window.focus_set()
canvas.pack()


#добавляем  объект подводной  лодки 
submarine = Submarine(canvas)

#
# bubbles_x = [ random.randint(10, 800) for _ in range(5)]
# bubbles_y = [ random.randint(10, 600) for _ in range(5)]
# bubbles_r = [ random.randint(10, 30) for _ in range(5)]
#
# bubbles = []
# for i in range(5):
#     bubbles.append(canvas.create_oval(
#         bubbles_x[i],
#         bubbles_y[i],
#         bubbles_x[i] + bubbles_r[i],
#         bubbles_y[i] + bubbles_r[i],
#         outline="white"
#     ))  
# import threading



bubbles= []
for i in range(5):
    bubbles.append(Bubble(
        canvas,
        random.randint(10, 800),
        random.randint(10, 600),
        random.randint(10, 30),
        "white"
    ))




window.bind("<Key>", submarine.move)
def move_bubble():
    while True:
        for bubble in bubbles:
            bubble.move()
        sleep(.1)



Thread(

    target=move_bubble,
    daemon=True

).start()
       
       




window.mainloop()
