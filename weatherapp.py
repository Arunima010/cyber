import sys
sys.path.append(r'c:\users\itzav\appdata\local\packages\pythonsoftwarefoundation.python.3.11_qbz5n2kfra8p0\localcache\local-packages\python311\site-packages')
from tkinter import *
from tkinter import messagebox as mb
from PIL import Image
from timezonefinder import TimezoneFinder
from datetime import datetime
import matplotlib.pyplot as plt
import json
import requests

def get_coordinates(location):
    url = f"https://nominatim.openstreetmap.org/search?q={location}&format=json"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        if data:
            lat = float(data[0]['lat'])
            lon = float(data[0]['lon'])
            return lat, lon
    return None, None

# List of locations for which we want to get coordinates
locations_list = [
    "Andhra Pradesh", "Arunachal Pradesh", "Assam", "Bihar", "Chhattisgarh",
    "Goa", "Gujarat", "Haryana", "Himachal Pradesh", "Jammu and Kashmir",
    "Jharkhand", "Karnataka", "Kerala", "Madhya Pradesh", "Maharashtra",
    "Manipur", "Meghalaya", "Mizoram", "Nagaland", "Odisha", "Punjab",
    "Rajasthan", "Sikkim", "Tamil Nadu", "Telangana", "Tripura",
    "Uttar Pradesh", "Uttarakhand", "West Bengal", "Andaman and Nicobar Islands",
    "Chandigarh", "Dadra and Nagar Haveli", "Daman and Diu", "Lakshadweep",
    "National Capital Territory of Delhi", "Puducherry"
]

# Dictionary to store location names and their coordinates
locations = {}

# Populate the locations dictionary with coordinates
for location in locations_list:
    lat, lon = get_coordinates(location)
    if lat is not None and lon is not None:
        locations[location] = (lat, lon)

def getTemperatures(location):
    lat, lon = locations[location]
    req = requests.get(f'https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&hourly=temperature_2m')
    req = json.loads(req.text)
    temperatures = req['hourly']['temperature_2m']
    times = req['hourly']['time']
    return times, temperatures

# Your existing code continues here...
root=Tk()
root.title("Weather Application")
root.configure(bg='royal blue1')
root.geometry("900x500+300+200")

bg = PhotoImage(file =r"C:\Users\itzav\Downloads\hey4.png")

bg_label = Label(root, image=bg)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

def get_weather():
    global city
    city=city_input.get()
    api_key='4e9252e05a3a2e522bf2ebc56961353f'
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
    response=requests.get(url)

    if response.status_code==200:
        data=response.json()
        temp=data['main']['temp']-273.15
        humidity=data['main']['humidity']
        pressure=data['main']['pressure']
        wind=(data['wind']['speed'])*3.6
        epoch_time=data['dt']
        date_time=datetime.fromtimestamp(epoch_time)
        desc=data['weather'][0]['description']
        cloudy=data['clouds']['all']
        
        current_datetime_str=date_time.strftime("%Y-%m-%d%H:%M:%S")

        timelabel.config(text=str(date_time))
        temp_field.insert(0,'{:.2f}'.format(temp)+" celcius")
        pressure_field.insert(0,str(pressure)+" hPa")
        humid_field.insert(0,str(humidity)+"%")
        wind_field.insert(0,'{:.2f}'.format(wind)+" km/h")
        cloud_field.insert(0,str(cloudy)+"%")
        desc_field.insert(0,str(desc))

         # Get temperature data for the current city and plot the graph
        times, temperatures = getTemperatures(city)
        plt.figure(figsize=(10, 5))
        plt.plot(times, temperatures, marker='o')
        plt.xlabel('Time')
        plt.ylabel('Temperature (°C)')
        plt.title(f'Temperature Forecast for {city}')
        plt.xticks(rotation=45)
        plt.grid(True)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        plt.show()
        
    else:
        mb.showerror("Error","City not found.Enter a valid city name.")
        city_input.delete(0,END)

def show_weather_report(report_text):
    print("Showing weather report...")
    report_window = Toplevel(root)
    report_window.title("Weather Report")
    report_window.geometry("400x300")
    report_window.configure(bg='royal blue1')
    
    report_text_widget = Text(report_window, wrap=NONE, bg='royal blue1', fg='white', font=("Helvetica", 12))
    report_text_widget.insert(END, report_text)
    report_text_widget.pack(fill=BOTH, expand=True, padx=10, pady=10)
    
def reset():
    city_input.delete(0,END)
    temp_field.delete(0,END)
    pressure_field.delete(0,END)
    humid_field.delete(0,END)
    wind_field.delete(0,END)
    cloud_field.delete(0,END)
    desc_field.delete(0,END)
    timelabel.config(text='')

def get_forecast():
    #url1='https://wttr.in/{}.png'.format(city)
    print("Fetching weather forecast...")
    url1=f"https://wttr.in/{city}"
    response1=requests.get(url1)
    if response1.status_code==200:
        forecast_text=response1.text
        print("Weather forecast:")
        print(forecast_text)
        show_weather_report(forecast_text)
    else:
        print("Error fetching forecast data.")

btn_forecast = Button(root, text='Weather Forecast1', width=14, font=12, bg='lime green', command=get_forecast)
btn_forecast.grid(row=2, column=3, padx=5, pady=5)  # Adjust the grid position as needed

title=Label(root,text='Weather Detection and forecast',fg='yellow',bg='royal blue1',font=("Helvetica",15,'bold'))
label1=Label(root,text='Enter the city name:',font=("Helvetica",15,'bold'),bg='royal blue1')
city_input=Entry(root,width=24,fg='red2',font=("Helvetica",12,'bold'),relief=GROOVE)
timelabel=Label(root,text='',bg='royal blue1',font=("Helvetica",14,'bold'),fg='yellow')

btn_submit=Button(root,text='Get Weather',width=10,font=12,bg='lime green',command=get_weather)
btn_reset=Button(root,text='Reset',font=12,bg='lime green',command=reset)

label2=Label(root,text="Temperature:",font=("Helvetica",15,'bold'),bg='royal blue1')
label3=Label(root,text="Pressure:",font=("Helvetica",15,'bold'),bg='royal blue1')
label4=Label(root,text="Humidity:",font=("Helvetica",15,'bold'),bg='royal blue1')
label5=Label(root,text="Wind:",font=("Helvetica",15,'bold'),bg='royal blue1')
label6=Label(root,text="Cloudiness:",font=("Helvetica",15,'bold'),bg='royal blue1')
label7=Label(root,text="Description:",font=("Helvetica",15,'bold'),bg='royal blue1')

temp_field=Entry(root,width=24,font=11)
pressure_field=Entry(root,width=24,font=11)
humid_field=Entry(root,width=24,font=11)
wind_field=Entry(root,width=24,font=11)
cloud_field=Entry(root,width=24,font=11)
desc_field=Entry(root,width=24,font=11)

btn_submit.grid(row=2,column=1,pady=5)
btn_forecast.grid(row=2,column=2,pady=5)
label1.grid(row=1,column=0,padx=5,pady=5,sticky='W')
label2.grid(row=3,column=0,padx=5,pady=5,sticky='W')
label3.grid(row=4,column=0,padx=5,pady=5,sticky='W')
label4.grid(row=5,column=0,padx=5,pady=5,sticky='W')
label5.grid(row=6,column=0,padx=5,pady=5,sticky='W')
label6.grid(row=7,column=0,padx=5,pady=5,sticky='W')
label7.grid(row=8,column=0,padx=5,pady=5,sticky='W')

city_input.grid(row=1,column=1,padx=5,pady=5)
temp_field.grid(row=3,column=1,padx=5,pady=5)
pressure_field.grid(row=4,column=1,padx=5,pady=5)
humid_field.grid(row=5,column=1,padx=5,pady=5)
wind_field.grid(row=6,column=1,padx=5,pady=5)
cloud_field.grid(row=7,column=1,padx=5,pady=5)
desc_field.grid(row=8,column=1,padx=5,pady=5)
btn_reset.grid(row=9,column=1,padx=5,pady=5)
timelabel.grid(row=10,column=1,padx=5,pady=5)


root.mainloop()
