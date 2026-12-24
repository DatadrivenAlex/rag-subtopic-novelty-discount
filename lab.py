from collections import Counter
from collections.abc import Iterable
from itertools import islice
from math import log2

def novelty_gain(ranking: Iterable[Iterable[str]], *, alpha: float, cutoff: int) -> float:
    if not 0 <= alpha <= 1 or cutoff < 0:
        raise ValueError('alpha must be in [0,1] and cutoff nonnegative')
    seen: Counter[str] = Counter()
    score = 0.0
    for rank, topics in enumerate(islice(ranking, cutoff), start=1):
        unique = set(topics)
        score += sum((1-alpha)**seen[topic] for topic in sorted(unique)) / log2(rank+1)
        seen.update(unique)
    return score
