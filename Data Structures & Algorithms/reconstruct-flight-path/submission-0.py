class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        adj = defaultdict(list)
        # Sort reverse so .pop() returns the lexicographically smallest destination
        for src, dst in sorted(tickets, reverse=True):
            adj[src].append(dst)

        route = []
        def dfs(airport):
            while adj[airport]:
                dfs(adj[airport].pop())
            route.append(airport)

        dfs("JFK")
        return route[::-1]