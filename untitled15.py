from customtkinter import *
import tkintermapview
from PIL import Image
from tkinter import PhotoImage

root = CTk()
root.geometry("720x1280")
root.title("SAGA")
root.minsize(300, 640)

img = Image.open("logo.jpeg")
img.save("logo_temp.png")

icon = PhotoImage(file="logo_temp.png")
root.after(100, lambda: root.iconphoto(False, icon))

# ========== Transition Animations ==========
def slide_in(target):
    canvas.lift(target)
    w = root.winfo_width()
    x = w
    def animate():
        nonlocal x
        if x > 0:
            x -= 20
            canvas.coords(target, x, 0)
            root.after(10, animate)
    animate()

def slide_out(current, target):
    w = root.winfo_width()
    x = 0
    def animate():
        nonlocal x
        if x < w:
            x += 20
            canvas.coords(current, x, 0)
            root.after(10, animate)
        else:
            canvas.lower(current)
            canvas.coords(current, x, 0)
            canvas.lift(target)
    animate()

# ========== Canvas ==========
canvas = CTkCanvas(root, highlightthickness=0)
canvas.pack(fill='both', expand=True)

# ========== HOME FRAME ==========
home_frame = CTkFrame(canvas, fg_color="skyblue")
home_inner = CTkFrame(home_frame, fg_color="skyblue")
home_inner.place(relx=0.5, rely=0.5, anchor='center')

CTkLabel(home_inner, text="Welcome to SAGA", font=("Arial", 40, "bold"), text_color="black").pack(pady=20)
CTkButton(home_inner, text="Login", corner_radius=20, command=lambda: slide_in(login_window)).pack(pady=20)
CTkButton(home_inner, text="Sign Up", corner_radius=20, command=lambda: slide_in(signup_window)).pack(pady=20)

# ========== LOGIN FRAME ==========
login_frame = CTkFrame(canvas, fg_color="lightgreen")
login_inner = CTkFrame(login_frame, fg_color="lightgreen")
login_inner.place(relx=0.5, rely=0.5, anchor='center')

CTkLabel(login_inner, text="Login to your account", font=("Arial", 30, "bold")).pack(pady=20)
CTkLabel(login_inner, text="Username:").pack()
username2 = CTkEntry(login_inner, placeholder_text="Username", width=400)
username2.pack(pady=5)
CTkLabel(login_inner, text="Password:").pack()
password2 = CTkEntry(login_inner, placeholder_text="Password", show="*", width=400)
password2.pack(pady=5)

CTkButton(login_inner, text="Login", corner_radius=20, command=lambda: slide_in(destination_window)).pack(pady=20)
CTkButton(login_inner, text="Back", command=lambda: slide_out(login_window, home_window)).pack(pady=10)

# ========== SIGNUP FRAME ==========
signup_frame = CTkFrame(canvas, fg_color="lightgreen")
signup_inner = CTkFrame(signup_frame, fg_color="lightgreen")
signup_inner.place(relx=0.5, rely=0.5, anchor='center')

CTkLabel(signup_inner, text="Create an Account", font=("Arial", 30, "bold")).pack(pady=20)
username1 = CTkEntry(signup_inner, placeholder_text="Username", width=400)
username1.pack(pady=5)
aadhar = CTkEntry(signup_inner, placeholder_text="Aadhar No", width=400)
aadhar.pack(pady=5)
phone = CTkEntry(signup_inner, placeholder_text="Phone No", width=400)
phone.pack(pady=5)
car = CTkEntry(signup_inner, placeholder_text="Car Name and Number", width=400)
car.pack(pady=5)
password1 = CTkEntry(signup_inner, placeholder_text="Password", show="*", width=400)
password1.pack(pady=5)

CTkButton(signup_inner, text="Create", corner_radius=20, command=lambda: slide_in(destination_window)).pack(pady=20)
CTkButton(signup_inner, text="Back", command=lambda: slide_out(signup_window, home_window)).pack(pady=10)

# ========== DESTINATION FRAME ==========
destination_frame = CTkFrame(canvas, fg_color="skyblue")
destination_frame = CTkFrame(canvas, fg_color="skyblue")

# Split vertically using two containers
top_section = CTkFrame(destination_frame, fg_color="skyblue")
top_section.pack(fill='both', expand=False, side='top', pady=10)

bottom_section = CTkFrame(destination_frame, fg_color="white")
bottom_section.pack(fill='both', expand=True, side='bottom')

# --- TOP CONTROLS ---
CTkLabel(top_section, text="Select Destination", font=("Arial", 26, "bold")).pack(pady=10)

combo1 = CTkComboBox(top_section, values=["Where to go?", "Assam", "Meghalaya"], width=250)
combo1.pack(pady=10)

combo2 = CTkComboBox(top_section, values=["Current location", "Assam", "Meghalaya"], width=250)
combo2.pack(pady=10)

CTkLabel(top_section, text="Select Vehicle Type", font=("Arial", 22, "bold")).pack(pady=20)
btn1=CTkButton(top_section, text="Two Wheeler", width=250, command=lambda: select1())
btn1.pack(pady=5)
btn2=CTkButton(top_section, text="Four Wheeler", width=250, command=lambda: select2())
btn2.pack(pady=5)
CTkButton(top_section, text="Emergency Vehicle", fg_color="red", hover_color="darkred", width=250, command=lambda: emergency_mode()).pack(pady=5)

def select1():
    btn1.configure(fg_color="white", text_color="blue", border_width=2, border_color="blue", hover_color="gray")
def select2():
    btn2.configure(fg_color="white", text_color="blue", border_width=2, border_color="blue", hover_color="gray")
    
def emergency_mode():
    emergency_popup = CTkToplevel(root)
    emergency_popup.title("Emergency Mode")
    emergency_popup.geometry("400x250")
    emergency_popup.grab_set()
    
    CTkLabel(emergency_popup, text="🚨 Emergency Mode Activated!", font=("Arial", 22, "bold"), text_color="red").pack(pady=20)
    CTkLabel(emergency_popup, text="Traffic systems and nearby drivers are alerted.\n""You have priority passage enabled.", font=("Arial", 16)).pack(pady=10)
    
    CTkButton(emergency_popup, text="OK", command=emergency_popup.destroy, width=150).pack(pady=20)
    
    map_widget.set_marker(26.1158, 91.7086, text="Emergency Vehicle 🚑", marker_color_circle="red")

CTkButton(top_section, text="Back", command=lambda: slide_out(destination_window, home_window)).pack(pady=20)

# --- MAP SECTION ---
map_widget = tkintermapview.TkinterMapView(bottom_section, width=650, height=400)
map_widget.set_position(26.1158, 91.7086)
map_widget.set_zoom(13)
map_widget.pack(fill="both", expand=True, pady=10)

# ========== CANVAS WINDOWS ==========
home_window = canvas.create_window(0, 0, anchor='nw', window=home_frame)
login_window = canvas.create_window(720, 0, anchor='nw', window=login_frame)
signup_window = canvas.create_window(720, 0, anchor='nw', window=signup_frame)
destination_window = canvas.create_window(720, 0, anchor='nw', window=destination_frame)

# ========== Resize Handler ==========
def resize_frames(event=None):
    if event:
        w, h = event.width, event.height
    else:
        w, h = root.winfo_width(), root.winfo_height()
    canvas.configure(height=h, width=w)
    for win in [home_window, login_window, signup_window, destination_window]:
        canvas.itemconfig(win, width=w, height=h)
canvas.bind("<Configure>", resize_frames)

# Start at home
canvas.lift(home_window)

root.mainloop()
