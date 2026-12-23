class Solution:
    def countAndSay(self, n: int) -> str:
        
        """
            1 = 1
            2 = 11
            3 = 21
            4 = 1211
            5 = 111221
        """

        prev = '1'

        for curr in range(2, n+1):
            l = 0
            curr_num = ''
            curr_str = ''

            for r in range(len(prev)):
                if r == 0:
                    curr_num = prev[r]
                    continue
                if prev[r] == curr_num:
                    continue

                # window ends
                if window > 0:
                    window = r - l
                    curr_str += f"{window}{curr_num}"
                    l = r
                    curr_num = prev[r]
            
            window = r - l + 1
            curr_str += f"{window}{curr_num}"
            prev = curr_str

        return prev
            