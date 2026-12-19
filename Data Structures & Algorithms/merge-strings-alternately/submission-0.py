class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        s = []
        i = 0
        j = 0
        while i < len(word1) and j < len(word2):
            s.append(word1[i])
            i+=1
            s.append(word2[j])
            j+=1
        s.extend(word1[i:])
        s.extend(word2[j:])
        return ''.join(s)
        