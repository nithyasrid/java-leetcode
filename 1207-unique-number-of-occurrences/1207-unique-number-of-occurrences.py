from collections import Counter
class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        x = Counter(arr).values()
        y = set(x)
        return len(x) == len(y)