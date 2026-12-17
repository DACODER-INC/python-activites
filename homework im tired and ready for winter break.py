import random
import time
import pandas as pd
from textblob import TextBlob
from colorama import init, Fore

init(autoreset=True)
try:
    df = pd.read_csv('imdb_top_1000.csv')
except FileNotFoundError:
    print(Fore.RED + "Error: The file 'imdb_top_1000.csv' was not found")
    raise SystemExit

genres = sorted({g.strip() for xs in df['Genre'].dropna().str.split(', ') for g in xs})

def dots():
    for _ in range(3):
        print(Fore.YELLOW + '.', end='', flush=True)
        time.sleep(0.5)

def senti(p):
    return 'Positive 😊' if p > 0 else 'Negative 😔' if p < 0 else 'Neutral 😐'

def recommend(genre=None, mood=None, rating=None, n=5):
    d = df

    if genre:
        d = d[d["Genre"].str.contains(genre, case=False, na=False)]

    if rating is not None:
        d = d[d["IMDB_Rating"] >= rating]

    if d.empty:
        return "No suitable movie recommendations found."

    out = []

    for _, r in d.sample(frac=1).reset_index(drop=True).iterrows():
        ov = r.get('Overview')

        if pd.isna(ov):
            continue

        pol = TextBlob(ov).sentiment.polarity

        if mood:
            mood_pol = TextBlob(mood).sentiment.polarity

            if mood_pol > 0 and pol <= 0:
                continue
            elif mood_pol < 0 and pol >= 0:
                continue

        out.append((r['Series_Title'], pol))

        if len(out) == n:
            break

    return out if out else 'No suitable movie recommendations found.'

def show(recs, name):
    print(Fore.YELLOW + f'\n🍿 AI-Analyzed Movie Recommendations for {name}:')
    for i, (t, p) in enumerate(recs, 1):
        print(f'{Fore.CYAN}{i}. 🎥 {t} (Polarity: {p:.2f}, {senti(p)})')

def random_movie():
    wh = random.choice(list(df['Series_Title']))
    print(f'Here is your random movie: {wh}')
def get_genre():

    print(Fore.GREEN + "Available Genres: ", end="")
    for i, g in enumerate(genres, 1):
        print(f"{Fore.CYAN}{i}. {g}")
    print()

    while True:
        x = input(Fore.YELLOW + 'Enter genre number or name: ').strip()

        if x.isdigit() and 1 <= int(x) <= len(genres):
            return genres[int(x) - 1]

        x = x.title()

        if x in genres:
            return x

        print(Fore.RED + 'Invalid Input. Try again. \n')


def get_rating():

    while True:
        x = input(Fore.YELLOW + "Enter minimum IMDB rating (7.6-9.3) or 'skip': ").strip()

        if x.lower() == "skip":
            return None

        try:
            r = float(x)

            if 7.6 <= r <= 9.3:
                return r

            print(Fore.RED + "Rating out of range. Try again.\n")

        except ValueError:
            print(Fore.RED + "Invalid input. Try again.\n")


print(Fore.BLUE + '🎥 Welcome to your Personal Movie Recommendation Assistant! 🎥\n')

name = input(Fore.YELLOW + 'Whats your name? ').strip()

print(f'\n{Fore.GREEN}Great to meet you {name}!\n')
print(Fore.BLUE + '\n🔍 Lets find the perfect movie for you!\n')
def movie_choice():
    yh = input(Fore.CYAN + 'Do you want a random movie or an AI assisted recommendation (AI for AI recommendation or random for a random movie): ').strip().upper()

    if yh == 'AI':
        genre = get_genre()
        mood = input(Fore.YELLOW + 'How do you feel today? (Describe your mood): ').strip()

        print(Fore.BLUE + "\nAnalyzing mood", end="", flush=True)
        dots()

        mp = TextBlob(mood).sentiment.polarity

        md = "positive 😊" if mp > 0 else "negative 😞" if mp < 0 else "neutral 😐"

        print(f"\n{Fore.GREEN}Your mood is {md} (Polarity: {mp:.2f}).\n")

        rating = get_rating()

        print(f"{Fore.BLUE}\nFinding movies for {name}", end="", flush=True)
        dots()

        recs = recommend(genre=genre, mood=mood, rating=rating, n=5)

        print(Fore.RED + recs + "\n") if isinstance(recs, str) else show(recs, name)

        while True:
            a = input(Fore.YELLOW + '\nWould you like more recommendations? (yes/no): ').strip().lower()
            
            if a == 'no':
                print(Fore.GREEN + f'\nEnjoy your movie picks, {name}! 🎬🍿')
                break

            if a == 'yes':
                recs = recommend(genre=genre, mood=mood, rating=rating, n=5)
                print(Fore.RED + recs + '\n') if isinstance(recs, str) else show(recs, name)

            else:
                print(Fore.RED + 'Invalid choice. Try again. \n')

    elif yh == 'RANDOM':
        random_movie()
movie_choice()