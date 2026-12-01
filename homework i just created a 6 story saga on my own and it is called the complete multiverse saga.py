from textblob import TextBlob
POSITIVE, NEGATIVE = 0.25, -0.25
feedback = ["The pasta was delicious and the staff were friendly.", "The queue was too long and the soup was cold.", "Lunch was okay.", "I love the new fruit salad!", "The chairs are broken and the room is dirty.", "Great, they forgot my order again.", "The pizza on Friday is amazing.", "Food is served at noon.",]
print(f"{len(feedback)} feedback cards")

print('\nPART 1: Scores')
scores = [TextBlob(card).sentiment.polarity for card in feedback]
for card, score in zip(feedback, scores):
    print(f'{score:+.2f} {card}')

print('\nPART 2: Moods')
moods = []
for score in scores:
    if score > POSITIVE:
        moods.append('Positive')
    elif score < NEGATIVE:
        moods.append('Negative')
    else:
        moods.append('Neutral')
for mood in ('Positive', 'Neutral', 'Negative'):
    print(f'{mood}: {moods.count(mood)}')


print('\nPART 3: Best and worst')
best, worst = scores.index(max(scores)), scores.index(min(scores))
print(f'Best ({scores[best]:+.2f}): {feedback[best]}')
print(f'Worst ({scores[worst]:+.2f}): {feedback[worst]}')

print('\nPART 4: Clues for the worst card')
for words, score, _, _ in TextBlob(feedback[worst]).sentiment_assessments.assessments:
    print(f'{' '.join(words)} {score:+.2f}')