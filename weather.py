import requests
try:
    q = input("Введіть назву міста : ")
    appid = "f843b8b6e72d1d7b0991f6ebf7a95ef1"
    units = input("Виберіть metric або imperial : ")
    URL = f"https://api.openweathermap.org/data/2.5/weather?q={q}&appid={appid}&units={units}"
    response = requests.get(URL)
    if response.status_code == 200:
        data = response.json()
        city = data["name"]
        country = data["sys"]["country"]
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]
        description = data["weather"][0]["description"]
        print(f"Погода в {city}")
        print(f"Країна : {country}")
        print(f"Температура : {temp}")
        print(f"Вологість : {humidity}")
        print(f"Швидкість вітру : {wind_speed}")
        print(f"Опис погоди : {description}")
    

    elif  response.status_code == 100:
        print("Запит отримано")

    elif response.status_code == 201:
        print("Запит виконано успішно, новий ресурс було створено")

    elif response.status_code == 301:
        print("Ресурс назавжди переміщено на іншу адресу")

    elif response.status_code == 302:
        print("Ресурс тимчасово перенесено на іншу адресу")

    elif response.status_code == 400:
        print("Некоректний запит")

    elif response.status_code == 401:
        print("Несанкціонований доступ, потрібна автентифікація")

    elif response.status_code == 429:
        print("Забагато запитів")

    elif response.status_code == 500:
        print("Будь-яка непередбачувана помилка сервера")

    elif response.status_code == 503:
        print("Сервер тимчасово не може обробляти запити")

    else:
        print("Неправильна назва міста")
          
except Exception as ex:
    print(ex)   
