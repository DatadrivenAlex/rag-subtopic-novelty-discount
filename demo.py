from lab import *

for name, topics in [('repeated', [{'setup'}, {'setup'}, {'setup'}]), ('diverse', [{'setup'}, {'billing'}, {'returns'}])]:
    print(f'{name}: {novelty_gain(topics, alpha=0.5, cutoff=3):.3f}')
