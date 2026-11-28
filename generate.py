"""Construct the teaching dataset. Each row records one rental checkout."""
import csv
import random
from pathlib import Path

rng = random.Random(28)
items = ['Camera', 'Audio recorder', 'Projector', 'Memory card', 'Tripod', 'Microphone', 'Screen']
with Path(__file__).with_name('baskets.csv').open('w', newline='') as stream:
    writer = csv.writer(stream, lineterminator='\n')
    writer.writerow(['basket_id', 'items'])
    for number in range(1, 601):
        primary = rng.choices(items[:3], weights=[5, 3, 2])[0]
        probs = {'Camera': [.76, .58, .15, .05],
                 'Audio recorder': [.79, .12, .64, .03],
                 'Projector': [.12, .12, .08, .72]}[primary]
        basket = [primary] + [i for i, p in zip(items[3:], probs) if rng.random() < p]
        writer.writerow([number, '|'.join(basket)])
