def dfs(visited,graph,node):
    if node not in visited:
        print(node,end='')
        visited.add(node)
        for neigh in graph[node]:
            dfs(visited, graph, neigh)

def bfs(visited,graph,node,queue):
    visited.add(node)
    queue.append(node)
    
    while queue:
        s=queue.pop(0)
        print(s,end='')
        for neigh in graph[s]:
            if neigh not in visited:
                visited.add(neigh)
                queue.append(neigh)
                
def main():
    visited1=set()
    visited2=set()
    graph=dict()
    queue=[]
    n=int(input("Enter number of node:"))
    
    for i in range(1,n+1):
        edge=int(input("Enter number of edges for node {} ".format(i)))
        graph[i]=list()
        for j in range(1,edge+1):
            node=int(input("Enter edge {} for node {} ".format(j,i)))
            graph[i].append(node)
            
    print("DFS :")
    dfs(visited1,graph,1)
    print()
    print("BFS :")
    bfs(visited2,graph,1,queue)



main()  
