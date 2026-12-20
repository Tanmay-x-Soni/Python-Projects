from tkinter import *
from tkinter import messagebox
# ---------------------------- PASSWORD GENERATOR ------------------------------- #

# ---------------------------- SAVE PASSWORD ------------------------------- #
def save_data():
    get_web = website_input.get()
    get_email = email_input.get()
    get_password = password_input.get()

    if  len(get_web)<1 or len(get_email)<1 or len(get_password) <1:
        messagebox.showinfo(title="Oops!" , message="Please fill in all the fields!!")
    else:
        is_ok = messagebox.askokcancel(title=get_web, message = f"These are the details entered : \n Email : {get_email} \n Password : {get_password} \n Is it ok to save?")

        if is_ok:
            with open("PROJECTS_PY\Password_Manager\data.txt" , mode="a") as data:
                data.write(f"\n{get_web} | {get_email} | {get_password} ")
                messagebox.showinfo(title="Success!" , message="Data endered successfully")
                website_input.delete(0, END)
                password_input.delete(0, END)

    
    


# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.config(padx = 50 , pady = 50)

canvas = Canvas( height=200  , width = 200 )
logo_img = PhotoImage(file = "PROJECTS_PY/Password_Manager/logo.png")
canvas.create_image(100 , 100 , image=logo_img)
canvas.grid(column=1 , row=0)

website = Label(text = "Website:", font = ('Arial' , 10))
website.grid(column=0 , row=1)

website_input = Entry(width= 53)
website_input.grid(column=1 , row=1 , columnspan=2)
website_input.focus()

email = Label(text = "Email/Username:", font = ('Arial' , 10))
email.grid(column=0 , row=2)

email_input = Entry(width= 53)
email_input.grid(column=1 , row=2 , columnspan=2)
email_input.insert(0 , "Mayyy@gmail.com")

password = Label(text = "Password:", font = ('Arial' , 10))
password.grid(column=0 , row=3)

password_input = Entry(width= 32)
password_input.grid(column=1, row=3, sticky="w")

generate_password = Button(text="Generate Password" , width=16)
generate_password.grid(column=2, row=3, sticky="w")

add = Button(text="Add" ,font = ("Arial" , 10 ) , width=40 ,highlightthickness=0 ,command=save_data)
add.grid(column=1 , row = 4 , columnspan=2)






window.mainloop()