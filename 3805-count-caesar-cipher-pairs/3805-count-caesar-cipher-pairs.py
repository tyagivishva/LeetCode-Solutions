class Solution(object):
    def countPairs(self, words):
        freq = {}
        pairs = 0
        
        for word in words:
            diffs = []
            for k in range(len(word) - 1):
                diff = (ord(word[k + 1]) - ord(word[k])) % 26
                diffs.append(diff)
            key = tuple(diffs)

            pairs += freq.get(key, 0)
            freq[key] = freq.get(key, 0) + 1

        return pairs





