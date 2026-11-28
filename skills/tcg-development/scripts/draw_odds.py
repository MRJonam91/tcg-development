"""Exact hypergeometric tail for a uniformly shuffled deck."""

import argparse
from fractions import Fraction
import json
from math import comb


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('deck_size', type=int)
    parser.add_argument('target_count', type=int)
    parser.add_argument('draw_count', type=int)
    parser.add_argument('--minimum', type=int, default=1)
    args = parser.parse_args()

    deck, targets, draws, minimum = (
        args.deck_size, args.target_count, args.draw_count, args.minimum,
    )
    if deck < 1:
        parser.error('deck size must be at least 1')
    if not 0 <= targets <= deck:
        parser.error('target count must be between zero and deck size')
    if not 0 <= draws <= deck:
        parser.error('draw count must be between zero and deck size')
    if minimum < 0:
        parser.error('minimum must be non-negative')

    other_cards = deck - targets
    first = max(minimum, draws - other_cards)
    last = min(targets, draws)
    favorable = sum(comb(targets, hits) * comb(other_cards, draws - hits)
                     for hits in range(first, last + 1))
    probability = Fraction(favorable, comb(deck, draws))
    print(json.dumps({
        'model': 'uniform draws without replacement',
        **vars(args),
        'exact_probability': str(probability),
        'probability': float(probability),
    }, indent=2))


if __name__ == '__main__':
    main()
