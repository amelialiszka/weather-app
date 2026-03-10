"""
Weather App
Simple desktop application for checking weather using OpenWeatherMap API.
"""


import requests
import json
import tkinter as tk
from PIL import Image, ImageTk
import customtkinter as ctk
from datetime import datetime
import os
from weather_api import get_location_by_ip, get_weather

#FUNKCJA DO POKAZYWANIA POGODY

def show_weather(city):
    choice_frame.pack_forget()
    search_frame.pack_forget()
    weather_frame.pack(fill="both", expand=True)

    for widget in weather_frame.winfo_children():
        widget.destroy()
    
    weather = get_weather(city)

    if isinstance(weather, str):
        tk.Label(weather_frame, text=weather, font=("Arial, 16"), fg="white", bg="#8a90e6").pack(pady=50)
        back_button = ctk.CTkButton(weather_frame, text="Back", width=100, height=40, corner_radius=20,
                                    fg_color="#4a5cff", text_color="white", command=back_to_choice)
        back_button.place(x=10, y=10)
        return

    
    #WEATHER ICON
    
    icon_code = weather["icon"]
    icon_url = f"http://openweathermap.org/img/wn/{icon_code}@2x.png"
    
    try:
        response = requests.get(icon_url, stream=True)
        icon_img = Image.open(requests.get(icon_url, stream = True).raw)
    except Exception:
        icon_img = None


    icon_photo = ImageTk.PhotoImage(icon_img)
    icon_label = tk.Label(weather_frame, image=icon_photo, bg="#8a90e6")
    icon_label.image = icon_photo
    icon_label.place(x=150, y=40)

    #WEATHER DATA

    temp = weather["temperature"]
    feels_like_temp = weather["perceived temperature"]
    pressure = weather["pressure"]
    country = weather["country"]
    sky = weather["sky"]

    tk.Label(weather_frame, text=f"City: {city}", font=("Arial", 16), fg="white", bg="#8a90e6").place(x=10, y=150)
    tk.Label(weather_frame, text=f"Country: {country}", font=("Arial", 16), fg="white", bg="#8a90e6").place(x=10, y=200)
    tk.Label(weather_frame, text=f"Temperature: {temp}", font=("Arial", 16), fg="white", bg="#8a90e6").place(x=10, y=250)
    tk.Label(weather_frame, text=f"Feels like: {feels_like_temp}", font=("Arial", 16), fg="white", bg="#8a90e6").place(x=10, y=300)
    tk.Label(weather_frame, text=f"Pressure: {pressure}", font=("Arial", 16), fg="white", bg="#8a90e6").place(x=10, y=350)
    tk.Label(weather_frame, text=f"Sky: {sky}", font=("Arial", 16), fg="white", bg="#8a90e6").place(x=10, y=400)

    back_button = ctk.CTkButton(weather_frame, text="Back", width=100, height=40, corner_radius=20,
                                fg_color="#4a5cff", text_color="white", command=back_to_choice)
    
    back_button.place(x = 10, y = 10)


def start_app():
    start_frame.pack_forget()
    start_button.pack_forget()
    choice_frame.pack(fill="both", expand=True)

    tk.Label(choice_frame, text="Choose option", font=("Arial", 30, "bold"), fg="white", bg="#8a90e6").place(x=100, y=130)

    ctk.CTkButton(choice_frame, text="Find my location", width=200, height=40, corner_radius=20,
                  fg_color="#4a5cff", text_color="white", command = find_location_byip).place(x=100, y=250)
    
    ctk.CTkButton(choice_frame, text="Search Location", width=200, height=40, corner_radius=20,
                  fg_color="#4a5cff", text_color="white", command=search_location).place(x=100, y=300)
    

def find_location_byip():
    city = get_location_by_ip()
    if city:
        show_weather(city)
    else:
        tk.Label(weather_frame, text="Location not found", font=("Arial", 20), fg="white", bg="#8a90e6").pack(pady=20)
        


def search_location():
    choice_frame.pack_forget()
    search_frame.pack_forget()
    search_frame.pack(fill="both", expand=True)

    for widget in search_frame.winfo_children():
        widget.destroy()

    tk.Label(search_frame, text="Enter city", font=("Arial", 20), fg="white", bg="#8a90e6").pack(pady=30)
    city_entry = ctk.CTkEntry(search_frame, width=150, height=35, corner_radius=20,
                              fg_color="#4a5cff", text_color="white")
    city_entry.pack(pady=20)
    
    def on_search():
        city = city_entry.get()
        if city:
            show_weather(city)
        else:
            text = tk.Label(search_frame, text="Please enter a city name", font=("Arial", 16), fg="white", bg="#8a90e6").pack(pady=10)

    search_button = ctk.CTkButton(search_frame, text="Search", width=100, height=40, corner_radius=20,
                                  fg_color="#4a5cff", text_color="white", command=on_search)
    search_button.pack(pady=10)
    


def back_to_choice():
    weather_frame.pack_forget()
    search_frame.pack_forget()
    choice_frame.pack(fill="both", expand=True)
    
    

def update_time(label):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    label.config(text=now)
    label.after(1000, update_time, label)

#OKNO GŁÓWNE

root = tk.Tk()
root.title("Weather App")
root.geometry("400x600")
root.minsize(400, 600)
root.configure(bg="#8a90e6")

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


#START FRAME

start_frame = tk.Frame(root, bg="#8a90e6")
start_frame.pack(fill="both", expand = True)

#CHOICE FRAME

choice_frame = tk.Frame(root, bg="#8a90e6")
search_frame = tk.Frame(root, bg="#8a90e6")
weather_frame = tk.Frame(root, bg="#8a90e6")


#start screen icon

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
icon_path = os.path.join(BASE_DIR, "assets", "icon1.png")

img1 = Image.open(icon_path).resize((180, 180))
photo1 = ImageTk.PhotoImage(img1)
start_icon = tk.Label(start_frame, image=photo1, bg="#8a90e6").pack(pady=40)


#title and subtitle

title = tk.Label(
    start_frame,
    text="Weather",
    font=("Arial", 30, "bold"),
    bg="#8a90e6",
    fg="white"
)
title.pack()

subtitle = tk.Label(
    start_frame,
    text="App",
    font=("Arial", 25),
    bg="#8a90e6",
    fg="white"
)
subtitle.pack(pady=(0, 40))

#START BUTTON

start_button = ctk.CTkButton(
    start_frame,
    text="Get Start",
    font=("Arial", 14, "bold"),
    corner_radius=20,
    fg_color="#4a5cff",
    text_color="white",
    width=200,
    height=50,
    command = start_app
)
start_button.pack(pady=40)

#time

time_label = tk.Label(root, text='', font=("Arial", 14, "bold"), fg="white", bg="#8a90e6")
time_label.place(x=250, y=10)
update_time(time_label)


root.mainloop()


