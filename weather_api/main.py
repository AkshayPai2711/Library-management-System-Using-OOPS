from weather import get_weather
while True:
    city=input("Enter City Name:\n")
    if city.lower()=="quit":
        print("Thank You!!!")
        break

    data=get_weather(city)
    
    print("City:", data['location']['name'])
    print("Country:", data['location']['country'])
    print("Temperature:", data['current']['temp_c'], "°C")
    print("Humidity:", data['current']['humidity'], "%")
    print("Condition:", data['current']['condition']['text'])
