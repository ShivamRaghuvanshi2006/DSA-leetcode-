class Solution:
    def maximumPopulation(self, logs: list[list[int]]) -> int:
        best_year=logs[0][0]; best=-1
        for y in range(1950,2051):
            c=sum(1 for b,d in logs if b<=y<d)
            if c>best: best=c; best_year=y
        return best_year
