import json
from datetime import date
from tkinter import *
from tkinter import ttk

root = Tk()


with open('data.json', 'r', encoding='utf-8') as file:
    data = json.load(file)


target_date = list(map(lambda i: date(i['year'], i['month'], i['day']), data))
today_date = date.today()

future_date = ""
mid_date = ""
late_date = ""

for i in range(len(data)):
    if target_date[i] < today_date:
        future_date += f"Прошло {target_date[i] - today_date} от {data[i]['task']}\n"
    elif target_date[i] == today_date:
        mid_date +=  f"Сейчас {data[i]['task']}\n"
    else:
        late_date += f"Осталось {target_date[i] - today_date} до {data[i]['task']}\n"


header = Label(root, text="Мои текущие задачи",  font=("Times New Roman", 30, "bold underline"),    fg="yellow",     bg="black")

header.pack(pady=20)   

lbl = ttk.Label(root, text=future_date,foreground="#B71C1C", padding=8,background="black",font=("Times New Roman", 15,))
lbl2 = ttk.Label(root, text=mid_date,foreground="#ffff00",padding=8,background="black",font=("Times New Roman", 15,))
lbl3 = ttk.Label(root, text=late_date,foreground="#ffffff",padding = 8,background="black",font=("Times New Roman", 15,))
lbl.pack() 
lbl2.pack()
lbl3.pack()

root.title("Что мне делать?,как мне жить?")
root.geometry("600x450")
root.configure(bg="black")
root.mainloop()

