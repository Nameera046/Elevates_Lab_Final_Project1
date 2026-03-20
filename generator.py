import itertools
import nltk
from nltk.corpus import wordnet
from typing import List

# Ensure wordnet is downloaded
try:
    nltk.data.find('corpora/wordnet.zip')
except LookupError:
    nltk.download('wordnet', quiet=True)

LEET_SUBS = {
    'a': ['a', '@', '4'],
    'e': ['e', '3'],
    'i': ['i', '1', '!'],
    'o': ['o', '0'],
    's': ['s', '$', '5'],
    't': ['t', '7'],
    'b': ['b', '8'],
    'l': ['l', '1']
}

def get_synonyms(word: str) -> List[str]:
    """Get synonyms for a given word using NLTK WordNet."""
    synonyms = set()
    synonyms.add(word)
    for syn in wordnet.synsets(word):
        for lemma in syn.lemmas():
            syn_word = lemma.name().lower().replace('_', '')
            if syn_word.isalpha():
                synonyms.add(syn_word)
    return list(synonyms)

def generate_leetspeak(word: str) -> List[str]:
    """Generate leetspeak variations of a word."""
    word = word.lower()
    options = []
    for char in word:
        if char in LEET_SUBS:
            options.append(LEET_SUBS[char])
        else:
            options.append([char, char.upper()])
    
    # Cap to avoid memory issues
    variations = [''.join(p) for p in itertools.product(*options)]
    return list(set(variations[:1000]))

def generate_years() -> List[str]:
    """Generate common years to append."""
    return [str(year) for year in range(1990, 2030)] + ['']

def generate_punct() -> List[str]:
    return ['', '!', '@', '#', '$', '123']

def generate_wordlist(name: str = '', date: str = '', pet: str = '') -> List[str]:
    """
    Generate a custom wordlist combining the provided inputs.
    """
    base_words = []
    if name:
        base_words.append(name.strip())
    if date:
        base_words.append(date.strip())
    if pet:
        base_words.append(pet.strip())

    if not base_words:
        return []

    # Get synonyms for all base words
    expanded_words = set()
    for w in base_words:
        syns = get_synonyms(w)
        expanded_words.update(syns)
    
    # Generate variations
    variations = set()
    for w in list(expanded_words)[:20]: # Limit base words to avoid blowing up
        leets = generate_leetspeak(w)
        variations.update(leets)
        
    final_list = set()
    years = generate_years()
    puncts = generate_punct()
    
    # Simple appends
    for v in variations:
        for y in years:
            for p in puncts:
                final_list.add(f"{v}{y}{p}")
                final_list.add(f"{v}{p}{y}")
    
    # Combine base words
    if len(base_words) > 1:
        combs = list(itertools.permutations(base_words, 2))
        for comb in combs:
            combined = comb[0].capitalize() + comb[1].capitalize()
            final_list.add(combined)
            final_list.add(combined + "!")
            final_list.add(combined + "123")
            for y in years:
                if y:
                    final_list.add(combined + y)

    return sorted(list(final_list))

def export_wordlist(wordlist: List[str], filename: str):
    """Write the wordlist to a .txt file."""
    with open(filename, 'w', encoding='utf-8') as f:
        for word in wordlist:
            f.write(word + '\n')
