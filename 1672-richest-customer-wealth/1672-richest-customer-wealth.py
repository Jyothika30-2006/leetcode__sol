class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        total=0
        for row in accounts:
            w=sum(row)
            total=max(total,w)
        return total
            

        