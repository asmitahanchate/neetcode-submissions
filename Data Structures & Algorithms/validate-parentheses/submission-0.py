class Solution:
    def isValid(self, s: str) -> bool:
        stack =[]
        closeToOpen = {")": "(", "]": "[", "}": "{"} # Make a hashmap of close to open matching ones

        for char in s:
            if char in closeToOpen: #If that char is in the dictionary keys. Keys are the closing ones
                if stack and stack[-1] == closeToOpen[char]: #If the stack is not empty and last thing
                # in the stack is the matching opening bracket, only then pop
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)
        # if the Stack is empty then return True otherwise False
        return True if not stack else False