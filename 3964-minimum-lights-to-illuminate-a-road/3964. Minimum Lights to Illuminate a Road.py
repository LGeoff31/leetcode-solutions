class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        visible_lights = [0] * n
        if lights == [0]: return 1

        for i, val in enumerate(lights):
            if lights[i] == 0:
                continue
            
            val = lights[i]
            left, right = max(0, i-val), min(n-1, i+val)
            visible_lights[left] += 1
            if right+1 < n: visible_lights[right+1] -= 1
        
        visible_lights = list(accumulate(visible_lights))
        print(visible_lights)
        needed_lights = 0
        
        i = 0
        while i < len(visible_lights):
            if visible_lights[i] == 0:
                if i+1<n and visible_lights[i+1] != 0:
                    needed_lights += 1
                    i += 1
                elif i+1 == n:
                    i += 1
                    needed_lights += 1
                else:
                    needed_lights += 1
                    i += 3
            else:
                i += 1
            
        return needed_lights