class Solution:
    def minimumTime(self, n: int, relations: List[List[int]], time: List[int]) -> int:
        adj = defaultdict(list)
        finish_time = defaultdict(int)
        indegree = [0] * (n+1)

        for course, dependent in relations:
            indegree[dependent] += 1
            adj[course].append(dependent)
        
        queue = deque()
        for i in range(1, n+1):
            if indegree[i] == 0:
                queue.append(i)
                finish_time[i] = time[i - 1]
        
        while queue:
            course = queue.popleft()
            for dependent in adj[course]:
                finish_time[dependent] = max(
                    finish_time[dependent],
                    finish_time[course] + time[dependent-1]
                )
                indegree[dependent] -=1
                if indegree[dependent] == 0:
                    queue.append(dependent)
        
        return  max(finish_time.values())