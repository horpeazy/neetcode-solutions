class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if not s or not t:
            return True

        sMap = {}
        tMap = {}

        for char in s:
            sMap[char] = sMap.get(char, 0) + 1

        for char in t:
            tMap[char] = tMap.get(char, 0) + 1

        if sMap.keys() != tMap.keys():
            return False

        for k, v in sMap.items():
            if tMap[k] != sMap[k]:
                return False

        return True