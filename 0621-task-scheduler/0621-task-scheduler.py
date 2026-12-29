class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        d = {}
        for i in tasks:
            d[i] = d.get(i, 0) + 1
        m = max(d.values())
        count = 0
        for i in d.values():
            if i == m:
                count += 1
        return max(len(tasks), (m-1)*(n+1)+count)