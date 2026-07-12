class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        def helper(row,col,board,word,index,visited,m,n):

            if index==len(word):
                return True
            
            if col<0 or col>n-1 or row<0 or row>m-1 or visited[row][col]==True or board[row][col]!=word[index]:
                return False
            
            visited[row][col]=True
            

            if   (helper(row,col+1,board,word,index+1,visited,m,n)or
                    helper(row,col-1,board,word,index+1,visited,m,n)or
                    helper(row+1,col,board,word,index+1,visited,m,n)or
                    helper(row-1,col,board,word,index+1,visited,m,n))==True:
                return True
                
            

            visited[row][col]=False





        m=len(board)
        n=len(board[0])
        visited=[[False for _ in range(n)]for _ in range(m)]
        print(visited)
        for i in range(m):
            for j in range(n):
                if board[i][j]==word[0]:
                    if(helper(i,j,board,word,0,visited,m,n))==True:
                        return True
        
        return False
       


        