from collections import Counter
class Solution:
    def topKFrequent(self, words, k):
        freq=Counter(words)
        return sorted(freq,key=lambda word:(-freq[word],word))[:k]