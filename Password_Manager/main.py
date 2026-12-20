from tkinter import *
# ---------------------------- PASSWORD GENERATOR ------------------------------- #

# ---------------------------- SAVE PASSWORD ------------------------------- #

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

email = Label(text = "Email/Username:", font = ('Arial' , 10))
email.grid(column=0 , row=2)

email_input = Entry(width= 53)
email_input.grid(column=1 , row=2 , columnspan=2)


password = Label(text = "Password:", font = ('Arial' , 10))
password.grid(column=0 , row=3)

password_input = Entry(width= 32)
password_input.grid(column=1, row=3, sticky="w")

generate_password = Button(text="Generate Password" , width=16)
generate_password.grid(column=2, row=3, sticky="w")

add = Button(text="Add" ,font = ("Arial" , 10 ) , width=40 ,highlightthickness=0)
add.grid(column=1 , row = 4 , columnspan=2)






window.mainloop()