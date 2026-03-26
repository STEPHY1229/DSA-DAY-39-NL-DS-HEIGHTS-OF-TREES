'''calculate the height of tree

                1
        
            /       \
        
        2               3
        
'''

# 2 - Tier  general code
# 3 - Tier  increase level
# 3 - Tier to count_nodes
# Search an element in a tree Data Structure
# heapq package operations





# 2 - Tier  general code

'''class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None 
    
def height(root):
    if not root:
        return 0
    return 1+max(height(root.left),height(root.right))

root=node(int(input("Enter Root:")))
root.left=node(int(input("Enter Left:")))
root.right=node(int(input("Enter Right:")))
print("Height level of the Tree:",height(root))'''

# 3 - Tier  increase level

'''class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None 
    
def height(root):
    if not root:
        return 0
    return 1+max(height(root.left),height(root.right))

root=node(int(input("Enter Root:")))
root.left=node(int(input("Enter Left1:")))
root.left.left=node(int(input("Enter Left2:")))
root.right=node(int(input("Enter Right1:")))
root.right.right=node(int(input("Enter Right2:")))
root.left.right=node(int(input("Enter Right3:")))
root.right.left=node(int(input("Enter Left3:")))
print("Height level of the Tree:",height(root))'''

# 3 - Tier to count_nodes

'''class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None 
    
def count_nodes(root):
    if not root:
        return 0
    return 1+count_nodes(root.left)+count_nodes(root.right)


root=node(int(input("Enter Root:")))
root.left=node(int(input("Enter Left1:")))
root.left.left=node(int(input("Enter Left2:")))
root.right=node(int(input("Enter Right1:")))
root.right.right=node(int(input("Enter Right2:")))
root.left.right=node(int(input("Enter Right3:")))
root.right.left=node(int(input("Enter Left3:")))
print("No.of Nodes:",count_nodes(root))'''


''' Search an element in a tree Data Structure

                1
        
            /       \
        
        2               3

'''

'''class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None 
    
def search(root,key):
    if not root:
        return False
    if root.data==key:
        return True 
    return search(root.left,key) or search(root.right,key)

# Assigning Values:

root=node(int(input("Enter Root:")))
root.left=node(int(input("Enter Left1:")))
root.left.left=node(int(input("Enter Left2:")))
root.right=node(int(input("Enter Right1:")))
root.right.right=node(int(input("Enter Right2:")))
root.left.right=node(int(input("Enter Right3:")))
root.right.left=node(int(input("Enter Left3:")))

# Serching the value:

key=int(input("Enter Key Value to be Searched:"))

if search(root,key):
    print("Value Found !!!!!")
else:
    print("Not Found !!!!!")'''
    

# Follow Notes 

# heapq package operations

'''import heapq
heap=[]
heapq.heappush(heap,10)
heapq.heappush(heap,20)
heapq.heappush(heap,30)
heapq.heappush(heap,40)
heapq.heappush(heap,50)
print(heap)
x=heapq.heappop(heap)
print("Removed",x)
print("Remainng Heap after Popping:",heap)
y=heapq.heappop(heap)
print("Removed",y)
print("Remainng Heap after Popping:",heap)'''


import heapq
heap=[20,5,10,7]
heapq.heapify(heap)
print(heap)
#print(heapq.heappushpop(heap,7))
print(heapq.heappushpop(heap,70))
print(heap)