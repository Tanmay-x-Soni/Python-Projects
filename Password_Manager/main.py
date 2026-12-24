from tkinter import *
from tkinter import messagebox
from random import choice,randint ,shuffle
import pyperclip
from pathlib import Path
import json
BASE_DIR = Path(__file__).parent

# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():
    password_input.delete(0, END)
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    password_list = []

    password_letters = [choice(letters) for _ in range(randint(8, 10))]
    password_symbols = [choice(symbols) for _ in range(randint(2, 4))]
    password_numbers = [choice(numbers) for _ in range(randint(2, 4))]

    password_list = password_letters + password_symbols + password_numbers

    shuffle(password_list)

    password = "".join(password_list)

    pyperclip.copy(password)
    password_input.insert(0, password)

# ---------------------------- SAVE PASSWORD ------------------------------- #
def save_data():
    get_web = website_input.get()
    get_email = email_input.get()
    get_password = password_input.get()

    new_data = {get_web : {
        "email": get_email,
        "password": get_password
    }}

    if  len(get_web)<1 or len(get_email)<1 or len(get_password) <1:
        messagebox.showinfo(title="Oops!" , message="Please fill in all the fields!!")
    else:
        is_ok = messagebox.askokcancel(title=get_web, message = f"These are the details entered : \n Email : {get_email} \n Password : {get_password} \n Is it ok to save?")

        if is_ok:
            try:
                with open(BASE_DIR/"data.json" , mode="r") as data_file:
                    data = json.load(data_file)
            except FileNotFoundError:
                with open(BASE_DIR / "data.json", mode="w") as data_file:
                    json.dump(new_data , data_file , indent = 4)  
            else:
                # Updating json
                data.update(new_data)

                with open(BASE_DIR / "data.json", mode="w") as data_file:
                    json.dump(data , data_file , indent = 4)
            finally:
                messagebox.showinfo(title="Success!" , message="Data endered successfully")
                website_input.delete(0, END)
                password_input.delete(0, END)

# ---------------------------- FIND PASSWORD ------------------------------- #

def find_password():
    website= website_input.get()
    try:
        with open(BASE_DIR/"data.json" , mode="r") as data_file:
            data = json.load(data_file)
    except FileNotFoundError:
        messagebox.showinfo(title="Error" , message="No data file found.")
    else:
        if website in data:
            email = data[website]["email"]
            password = data[website]["password"]
            messagebox.showinfo(title= website , message=f"Email : {email} \nPassword : {password}")
        else:
            messagebox.showinfo(title="Error" , message=f"No details for {website} exists.")

            


# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx = 50 , pady = 50)

canvas = Canvas( height=200  , width = 200 )
logo_img = PhotoImage(file=BASE_DIR / "logo.png")
canvas.create_image(100 , 100 , image=logo_img)
canvas.grid(column=1 , row=0)

website = Label(text = "Website:", font = ('Arial' , 10))
website.grid(column=0 , row=1)

website_input = Entry(width= 32 )
website_input.grid(column=1 , row=1  , sticky="w")
website_input.focus()

search = Button(text="Search" , width=16 , foreground="white" ,background="blue" , command=find_password)
search.grid(column=2 , row=1)

email = Label(text = "Email/Username:", font = ('Arial' , 10))
email.grid(column=0 , row=2)

email_input = Entry(width= 53)
email_input.grid(column=1 , row=2 , columnspan=2)
email_input.insert(0 , "Mayyy@gmail.com")

password = Label(text = "Password:", font = ('Arial' , 10))
password.grid(column=0 , row=3)

password_input = Entry(width= 32)
password_input.grid(column=1, row=3, sticky="w")

generate_password = Button(text="Generate Password" , width=16 , command=generate_password)
generate_password.grid(column=2, row=3, sticky="w")

add = Button(text="Add" ,font = ("Arial" , 10 ) , width=40 ,highlightthickness=0 ,command=save_data)
add.grid(column=1 , row = 4 , columnspan=2)

window.mainloop()