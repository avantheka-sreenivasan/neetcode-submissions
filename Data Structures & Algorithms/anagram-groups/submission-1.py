class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        arr = {}
        for word in strs:
            key = "".join(sorted(word))
            if key in arr:
                arr[key].append(word)
            else:
                arr[key] = [word]
        return list(arr.values())

        