def heu(a,b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def astar(grid,start,goal):
    rows,cols=len(grid),len(grid[0])
    listt=[[0,0,start,[start]]]
    visited=set()
    
    while listt:
        best_idx=min(range(len(listt)),key=lambda i: listt[i][0])
        f,g,current,path=listt.pop(best_idx)
        
        if current in visited:
            continue
        visited.add(current)
        
        if current==goal:
            return path
        
        for dx,dy in [(-1,0),(1,0),(0,-1),(0,1)]:
            nx,ny=current[0]+dx,current[1]+dy
            neigh=(nx,ny)
            if 0<=nx<rows and 0<=ny<cols and grid[nx][ny]==0 and neigh not in visited:
                newg=g+1
                newf=newg+heu(neigh,goal)
                listt.append([newf,newg,neigh,path+[neigh]])
    return  path
    
grid=[
    
    [0,0,0,1,0],
    [1,1,0,1,0],
    [0,0,0,0,0],
    [0,1,1,1,0],
    [0,0,0,0,0]
    
    ]
    
path=astar(grid,(0,0),(4,4)) 
print("Path found",path)
