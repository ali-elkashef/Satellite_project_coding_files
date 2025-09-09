import tkinter as tk
from tkinter import ttk, messagebox
from data_file import get_latest_readings,get_all_data
from PIL import Image, ImageTk
from test import prediction

import serial
stm_serial = serial.Serial(port="COM3", baudrate=9600, timeout=1)


def update_readings():
    try:
        temp, light, obj=get_latest_readings()
        temp_label.config(text=f"Temperature: {temp} °C")
        light_label.config(text=f"Light Intensity: {light} Lux")
        if str(obj).lower()=="object detected!":
            object_label.config(text="Detected Object: Object Detected!",fg="red")
            messagebox.showwarning("Alert", "⚠ Object detected by ultrasonic sensor!")
        else:        temp_label.config(text=f"Temperature: {temp} °C")
        light_label.config(text=f"Light Intensity: {light} Lux")
        object_label.config(text=f"Detected Object: {obj}")
        object_label.config(text="Detected Object: No Object",fg="green")
    except Exception as e:
        messagebox.showerror("Error",f"Could not read data from Excel:\n{e}")
    root.after(2000,update_readings)
def show_data():
    data_window=tk.Toplevel(root)
    data_window.title("Historical Data")
    data_window.geometry("600x300")
    tree=ttk.Treeview(data_window, columns=("Timestamp","Sensor","Value"), show="headings")
    tree.heading("Timestamp",text="Timestamp")
    tree.heading("Sensor",text="Sensor")
    tree.heading("Value",text="Value")
    tree.pack(fill=tk.BOTH,expand=True)
    df=get_all_data()
    for _, row in df.iterrows():
        tree.insert("",tk.END, values=(row["Timestamp"],row["Sensor"], row["Value"]))
def show_latest_data():
    try:
        # get_latest_readings should return values in order
        temp, light, obj = get_latest_readings()

        # Update entries / labels
        temp_var.set(temp)
        light_var.set(light)
        object_var.set(obj)

        # Example: show a popup too
    except Exception as e:
        messagebox.showerror("Error", f"Could not fetch latest data:\n{e}")

root=tk.Tk()
# Define show_latest_data() StringVars
temp_var = tk.StringVar()
light_var = tk.StringVar()
object_var = tk.StringVar()
#icon
icon_image = Image.open(r"C:\Users\Win -11.DESKTOP-FGC6F8A\Desktop\mic.png")
icon_image.save(r"C:\Users\Win -11.DESKTOP-FGC6F8A\Desktop\icon.ico", format='ICO', sizes=[(100, 100)])
root.iconbitmap(r"C:\Users\Win -11.DESKTOP-FGC6F8A\Desktop\icon.ico")
root.title("Satellite Simulation GUI")
root.geometry("600x400")
#load back ground image
bg_image=Image.open(r"C:\Users\Win -11.DESKTOP-FGC6F8A\Desktop\satellite3.png")
bg_image=bg_image.resize((1700,1700))
bg_photo=ImageTk.PhotoImage(bg_image)
#back ground image label
bg_label=tk.Label(root,image=bg_photo)
bg_label.place(x=0,y=0,relwidth=1,relheight=1)
#labals and buttons
temp_label=tk.Label(root, text="Temperature: -- °C",font=("Arial",14), bg="#f0f0f0")
temp_label.pack(pady=10)
light_label=tk.Label(root, text="Light Intensity: -- Lux",font=("Arial",14),bg="#f0f0f0")
light_label.pack(pady=10)
object_label=tk.Label(root, text="Detected Object: --",font=("Arial",14),bg="#f0f0f0")
object_label.pack(pady=10)
data_button=tk.Button(root,text="Show Historical Data",command=show_data,width=25)
data_button.pack(pady=10)
update_readings()
off_button = tk.Radiobutton(root, text="off", value="off",font=("Arial",12),bd=5,relief=tk.RAISED)
off_button.place(x=200,y=300)

on_button = tk.Radiobutton(root, text="on", value="on",font=("Arial",12),bd=5,relief=tk.RAISED)
on_button.place(x=350,y=300)
# buttons
button =tk.Button(root, text="This Second",font=("Arial",12), bd=5, relief=tk.RAISED,cursor="hand2", fg="red", bg="yellow",command=show_latest_data)   
button.pack(pady=10)
#mic control
def mic_command():
    from live_test import record_and_predict
    prediction = record_and_predict()
    global action

    if prediction == "on":#satellite is turned on
        on_button.select()
        stm_serial.write(b"ON\n")   # send ON
 

    elif prediction == "off":#satellite is tuned off
        off_button.select() 
        stm_serial.write(b"OFF\n")  # send OFF   
       
    else:
        messagebox.showinfo("Voice Command", f"Unrecognized command: {prediction}")

# mic button
mic_button = tk.Button(root, text="Mic", font=("Arial",12), bd=5, relief=tk.RAISED, cursor="hand2", fg="blue", bg="lightgray", command=mic_command)
mic_button.pack(pady=10)

root.mainloop()