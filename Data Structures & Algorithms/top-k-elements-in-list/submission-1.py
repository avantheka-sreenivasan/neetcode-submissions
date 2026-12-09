class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        arr = {}

        for num in nums:
            if num in arr:
                arr[num]+=1
            else:
                arr[num]=1
        sorted_arr = sorted(arr.items(), key = lambda x:x[1], reverse=True)
    
        return [num for num, freq in sorted_arr[:k]]


        
        