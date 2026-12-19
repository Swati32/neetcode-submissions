class Solution:
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:
        parent = {}
        email_to_name = {}

        def find_parent(x):
            if parent[x] != x:
                parent[x] = find_parent(parent[x])
            return parent[x]
        
        def union(x, y):
            px = find_parent(x)
            py = find_parent(y)
            if px != py:
                parent[py] = px
            
        
        for account in accounts:
            name = account[0]

            first_email = account[1]
            email_to_name[first_email] = name

            for email in account[1:]:
                if email not in parent:
                    parent[email] = email
                
                email_to_name[email] = name
                union(first_email, email)
    

        groups = defaultdict(list)
        for email in parent:
            groups[find_parent(email)].append(email)

        result = []
        for email, linked_emails in groups.items():
            name = email_to_name[email]
            result.append([name] + sorted(linked_emails))
        
        return result
        
            

                
            



        