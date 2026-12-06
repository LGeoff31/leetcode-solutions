class Solution:
    def resultingString(self, s: str) -> str:
        stack = []


        def is_adjacent(a, b):
            return abs(ord(a) - ord(b)) == 1 or {a, b} == {'a', 'z'}

        queue = deque([])

        for c in s:
            queue.append(c)

            while len(queue) >= 2 and is_adjacent(queue[-1], queue[-2]):
                queue.pop()
                queue.pop()  

        return "".join(queue)        
