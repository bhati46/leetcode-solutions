class Solution:
    def minimumCardPickup(self, cards: list[int]) -> int:
        d=dict()
        result=float('inf')
        n=len(cards)
        if n==1 :
            return -1
        d[cards[0]] = 0
        for i in range(1,n):
            if cards[i] in d:
                result=min(result,i-d[cards[i]]+1)
                d[cards[i]] = i
            else:
                d[cards[i]] = i
        return result if result!= float('inf') else -1