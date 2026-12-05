class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people = sorted(people)
        left = 0
        right = len(people) - 1
        result = []

        while left <= right:
            if people[left] + people[right] <= limit:
                result.append([people[left],people[right]])
                right -= 1
                left += 1
            else:
                if people[right] <= limit:
                    result.append(people[right])
                    right -= 1
                else:
                    result.append(people[left])
                    left += 1
        
        return len(result)
   
        # Time complexity with sorting takes O(nlogn)
        # Space complexity - O(n)

