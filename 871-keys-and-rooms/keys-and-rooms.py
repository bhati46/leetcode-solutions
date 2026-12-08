class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        visited=[False]*(len(rooms))
        def fun(source):
            q=deque()
            q.append(source)
            visited[source]=True
            while q:
                node=q.popleft()
                for i in rooms[node]:
                    if not visited[i]:
                        q.append(i)
                        visited[i]=True
        fun(0)
        return all(visited)

