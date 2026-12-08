import re, random
from colorama import Fore, init

init(autoreset=True)

destinations = {

"beaches": ["Bali", "Maldives", "Phuket"],

"mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas"],

"cities": ["Tokyo", "Paris", "New York"]}


jokes = [

"Why don't programmers like nature? Too many bugs!",

"Why did the computer go to the doctor? Because it had a virus!",

"Why do travelers always feel warm? Because of all their hot spots!"

]

def normalize_input(text):
    return re.sub(r'\s+', ' ', text.strip().lower())

def recommend():
    print(Fore.CYAN + 'TravelBot: Beaches, mountains, or cities?')
    preference = input(Fore.YELLOW + 'You: ')
    preference = normalize_input(preference)

    if preference in destinations:
        suggestion = random.choice(destinations[preference])
        print(Fore.GREEN + f'TravelBot: How about {suggestion}')
        print(Fore.CYAN + 'TravelBot: Do you like it (yes/no)')
        answer = input(Fore.YELLOW + 'You: ').lower()

        if answer == 'yes':
            print(Fore.GREEN + f'TravelBot: Awesome! Enjoy {suggestion}')
        elif answer == 'no':
            print(Fore.RED + "TravelBot: Let's try another.")
            recommend()
        else:
            print(Fore.RED + 'TravelBot: Ill suggest again.')
            recommend()
    else:
        print(Fore.RED + 'TravelBot: Sorry, I dont have that type of destination.')
        recommend()

def packing_tips():
    print(Fore.CYAN + 'TravelBot: Where to?')
    location = normalize_input(input(Fore.YELLOW + 'You: '))
    print(Fore.CYAN + 'TravelBot: How many days?')
    days = input(Fore.YELLOW + 'You: ')

    print(Fore.GREEN + f"TravelBot: Packing tips for {days} days in {location}:")
    print(Fore.GREEN + "- Pack versatile clothes.")
    print(Fore.GREEN + "- Bring chargers/adapters.")
    print(Fore.GREEN + "- Check the weather forecast.")

def tell_time():
    print(Fore.CYAN + 'TravelBot: Where do you want to check the time.')
    time_input = input(Fore.YELLOW + 'You: ').lower()
    if time_input == 'bali':
        print(Fore.GREEN + 'TravelBot: The time in Bali is 7:39 AM')
    elif time_input == 'maldives':
        print(Fore.GREEN + 'TravelBot: The time in The Maldives is 3:07 PM')
    elif time_input == 'phuket':
        print(Fore.GREEN + 'TravelBot: The time in Phuket is 9:12 AM')
    elif time_input == 'swiss alps':
        print(Fore.GREEN + 'TravelBot: The time in The Swiss Alps is 1:59 AM')
    elif time_input == 'rocky mountains':
        print(Fore.GREEN + 'TravelBot: The time in The Rocky Mountains is 8:28 PM')
    elif time_input == 'himalayas':
        print(Fore.GREEN + 'TravelBot: The time in The Himalayas is 1:17 PM')
    elif time_input == 'tokyo':
        print(Fore.GREEN + 'TravelBot: The time in Tokyo is 5:41 PM')
    elif time_input == 'paris':
        print(Fore.GREEN + 'TravelBot: The time in Paris is 1:12 PM')
    elif time_input == 'new york':
        print(Fore.GREEN + 'TravelBot: The time in New York is 9:41 AM')
    else:
        print(Fore.RED + 'TravelBot: Sorry I didnt understand and remember the destinations are space sensitive so please dont add extra spaces to the end')

def booking():
    print(Fore.CYAN + 'TravelBot: Where do you want me to book you a hotel for?')
    where_input = input(Fore.YELLOW + 'You: ')
    print(Fore.CYAN + 'TravelBot: And for how many days')
    days_input = int(input(Fore.YELLOW + 'You: '))
    print(Fore.GREEN + f'TravelBot: Done. I have booked you a hotel in {where_input} for {days_input} days.')
def tell_joke():
    print(Fore.YELLOW + f'TravelBot: {random.choice(jokes)}')
def show_help():
    print(Fore.MAGENTA + "\nI can:")
    print(Fore.GREEN + "- Suggest travel spots (say 'recommendation')")
    print(Fore.GREEN + "- Offer packing tips (say 'packing')")
    print(Fore.GREEN + "- Tell a joke (say 'joke')")
    print(Fore.GREEN + '- Tell you the time in all of the destinations I give you (say "time")')
    print(Fore.GREEN + '- Book you a hotel (say "booking")')
    print(Fore.CYAN + "Type 'exit' or 'bye' to end.\n")

def chat():
    print(Fore.CYAN + 'Hello Im TravelBot.')
    name = input(Fore.YELLOW + 'Your Name? ')
    print(Fore.GREEN + f'Nice to meet you, {name}!')

    show_help()

    while True:
        user_input = input(Fore.YELLOW + f"{name}: ")
        user_input = normalize_input(user_input)

        if "recommend" in user_input or "suggest" in user_input:
            recommend()
        elif "pack" in user_input or "packing" in user_input:
            packing_tips()
        elif "joke" in user_input or "funny" in user_input:
            tell_joke()
        elif 'help' in user_input:
            show_help()
        elif 'time' in user_input:
            tell_time()
        elif 'thank you' in user_input or 'thanks' in user_input:
            print(Fore.GREEN + 'TravelBot: Awww. Your very welcome! ')
        elif 'booking' in user_input:
            booking()
        elif 'exit' in user_input or 'bye' in user_input:
            print(Fore.CYAN + 'TravelBot: Safe Travels! Goodbye!')
            break
        else:
            print(Fore.RED + 'TravelBot: Sorry I didnt understand. Could you please rephrase')

if __name__ == '__main__':
    chat()