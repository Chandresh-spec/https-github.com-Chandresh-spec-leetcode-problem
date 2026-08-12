class Solution:
    def maxScore(self, cardPoints: List[int], k: int) -> int:
        sum_of=sum(cardPoints[0:k])
        maxi=sum_of
        n=len(cardPoints)
        for i in range(k):

            

            sum_of-=cardPoints[k-i-1]
            sum_of+=cardPoints[n-i-1]

            maxi=max(maxi,sum_of)


        return maxi       







    




            
            
        