from tkinter import *
import random
from pathlib import Path
import pandas
BACKGROUND_COLOR = "#B1DDC6"
timer = None

BASE_DIR = Path(__file__).parent

current_card = {}
words_to_learn = {}

try:
    data = pandas.read_csv(BASE_DIR/"data/words_to_learn.csv")
except FileNotFoundError:
    original_data = pandas.read_csv(BASE_DIR/"data/french_words.csv")
    words_to_learn = original_data.to_dict(orient="records")
else:
    words_to_learn = data.to_dict(orient="records")


def next_card():
    global current_card , flip_timer
    window.after_cancel(flip_timer)
    current_card = random.choice(words_to_learn)
    flash_card.itemconfig(card_title , text="French" , fill="black")
    flash_card.itemconfig(card_word,text=current_card["French"] , fill = "black")
    flash_card.itemconfig(card_background,image=card_front_img)
    flip_timer = window.after(3000 , func=flip_card)
    
def is_known():
    words_to_learn.remove(current_card)

    data = pandas.DataFrame(words_to_learn)
    data.to_csv(BASE_DIR/"data/words_to_learn.csv", index=False)

    if len(words_to_learn) == 0:
        messagebox.showinfo("Congratulations!", "You learned all the words!")
        return

    next_card()

def flip_card():
    flash_card.itemconfig(card_background , image= card_back_img)
    flash_card.itemconfig(card_title , text="English" , fill="white")
    flash_card.itemconfig(card_word , text = current_card["English"] , fill = "white")  

window = Tk()
window.title("Flashy")
window.config(padx = 50 , pady = 50 , bg=BACKGROUND_COLOR)
flip_timer = window.after(3000 , func=flip_card)

flash_card = Canvas(width=800 , height = 526)
card_front_img = PhotoImage(file=BASE_DIR/"images/card_front.png")
card_back_img = PhotoImage(file=BASE_DIR/"images/card_back.png")
card_background = flash_card.create_image(400 ,263 ,image = card_front_img)

card_title = flash_card.create_text(400 , 150 ,text="French" , font=('Arial' , 40 , 'italic'))
card_word= flash_card.create_text(400 , 263 ,text="" , font=('Arial' , 60 , 'bold'))

flash_card.config(bg=BACKGROUND_COLOR , highlightthickness=0)
flash_card.grid(column=0 , row=0 , columnspan=2) 


cross = PhotoImage(file=BASE_DIR/"images/wrong.png")
cross_button = Button(image=cross , highlightthickness=0 ,bg=BACKGROUND_COLOR , command=next_card)
cross_button.grid(column=0 , row=1 )

tick = PhotoImage(file=BASE_DIR/"images/right.png")
right_tick = Button(image=tick , highlightthickness=0, command=is_known)
right_tick.grid(column=1 , row=1 )




next_card()
window.mainloop()