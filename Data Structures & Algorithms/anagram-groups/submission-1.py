class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        groupMap = {}
        result = []

        for i, word in enumerate(strs):
            sorted_word = "".join(sorted(word))
            if sorted_word in groupMap:
                index = groupMap[sorted_word]
                result[index].append(word)
                continue

            groupMap[sorted_word] = len(result)
            result.append([word])

        return result

            
        