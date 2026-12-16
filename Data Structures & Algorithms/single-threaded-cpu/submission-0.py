class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        arrivals = sorted([(e, p, i) for i, (e, p) in enumerate(tasks)])
        min_heap = []
        result = []
        time = 0
        i = 0

        while i < len(arrivals) or min_heap:
            # first lets go to right time
            if not min_heap and time < arrivals[i][0]:
                time = arrivals[i][0]
            
            # next we push all elements into heap where enqueue time < current time
            while i < len(arrivals) and arrivals[i][0] <= time:
                e, p, idx = arrivals[i]
                heapq.heappush(min_heap, (p, idx))
                i += 1
            
            # next we pop the element from min_heap i.e finish shortest task and then 
            # increment time and record the order
            
            p, idx = heapq.heappop(min_heap)
            time = p + time
            result.append(idx)
        
        return result
            
