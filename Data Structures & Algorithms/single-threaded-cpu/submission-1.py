class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        tasks = sorted([(e, p, i) for i, (e, p) in enumerate(tasks)])
        min_heap = []
        result = []
        time = 0
        i = 0 #i is simply a pointer to the next task that hasn't been added to the min_heap yet.

        while i < len(tasks) or min_heap:
            # 1. If CPU is idle, jump clock to next task's arrival
            if not min_heap and time < tasks[i][0]:
                time = tasks[i][0]
            
            # 2. Push every task that has arrived by `time`
            while i < len(tasks) and tasks[i][0] <= time:
                e, p, idx = tasks[i]
                heapq.heappush(min_heap, (p, idx))
                i += 1
            
            # 3. Run the shortest available task
            p, idx = heapq.heappop(min_heap)
            time = p + time
            result.append(idx)
        
        return result
            
