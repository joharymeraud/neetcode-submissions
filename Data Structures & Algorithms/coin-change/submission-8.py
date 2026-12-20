class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        l=[float("inf") for i in range(amount+1)]
        l[0]=0
        for i in range(min(coins),amount+1):
            possibilities = [l[i-coin] for coin in coins if i-coin >=0]
            l[i]=1+min(possibilities)
        if l[amount]==float("inf"):return -1
        return l[amount]





        