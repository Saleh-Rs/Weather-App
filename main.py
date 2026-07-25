from tkinter import *
from PIL import Image, ImageTk
import requests

API_KEY = '1942cfbad5582ac26ca3d9bb34ca1be6'

weather_translate = {
    'clear sky': 'آسمان صاف',
    'few clouds': 'کمی ابری',
    'scattered clouds': 'ابرهای پراکنده',
    'broken clouds': 'نیمه ابری',
    'overcast clouds': 'کاملا ابری',
    'light rain': 'باران ملایم',
    'moderate rain': 'باران',
    'heavy intensity rain': 'باران شدید',
    'thunderstorm': 'رعد و برق',
    'snow': 'برف',
    'mist': 'مه',
    'fog': 'مه غلیظ'}

icons = {
    'clear sky': 'icons/Clear.png',
    'few clouds': 'icons/Few_clouds.png',
    'scattered clouds': 'icons/Scattered_clouds.png',
    'broken clouds': 'icons/Broken_clouds.png',
    'overcast clouds': 'icons/Overcast_clouds.png',
    'light rain': 'icons/Light_rain.png',
    'moderate rain': 'icons/Moderate_rain.png',
    'heavy intensity rain': 'icons/Heavy_rain.png',
    'thunderstorm': 'icons/Thunderstorm.png',
    'snow': 'icons/Snow.png',
    'mist': 'icons/Mist.png',
    'fog': 'icons/Fog.png'
}


def search():
    city = city_entry.get()
    if city == '' or city == '...نام شهر را وارد کنید':
        result_label.config(
            text='لطفا نام یک شهر را وارد کنید', font=('', 17, 'bold'))
        return
    url = (
        f'https://api.openweathermap.org/data/2.5/weather'f'?q={city}&appid={API_KEY}&units=metric')

    try:
        response = requests.get(url)
        data = response.json()

        if data['cod'] == 200:
            city_name = data['name']
            temp = data['main']['temp']
            humidity = data['main']['humidity']
            wind = data['wind']['speed']
            weather = data['weather'][0]['description']
            feels_like = data['main']['feels_like']
            temp_min = data['main']['temp_min']
            temp_max = data['main']['temp_max']
            pressure = data['main']['pressure']
            country = data['sys']['country']
            visibility = data['visibility'] / 1000
            icon_path = icons.get(weather, 'icon/Unknown.png')
            image = Image.open(icon_path)
            image = image.resize((330, 330))

            photo = ImageTk.PhotoImage(image)

            icon_label.config(image=photo)
            icon_label.image = photo

            weather = weather_translate.get(weather, weather)

            result_label.config(text=f'''{city_name} : نام شهر
    {country} : کشور
    {temp} C : دمای فعلی
    {feels_like} C : دمای احساسی
    {temp_min} C : حداقل دما
    {temp_max} C : حداکثر دما
    وضعیت : {weather}
    {humidity} % : رطوبت
    {wind} m/s : سرعت باد
    {pressure} hPa : فشار هوا
    {visibility} km : میزان دید''')

        else:
            result_label.config(text='شهر پیدا نشد')
            icon_label.config(image='')
            icon_label.image = None
    except:
        result_label.config(text='اتصال به اینترنت برقرار نیست')


def clear():
    city_entry.delete(0, END)
    city_entry.config(fg="black")
    result_label.config(text='اطلاعات')
    icon_label.config(image='')
    icon_label.image = None


def clear_placeholder(event):
    if city_entry.get() == '...نام شهر را وارد کنید':
        city_entry.delete(0, END)
        city_entry.config(fg='black')


def add_placeholder(event):
    if city_entry.get() == '':
        city_entry.insert(0, '...نام شهر را وارد کنید')
        city_entry.config(fg="#747474")


window = Tk()
window.title('Weather App')
window.geometry('800x750+500+150')
window.resizable(False, False)
window.config(bg="#c3f9ff")

line1 = Label(window, bg="#d7c900")
line1.place(width=352, height=11, x=44, y=300)
line2 = Label(window, bg="#d7c900")
line2.place(width=11, height=340, x=44, y=303)
line3 = Label(window, bg="#d7c900")
line3.place(width=352, height=11, x=44, y=641)
line4 = Label(window, bg="#d7c900")
line4.place(width=11, height=340, x=385, y=303)


title_label = Label(window, bg="#d7c900")
title_label.place(width=805, height=60)

title = Label(window, text='برنامه هواشناسی', font=(
    '', 23, 'bold'), bg="#d7c900", fg='black')
title.place(width=230, height=50, x=285, y=5)

city_entry = Entry(window, font=('', 20), justify='center')
city_entry.place(width=230, height=55, x=285, y=80)
city_entry.insert(0, '...نام شهر را وارد کنید')
city_entry.config(fg="#747474")
city_entry.bind('<FocusIn>', clear_placeholder)
city_entry.bind('<FocusOut>', add_placeholder)

search_btn = Button(window, text='🔍جستجو', font=(
    '', 21), bg="#d7c900", fg='black', bd=2, command=search)
search_btn.place(width=180, height=55, x=190, y=160)

clear_btn = Button(window, text='پاک کردن', font=(
    '', 21, 'bold'), bg="#d7c900", fg='black', bd=2, command=clear)
clear_btn.place(width=180, height=55, x=430, y=160)

result_label = Label(window, text='اطلاعات',
                     font=('', 21, 'bold'), justify='right')
result_label.place(width=340, height=420, x=440, y=265)

icon_label = Label(window, bg="#c3f9ff")
icon_label.place(width=330, height=330, x=55, y=311)
mainloop()
