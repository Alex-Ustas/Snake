from tkinter import *

def change_text():
    global current_color
    button.configure(bg=colors[current_color])
    button['text'] = colors[current_color]
    current_color = current_color + 1 if current_color < len(colors) - 1 else 0

colors = ['red', 'green', 'blue', 'black', 'white', 'yellow', 'magenta', 'cyan']
# colors = ['green', 'forestgreen', 'limegreen', 'lightgreen', 'mediumseagreen', 'seagreen']
# colors = ['red', 'orangered', 'salmon', 'tomato', 'gold', 'goldenrod', 'purple', 'mediumorchid', 'violet', 'plum']
# colors = ['blue', 'cornflowerblue', 'lightblue', 'lightskyblue', 'midnightblue', 'navy', 'royalblue', 'skyblue']
# colors = ['white', 'azure', 'beige', 'bisque', 'blanchedalmond', 'floralwhite', 'ghostwhite', 'linen', 'snow', 'mintcream']
# colors = ['brown', 'orange', 'pink', 'tan', 'wheat', 'khaki']
current_color = 0
root = Tk()
button = Button(root, text='Нажми меня', command=change_text, font=("Courier New", 18, "bold"))
button.pack()
root.mainloop()
