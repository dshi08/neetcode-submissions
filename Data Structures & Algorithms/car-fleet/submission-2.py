class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        paired = sorted((zip(position, speed)))

        m = paired.pop()
        fleets = 1
        time = (target - m[0]) / m[1]

        while paired:
            n = paired.pop()
            if n[0] + time*n[1] >= target:
                continue
            else:
                fleets += 1
                m = n
                time = (target - m[0]) / m[1]
        return fleets


        
