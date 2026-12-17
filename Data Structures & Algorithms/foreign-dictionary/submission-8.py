class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        '''
        Alien dictionary is top sort
        Every character that comes first is like course and one that comes after is dependent
        Complexity lies in building adjacency list from words
        '''
        # 1. Initialize adj and indegree
        adj = defaultdict(set)
        indegree = defaultdict(int)
        for word in words:
            for ch in word:
                indegree[ch] = 0

        #2 populate adj and indegree
        for i in range(len(words)-1):
            w1, w2 = words[i], words[i+1]
            if len(w1) > len(w2) and w1.startswith(w2):
                return ""
            min_len = min(len(w1), len(w2))
            for j in range(min_len):
                if w1[j] != w2[j]:
                    if w2[j] not in adj[w1[j]]:
                        adj[w1[j]].add(w2[j])
                        indegree[w2[j]] += 1
                    break
        
        # run Kahn's algorithm
        queue = deque()
        for ch in indegree.keys():
            if indegree[ch] == 0:
                queue.append(ch)
        
        result = []
        while queue:
            popped = queue.popleft()
            result.append(popped)

            for neighbor in adj[popped]:
                indegree[neighbor] -=1
                if indegree[neighbor] == 0:
                    queue.append(neighbor)
        

        return "".join(result)  if len(result) == len(indegree) else ""

        

