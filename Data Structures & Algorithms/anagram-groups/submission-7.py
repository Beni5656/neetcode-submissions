class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}
        result = []

        for i, word in enumerate(strs):
            count = [0] * 26

            for i, character in enumerate(word):
                value = ord(character) - ord('a')
                count[value] = count[value] + 1
            
            key = tuple(count)

            if key not in anagrams.keys():
                anagrams[key] = []

            anagrams[key].append(word)
        
        for key, value in anagrams.items():
            result.append(value)
        
        return result