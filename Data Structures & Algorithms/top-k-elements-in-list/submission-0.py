class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count={}
        for num in nums:
            count[num]=count.get(num,0) + 1
        
        sorted_pairs = sorted(count.items(), key =lambda p:p[1], reverse=True)
        top_pairs = sorted_pairs[:k]
        
        result =[]
        for pair in top_pairs:
            result.append(pair[0])
        return result
        


        