import numpy as np

lexicon = {}

def update_lexicon(current: str, next_word: str) -> None:
    if current not in lexicon:
        lexicon[current] = {next_word: 1}
        return

    options = lexicon[current]

    if next_word not in options:
        options[next_word] = 1
    else:
        options[next_word] += 1

    lexicon[current] = options

# Populate lexicon
with open('dataset.txt', 'r', encoding='utf-8') as dataset:
    for line in dataset:
        words = line.strip().split()
        for i in range(len(words) - 1):
            update_lexicon(words[i], words[i+1])

# Adjust probability
for word, transition in lexicon.items():
    total = sum(transition.values())
    transition = {key: value / total for key, value in transition.items()}
    lexicon[word] = transition

# Predict next word
line = input("> ")
word = line.strip().split()[-1]

if word not in lexicon:
    print("Word not found")
else:
    options = lexicon[word]
    predicted = np.random.choice(list(options.keys()), p=list(options.values()))
    print(line + " " + predicted)