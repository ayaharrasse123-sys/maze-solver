import pygame 
from collections import deque
pygame.init()
screen=pygame.display.set_mode((600,600))
pygame.display.set_caption("Intelligent Maze solverpython") 
running=True
ROW=10
COL=10
CELL_SIZE=60
screen.fill((255,255,255))
Maze=[[0 for i in range(10)]  for j in range(10)]
Maze[2][3] = 1
Maze[4][5] = 1
Maze[6][7] = 1
start=(0,0)
end=(9,9)
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos
            x1=x//60
            y1=y//60
            if (y1, x1) != start and (y1, x1) != end:
              if Maze[y1][x1]==1:
               Maze[y1][x1]=0
              else:
               Maze[y1][x1]=1
    
    queue=deque([start])
    visited={start}
    parent={start:None}
        
    while queue :
      position=queue.popleft()
      if position==end:
               
            break
            
      row,colum=position
      directions=[(1,0),(0,1),(-1,0),(0,-1)]
      for dr,dc in directions:
               new_row=row+dr
               new_colum=colum+dc
               if 0 <=new_row<=9 and 0<= new_colum<=9 :
                   if Maze[new_row][new_colum]==0:
                     if (new_row, new_colum) not in visited:
                         visited.add((new_row,new_colum))
                         queue.append((new_row,new_colum))
                         parent[(new_row, new_colum)] = position
        
    path = []
    
    if end in parent:
           current = end 
    
           while current is not None:
    
              path.append(current)
    
              current=parent[current]
    
    path.reverse()
       
   

    for i in range(10):
        for j in range(10):
            if Maze[i][j]==1:
               color=(0,0,0)
            elif (i,j)==start:
                color=(0,255,0)
            elif (i,j)==end:
                color=(255,0,0)   
            elif  (i, j) in path:
                color = (0, 0, 255)
                      
            else:
               color=(255,255,255)
           
            x=j*CELL_SIZE
            y=i*CELL_SIZE
            pygame.draw.rect(screen, color, (x, y, 60, 60))
            pygame.draw.rect(screen, (0, 0, 0), (x, y, 60, 60), 1)
       
    pygame.display.flip()
  

   
pygame.quit()
        


 