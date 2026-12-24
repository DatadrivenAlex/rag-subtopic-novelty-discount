# Novelty-Discounted Retrieval Gain

Score ranked passages by how many distinct subtopics they cover without rewarding repetition equally.

## How it works

Each subtopic hit earns a gain multiplied by (1 − alpha) for every earlier hit of the same subtopic. Gains are then discounted by logarithmic rank. Scores are raw alpha-DCG, not normalized.

## Run the demo

Requires Python 3.11+ and no third-party packages.

```sh
python demo.py
python -m unittest -v
```

Expected demo output:

```text
repeated: 1.440
diverse: 2.131
```

## Scope

Educational offline demo with synthetic examples. No external services, real user data, or live model calls. Requires binary subtopic judgments. Compare lists only at the same cutoff and alpha, for the same query.
