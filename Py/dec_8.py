# leet code question) 
# Write a function to find the longest common prefix string amongst an array of strings.

# If there is no common prefix, return an empty string "".

 

# Example 1:

# Input: strs = ["flower","flow","flight"]
# Output: "fl"
# Example 2:

# Input: strs = ["dog","racecar","car"]
# Output: ""
# Explanation: There is no common prefix among the input strings.
class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        final = ""
        count = 0
        if not strs:
            return final
        elif len(strs)==1:
            # return str(strs.join())
            return "".join(strs)
        for i in range(0, len(strs)-1):
            result = list(strs[i])

            for j in range(i+1, len(strs)):
                result2 = list(strs[j])
                count = 0

                while count < len(result) and count < len(result2):
                    if result[count] == result2[count]:
                        count += 1
                    else:
                        break

                if i == 0:
                    final = "".join(result[:count])
                else:
                    final = final[:count]

        return final


obj = Solution()
print(obj.longestCommonPrefix(["flower", "flow", "flight"]))