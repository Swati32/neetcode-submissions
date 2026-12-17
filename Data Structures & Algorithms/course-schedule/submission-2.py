class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = defaultdict(list)
        in_degree = defaultdict(int)

        for course, req in prerequisites:
            adj[req].append(course)
            in_degree[course] += 1

        queue = deque([])
        for i in range(numCourses):
            if in_degree[i] == 0:
                queue.append(i)
       
        completed = 0
        while queue:
            req = queue.popleft()
            completed += 1

            for neighbor in adj[req]:
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)
     
        return completed == numCourses
