class Solution:
    def secondHighest(self, s: str) -> int:
        arr = set()
        for i in s:
            if i.isnumeric():
                arr.add(int(i))
        lst = list(arr)
        lst.sort()
        if len(lst)>=2:
            return lst[-2]
        return -1