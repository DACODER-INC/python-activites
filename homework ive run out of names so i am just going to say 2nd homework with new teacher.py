import warnings
import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
warnings.filterwarnings('ignore')

digits = load_digits()
pictures, labels = digits.images, digits.target
print(f'Loaded {len(pictures)} handwritten digits')

print('\nPART 1: Digit 0')
print(f'Label: {labels[0]}')
for row in pictures[0]:
    print(''.join('#' if n > 8 else '.' for n in row))

print('\nPART 2: Ready')
rows = pictures.reshape(len(pictures), -1) / 16
train_x, test_x, train_y, test_y = train_test_split(rows, labels, test_size=0.2, random_state=0, stratify=labels)
print(f'{rows.shape[1]} numbers per digit, {len(train_x)} to learn from, {len(test_x)} to test')

print('\nPART 3: Train and test')
model = MLPClassifier(hidden_layer_sizes=(64,), max_iter=300, random_state=0).fit(train_x, train_y)
print(f'Right on {model.score(test_x, test_y):.0%} of new digits')

print('\nPART 4: More data')
for amount in (20, 100, 1437):
    small = MLPClassifier(hidden_layer_sizes=(64,), max_iter=300, random_state=0).fit(train_x[:amount], train_y[:amount])
    print(f'Learned from {amount:4} digits: right on {small.score(test_x, test_y):.0%}')