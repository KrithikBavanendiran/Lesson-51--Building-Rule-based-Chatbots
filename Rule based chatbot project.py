import re, random
from colorama import Fore, init
from datetime import datetime
import pytz

init(autoreset=True)

destinations={
    "beaches": ["Bali", "Maldives", "Phuket"],
    "mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas"],
    "cities": ["Tokyo", "Paris", "New York"]
}
jokes=[
    "Why don't programmers like nature? Too many bugs",
    "Why did the computer go to the doctor? Because it had a virus",
    "Why do travelers always feel warm? Because of all thier hotspots"
]
news_headlines=[
    "There has been a disastrous earthquake in Japan",
    "Nvidia's stock market is rising rapidly",
    "Global warming is at an all time high",
    "News Story: Murder in supermarket"
]

def normalize_input(text):
    return re.sub(r"\s+", " ", text.strip().lower())

def recommend():
    print(Fore.CYAN + "TravelBot: Beaches, mountains or cities?")
    preference= input(Fore.YELLOW+"You: ")
    preference= normalize_input(preference)

    if preference in destinations:
        suggestion= random.choice(destinations[preference])
        print(Fore.GREEN+f"TravelBot: How about {suggestion}?")
        print(Fore.CYAN+"TravelBot: Do you like it? (yes/no)")
        answer= input(Fore.YELLOW+"You: ").lower()

        if answer=="yes":
            print(Fore.GREEN+f"TravelBot: Awesome! Enjoy {suggestion}")
        elif answer=="no":
            print(Fore.RED+"TravelBot: Let's try another. ")
            recommend()
        else:
            print(Fore.RED+"TravelBot: I'll suggest again. ")
            recommend()
    else:
        print(Fore.RED+"TravelBot: Sorry, I don't have that type of destination.")

    show_help()

def packing_tips():
    print(Fore.CYAN+"TravelBot: Where to?")
    location=normalize_input(input(Fore.YELLOW+"You: "))
    print(Fore.CYAN+"TravelBot: How many days")
    days=input(Fore.YELLOW+"You: ")

    print(Fore.GREEN+f"TravelBot: Packing tips for {days} days in {location}:")
    print(Fore.GREEN+"- Pack versatile clothes.")
    print(Fore.GREEN+"- Bring chargers/adapters.")
    print(Fore.GREEN+"- Check the weather forecast.")

def tell_joke():
    print(Fore.YELLOW+f"TravelBot: {random.choice(jokes)}")

def show_help():
    print(Fore.MAGENTA+"\nI can:")
    print(Fore.GREEN+"- Suggest travel spots (say 'recommendation')")
    print(Fore.GREEN+"- Offer packing tips (say 'packing')")
    print(Fore.GREEN+"- Tell a joke (say 'joke)")
    print(Fore.GREEN+"- To get the weather (say 'weather')")
    print(Fore.GREEN+"- For some news (say 'news')")
    print(Fore.GREEN+"- For the local time in a country (say 'time')")
    print(Fore.CYAN+"Type 'exit' or 'bye' to end.\n")

def weather():
    print(Fore.GREEN+"TravelBot: Which country's weather do you want to know? Mexico(M) Canada(C) France(F)")
    country=input(Fore.YELLOW+"You: ").upper()
    if country=="F":
        print(Fore.GREEN+"TravelBot: The temperature in France is 13C and it is raining and windy")
    elif country=="M":
        print(Fore.GREEN+"TravelBot: The temperature in Mexico is 26C and it is sunny and humid")
    elif country=="C":
        print(Fore.GREEN+"TravelBot: The temperature in Canada is -15C and it is snowing and heavy gusts")
    else:
        print(Fore.RED+"TravelBot: Did you type the correct letter?")
        weather()

def news():
    print(Fore.MAGENTA+f"TravelBot: {random.choice(news_headlines)}")

from datetime import datetime
import pytz

def time():

    timezones = {
        'New York': 'America/New_York',
        'London': 'Europe/London',
        'Tokyo': 'Asia/Tokyo',
        'Sydney': 'Australia/Sydney',
        'Mumbai': 'Asia/Kolkata',
        'Paris': 'Europe/Paris',
        'Dubai': 'Asia/Dubai',
        'Los Angeles': 'America/Los_Angeles'
    }

    print(Fore.MAGENTA+"Travel Bot: Enter the name of the city.")
    print(Fore.GREEN+" Dubai\n London\n Tokyo\n Sydney\n Mumbai\n Paris\n Dubai\n Los Angeles\n ")
    city=input(Fore.YELLOW+"You: ").title()
    timezone = timezones.get(city)

    if timezone:
        utc_time = datetime.now(pytz.utc)
        local_time = utc_time.astimezone(pytz.timezone(timezone))
        print(Fore.GREEN+f"Current time in {city}: {local_time.strftime('%Y-%m-%d %H:%M:%S')}")
    else:
        print(Fore.RED+"I think you spelt the city wrong")


def chat():
    print(Fore.CYAN+"Hello I'm TravelBot.")
    name=input(Fore.YELLOW+"Your name? ")
    print(Fore.GREEN+f"Nice to meet you, {name}!")

    show_help()

    while True:
        user_input=input(Fore.YELLOW+ f"{name}: ")
        user_input=normalize_input(user_input)

        if "recommend" in user_input or "suggest" in user_input:
            recommend()
        elif "pack" in user_input or "packing" in user_input:
            packing_tips()
        elif "joke" in user_input or "funny" in user_input:
            tell_joke()
        elif "weather" in user_input or "temperature" in user_input:
            weather()
        elif "news" in user_input or "events" in user_input:
            news()
        elif "time" in user_input or "date" in user_input:
            time()
        elif "exit" in user_input or "bye" in user_input:
            print(Fore.CYAN+"TravelBot: Safe travels! Goodbye!")
            break
        else:
            print(Fore.RED+"TravelBot: Could you rephrase?")

if __name__=="__main__":
    chat()