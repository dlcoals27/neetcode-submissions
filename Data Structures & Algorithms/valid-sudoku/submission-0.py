class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        vert = {}
        for i in range(len(board)):
            for column in board:
                if column[i]!= "." and column[i] in vert:
                    return False
                else:
                    vert[column[i]] = 1
            vert = {}


        horz = {}

        for row in board:
            for i in row:
                if i != "." and i in horz:
                    return False
                else:
                    horz[i] = 1
            horz = {}
        
    
        for i in range(0, 9, 3):
            count_x=0
            while count_x<=6:
                box = {}
                for row in board[i:i+3]:
                    for element in row[count_x:count_x+3]:
                        if element != "." and element in box:
                            return False
                        else:
                            box[element] = 1
                count_x+=3

        return True
    
                    
                
        

            
        

        

        