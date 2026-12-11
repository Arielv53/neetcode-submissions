class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {} # store frequency of each num
        for num in nums: 
            count[num] = 1 + count.get(num, 0)

        arr = [] # build a list of [frequency, num] pairs from map
        for num, cnt in count.items():
            arr.append([cnt, num])
        arr.sort() # sort list based on freq

        res = [] # result list
        while len(res) < k: # stop when result contains k elements
            res.append(arr.pop()[1]) # repeatedly pop from end of sorted list and append num to res
        return res