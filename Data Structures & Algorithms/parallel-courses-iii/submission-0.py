class Solution:
    def minimumTime(self, n: int, relations: List[List[int]], time: List[int]) -> int:
        adj = defaultdict(list)
        indegree = [0] * (n+1)

        for course, dependent in relations:
            indegree[dependent] += 1
            adj[course].append(dependent)
        
        queue = deque()
        finish_time = defaultdict(int)

        for i in range(1, n+1):
            if indegree[i] == 0:
                queue.append(i)
                finish_time[i] = time[i - 1]
        
        while queue:
            popped = queue.popleft()
            for neighbor in adj[popped]:
            # Neighbor can only finish after its slowest prerequisite finishes
                finish_time[neighbor] = max(
                    finish_time[neighbor],
                    finish_time[popped] + time[neighbor - 1]
                )

                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        return max(finish_time.values())