from collections import defaultdict

def empirical_pmf(samples):
    """
    Given an iterable of integer samples, return a list of (value, probability)
    pairs sorted by value ascending.
    """
    # TODO: Implement the function
    if not(samples):
        return []

    # diccionario de freq
    freq = defaultdict(int)
    for i in range(len(samples)):
        freq[samples[i]] += 1

    # Main algo
    res = []

    for num in freq:
        loc = (num, freq[num]/len(samples))
        res.append(loc)

    return res