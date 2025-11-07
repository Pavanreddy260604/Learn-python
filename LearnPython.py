"""def simple(p,t,r):
    si = p*t*r/100
    return si
p = int(input("enter a amount:"))
t = int(input("enter a time period:"))
r = int(input("enter rate of interset:"))
res = simple(p,t,r)
print(res)

"""
"""
def Great(a,b,c):
    if(a>b and a>c):
        print(a)
    elif(b>c and b>a):
        print(b)
    elif(c>a and c>b):
        print(c)
Great(10,20,30)
"""
""""
def prime(n):
    print(n)
    for i in range(2,n):
   
        if(n%i==0):
            return 1
            break
n = int(input("enter the number:"))

if(prime(n)==1):
    print("not prime")
else:
    print("prime")
"""

"""
def fact(r):
    sum = 1
    for i in range(1,r+1):
        sum = sum*i
    return sum
def strong(n):
    o = n
    sum =0
    while(n>0):
        r = n%10
        sum = sum+fact(r)
        n = n//10
    if(sum== o):
        return 1
    else:
        return 0
n = int(input())
res = strong(n)
if(res ==1):
    print("Strong")
else:
    print("not Strong")
    """
"""
details= ["TOm",31,"Vignan","fair",True,False,81.6,None,5+3]
print(details)
print(*details)"""
"""
l1 = [1,2,3,4,5,6]
l1.remove(l1[1])
l1.remove(1)
print(l1)
l1.sort()
print(l1)
l1.sort(reverse=True)
"""
'''
li = [1,2,3,4,5,6]
print(li.copy())
print(li.count(6))
'''
'''
a = [1,2,3]
print(a*3)
c = a*2
print(c)

b = [5,6,7]
print(a+b)
print(7 in b)
'''
"""
n = list(map(int,input().split()))
b = []
for v in n:
    if v not in b :
        b.append(v)
print(b)
"""
"""
n = list(map(int,input().split()))
k = int(input())
k= k%len(n)
print(n[k:]+n[0:k])
"""
'''
a = [1,2,3]
b = a
a.append(100)
print(a,b)
'''
"""
#converting list to tuple
a = [22,89,7]
b = tuple(a)
print(b,type(b))

a = (22,89,7)
b = list(a)
print(a,type(a))
"""
"""
 s = {1,2,3,4}
s.remove(3)
print(s)
s.discard(1)
print(s)
s.pop()
print(s)
s1 = s.copy()
print("s1=",s1)
s.clear()
print(s)
"""

#sequence[start:stop:step]
#https://www.hackerrank.com/contests/vits-ds-3b-python-practice-link-3
 #https://www.hackerrank.com/contests/vits-ds-3b-python-practice-link-2/challenges/character-pattern-5
#www.hackerrank.com/vits-ds-3b-python-practice-link

#set methods
#union
"""
#x = {1,2,3,4,5}
#y = {4,5,6,7,8}
#z = x.union(y)
#print(z)
#z =x|y
#x.update(y)
"""

#intersection
"""
#z = x.intersection(y)
#z = x&y
#print(x)
#print(z)
"""


#difference
"""
#z =x.difference(y)
z = x-y
print(z)
"""

#isdijoint():return TRUE if no duplicates found in two sets else false
"""
#x = {1,2,3,4,5}
#y = {4,5,6,7,8}
#z = x.isdisjoint(y)

x = {1,2,3,4,5}
y = {8}
z = x.isdisjoint(y)
print(z)
"""

#issubset() : returns true if all items in the specified exist in orginal set or false
"""
x = {1,2,3,4,5}
y = {4,5}
z = y.issubset(x)
"""
#eturns true if all items in the specified exist in subset set or false
"""
v = x.issuperset(y) 
print(v)
print(z)
"""
#symmetric_differnce(): Return set with differences of two sets(joins two sets without duplicates)
"""
x = {1,2,3,4,5}
y = {6,7,4,5}
z = x.symmetric_difference(y)
print(z)
x.symmetric_difference_update(y)
print( x)
"""
#dictionary
#unordered collection of elments
#indexed(keys)and Mutable
# Dictionary contains keys and values
#keys are unique as values can be repeated
#d ={"name":"tom","age":29,"color":"blue"}

#keys = integers,strings
#values = Any DataTYpe
"""
student= {1:5,"name":"tom","Rollno":123,"Age":23,"percentage":98.90}
print(student) #unordered
print(student["name"])#indexed using keys
student["Rollno"]=345 #mutable
print(student)
"""
#examples

#d={'a':3,'b':2,'c':5}
#d1={1:5,7:2,9:3}
#d2={"hello":2,"hi":5}
#d3={1:'a','b':10,"hello":False,5:None,


#dictinary methods:

#get(): dic.get("key")
#value() : d.values()
#items():d.items()
#keys: d.keys()
#adding new key = d[new_key]=value
#pop : pop(key)
#popitem():deleteslast inserted item
#clear():to empty dictionary
#del:deletes values or entire dictionary

#examples
"""
d={'a':3,'b':2,'c':5}
print(d.get("a"))
print(d.values())
print(d.items())
print(d.keys())
print(*d.keys())
print(d.pop('b'))
print(d.popitem())

del d['a']
print(d)

print(d.clear())
"""

#updating every value
"""
d={'a':3,'b':2,'c':5}
for k in d:
    d[k]=d[k]+10
print(d)
"""
#how to create dictionary using two lists
"""
a = ['a','b','c']
b = [1,2,3]
d = dict()
i=0
for k in a:
    d[k]=b[i]
    i = i+1
print(d)
"""
#max Frequency count
"""
a = ['a','b','c','a','b','c']
d = dict()
for i in set(a):
    d[i] = a.count(i)
print(d) """


#string
"""
s = "HELLO123! VIg45nan*"
print(s)
print(s[3])
print(len(s))
print(s[::-1])
print("hi"+s[10:13])
print(hi*3)
print("H" in s)
print(s =="String")
"""

#2d arrays using nested list(replica)
"""
rows = int(input("Enter the row size:"))
columns = int(input("Enter the column size:"))
mat = []
for i in range(rows):
    row = []
    for j in range(columns):
        elements = input(f"Enter element for row {i+1}, column {j+1}:")
        row.append(elements)
    mat.append(row)
print(mat)
print(mat[0][0])
"""


#using numpy
"""
import numpy as np
matrix = []
n = 3  
for i in range(n):
    row = input(f"Enter row {i+1} (space-separated values): ").split()  # Split input into a list
    matrix.append(row)

mat = np.array(matrix)
print(mat)"""



#Spiral matrix printing
"""
def printSpiral(mat):
    startRow = 0
    startCol = 0
    endRow = len(mat) - 1
    endCol = len(mat[0]) - 1

    while startRow <= endRow and startCol <= endCol:
        # Traverse from left to right
        for j in range(startCol, endCol + 1):
            print(mat[startRow][j])

        # Traverse downwards
        for i in range(startRow + 1, endRow + 1):
            print(mat[i][endCol])

        # Traverse from right to left
        if startRow < endRow:  # To avoid duplicate row printing
            for j in range(endCol - 1, startCol - 1, -1):
                print(mat[endRow][j])

        # Traverse upwards
        if startCol < endCol:  # To avoid duplicate column printing
            for i in range(endRow - 1, startRow, -1):
                print(mat[i][startCol])

        # Move to the next layer
        startRow += 1
        startCol += 1
        endRow -= 1
        endCol -= 1


# Input for matrix
rows = int(input("Enter the row size: "))
columns = int(input("Enter the column size: "))
mat = []

for i in range(rows):
    row = []
    for j in range(columns):
        elements = input(f"Enter element for row {i + 1}, column {j + 1}: ")
        row.append(elements)
    mat.append(row)

# Print the matrix in spiral order
print("Spiral order of the matrix is:")
printSpiral(mat) """


#diagonal sum
   #Brute Force
"""
def DiagonalSum(mat):
    sum=0
    for i in range(len(mat)):
        for j in range(len(mat[0])):
                       if(i==j):
                           sum = sum+mat[i][j]
                       if(i+j==len(mat)-1):
                           sum = sum+mat[i][j]
    print(sum)

                           
rows = int(input("Enter the row size: "))
columns = int(input("Enter the column size: "))
mat = []

for i in range(rows):
    row = []
    for j in range(columns):
        elements = int(input(f"Enter element for row {i + 1}, column {j + 1}: "))
        row.append(elements)
    mat.append(row)
DiagonalSum(mat)
"""
#effiecent method
"""
def DiagonalSum(mat):
    sum =0
    for i in range(len(mat)):
        sum = sum+mat[i][i]+mat[i][len(mat)-i-1]
    print(sum)
rows = int(input("Enter the row size: "))
columns = int(input("Enter the column size: "))
mat = []

for i in range(rows):
    row = []
    for j in range(columns):
        elements = int(input(f"Enter element for row {i + 1}, column {j + 1}: "))
        row.append(elements)
    mat.append(row)
DiagonalSum(mat) """


"""
def findCount(key,mat):
    count=0
    for i in range(len(mat)):
        for j in range(len(mat)):
                       if(mat[i][j]==key):
                              count = count+1
    return count
rows = int(input("Enter the row size: "))
columns = int(input("Enter the column size: "))
mat = []

for i in range(rows):
    row = []
    for j in range(columns):
        elements = int(input(f"Enter element for row {i + 1}, column {j + 1}: "))
        row.append(elements)
    mat.append(row)
key = int(input("enter element to find its frequency:"))
print(findCount(key,mat))
                       """
#primesum
"""
n= int(input())
p = False
sum =0
for i in range(2,n+1):
  
    for j in range(2,i):
       
       
        if(i%j==0):
            p= True
            break
    if(p==False):
           
        sum = sum+i
    p = False
        
print(sum)
"""

#printprime
"""
n= int(input())
p = False
sum =0
for i in range(2,n+1):
  
    for j in range(2,i):
       
       
        if(i%j==0):
            p= True
            break
    if(p==False):
           
        print(i)
    p = False
        
print(sum)
"""
# if there 945 then take 9 4 5 as separte if odd -1 and even +1 so the output would be like
# 854
"""
n =input()
sum = ''
for i in range(len(n)):
    n1 = int(n[i])
    if(n1==0):
        r =0
    
    elif(n1%2==0):
        n1 =n1+1
    else:
        n1 =n1-1
    sum = sum+str(n1)
print(sum)
"""
"""
def output(n):
    sum = ''
    for i in range(len(n)):
        n1 = int(n[i])
        if(n1==0):
            r=0
        elif(n1%2==0):
            n1 = n1+1
        else:
            n1=n1-1
        sum = sum+str(n1)
    return sum
print(output(str(1112)))
        """

#code that took time
"""
# You are using Python
n = int(input())
dates = list(input().split())
year=[]
date=[]
index=[]
month = []
dic={"JANUARY":31,"FEBRUARY":28,"MARCH":31,"APRIL":30,"MAY":31,"JUNE":30,"JULY":31,"AUGUST":31,"SEPTEMBER":30,"OCTOBER":31,"NOVEMBER":30,"DECEMBER":31}
m =[]


    

for i in range(0,len(dates),3):
   
    date.append(int(dates[i]))
    month.append(dic[dates[i+1]])
    year.append(int(dates[i+2]))
    m.append(dates[i+1])
    
for i in range(0,n):
    if(year[i]<1987 and month[i]==31):
        index.append(i+1)
    elif(year[i]==1987 and month[i]==31):
        if(m[i]=="JULY" and date[i]<=22):
            index.append(i+1)
        elif(m[i] not in ["AUGUST","SEPTEMBER","OCTOBER","NOVEMBER","DECEMBER"]):
            if(m[i]!='JULY'):
                index.append(i+1)
            
if index :
    print(*index)
else:
    print("-1")
        """
        
                
"""
# You are using Python
email = []
for i in range(1,13):
   
    if(i%2==0):
      
            m = input()
            if "@" in m:
                if "." in m:
                    try:
                        m = m.split("@")
                        name = m[0]
                        website,extension = m[1].split(".")
                        if(len(extension)==3):
                            if(website.isalnum()):
                                email.append(m)
                    except:
                        None
    else:
        m = input()
email.sort()                
for i in range(len(email)):
    print(f"{email[i][0]}@{email[i][1]}")
"""

 #make pairs using list
"""
n = list(map(int,input().split()))
def makePairs(n):
     for i in range(0,len(n)):
         for j in range(i+1,len(n)):
             print(f"({n[i]},{n[j]})",end= '')
         print()
def subset(n):
    li =[]
    for i in range(0,len(n)):
         for j in range(i,len(n)):
             li1 = []
             for k in range(i,j+1):
                 li1.append(n[k])
                 
                 print(f"[{n[k]}]",end = '')
             print()
             li.append(li1)
    print(li)
                 
                 
    
makePairs(n)
subset(n)
"""
"""
n= int(input())
for i in range(n,0,-1):
    for j in range(i):
            print(f"{i}",end="")
            if(j!=i-1):
                print("*",end='')
    print()
for i in range(1,n+1):
    for j in range(i):
        print(f"{i}",end="")
        if(j!=i-1):
                print("*",end='')
    print()
"""

#oops
"""
class person:
    def clg(self):
        print("vits")
        print("Deshmukhi")
    def detail(self,name,m,f):
        self.n = name
        self.mn = m
        self.fn = f
        print("parents details",self.n,self.mn,self.fn)
        print("phno:12344")
s1 = person()
person.detail(s1,"pavan","mom","father")
"""
"""
class check:
    
    def even_odd(self,n):
        if(n%2==0):
            return "even"
        else:
            return "odd"
    def revs(self,n):
        return str(n)[::-1]
    def prime(self,n):
        if n<2:
             
             return "not prime"
        for i in range(2,n//2+1):
            if n%i==0:
                return "not prime"
        return "prime"
    def display(self):
        print(self.even_odd(123))
        print(self.revs(132))
        print(self.prime(123))
s1 = check()
s1.display()
"""
#write a program to create  a class and with a name called operations read two class variables name and number
#1 print all factors for number
#2 name and first name and lastname and returns all three
#3.check wheather given number is armstrong or not
#4.is it perfect number or not
"""
class operation:
    def factor1(self,n):
        
        
        li=[1,n]
        for  i in range(2,n//2+1):
            if (n%i == 0):
                li.append(i)
        return li
    def name(self,lastName,firstName):
        return lastName+" "+firstName
    def armstrong(self,n):
        s = 0
        o = n
        k = len(str(n))
        #k  = int(math.log10(n))+1
        
        while(n>0):
            r = n%10
            s = s+r**k
            n = n//10
        if s==o:
            return "Armstrong"
        else:
            return " not Armstrong"
    def perfect(self,n):
        sum1 = 1
        for i in range(2,n//2+1):
            if(n%i==0):
                sum1=sum1+i
        if sum1 == n:
            return "perfect"
        else:
            return "not perfect"
    def display(self,n,name,lastname):
        print(self.factor1(n))
        print(self.name(name,lastname))
        print(self.armstrong(n))
        print(self.perfect(n))
s1 = operation()
s1.display(6,"pavan","reddy")
"""

#constructor
#constructor is method which will be intialized whenever the object is created
"""
class solution:
    def __init__(self,name,no):
        self.name = name
        self.no = no
        print(self.name)
        print(self.no)
a = solution("pavan",1)
"""
"""
class parent1:
    def __init__(self):
        self.n1= int(input("enter a number:"))
        self.n2= int(input("enter a number2:"))
        print("parent class")
        #self.n3= n3
    def add(self):
        return self.n1+self.n2
class child1(parent1):
    def __init__(self,n1,n2,n3):
        super().__init__(n1,n2)
        n3 = self.n3
    def mul(self):
         return self.n1*self.n2*self.n3
        
   
    def sub(self):
        return abs(self.n1-self.n2)
class child2(child1):
    def __init__(self):
        self.n1= int(input("enter a number:"))
        self.n2= int(input("enter a number2:"))
        print("child2")
   
        
    def div(self):
        return self.n1/self.n2
p = parent1()
c = child1()
c1 = child2()
print(c1.sub(),c1.add(),c1.mul(),c1.div())
   """
#1.linkedlist
#single
#double
#how to sum in linked list
#reverse numbers in linked list
#2 Stack
#converting infix to prefix or postfix
#3.Queue
#4.graph travesal technique
#5.sliding Window
#6.recursiom
#7.Dynamic programming
#8.application of binary search
#9.tree traversal technique
#10.programs on graphs


#write a program to create class called employee with constructtor with accepts the name and id  of the employ display employ details
#single linked list and it operations
#insert at the end
#insert at the beginning
#insert at given position
#delete at end
#delte at beginning
#delete at postion
#adding all linked list element
#product of all data in linkedlist



#single LinkedList
"""
class Node:
    def __init__(self, data, link=None):
        self.n = data
        self.l = link

class operation:
    head = None  # Class variable

    def insertBegin(self, data):
        t = Node(data)
        t.l = operation.head
        operation.head = t

    def insertEnd(self, data):
        t = Node(data)
        if operation.head is None:
            operation.head = t
        else:
            q = operation.head
            while q.l is not None:  # Stop at last node
                q = q.l
            q.l = t  # Link new node
    def insertAnyPos(self,data,pos):
        t = Node(data)
        if pos == 0:
            t.l = operation.head
            operation.head= t
            return
        q = operation.head
        count = 0
        while q is not None  and count<pos-1:
            q = q.l
            count+=1
        if q is None:
            print("Invalid bound ")
            return
        t.l = q.l
        q.l= t
            
        
    def DeleteLast(self):
        q = operation.head
        if operation.head is None: 
            return
        if operation.head.l is None:
            operation.head = None
            return
        while q.l.l is not None:
            q = q.l
        q.l = None
    def DeleteFirst(self):
        if operation.head is None:
            return
        operation.head= operation.head.l
            

    def display(self):
        q = operation.head
        while q is not None:
            print(q.n)
            q = q.l

# Create and test
op = operation()
op.insertEnd(11)
op.insertEnd(111)
op.insertEnd(1111)
op .insertAnyPos(1,2)

op.display()
"""



"""
#double linked list
class Node:
    def __init__(self,data):
        self.d = data
        self.prev = None
        self.next = None
class operation:
    head = None
    def insertBegin(self, data):
        t = Node(data)
        t.next = operation.head  # point to current head
        if operation.head is not None:
            operation.head.prev = t  # current head's previous points to new node
        operation.head = t  

    def insertEnd(self, data):
        t = Node(data)
        if operation.head is None:
            operation.head= t
        else:
            q = operation.head
            while q.next is not None:  # Stop at last node
                q = q.next
            q.next = t
            t.prev = q
            # Link new node
    def display(self):
         q = operation.head
         while q is not None:
             print(q.d)
             q = q.next
op = operation()
op.insertEnd(11)
op.insertEnd(111)
op.insertEnd(1111)
op.display() """

"""
class Node:
    def __init__(self,data):
        self.d = data
        self.prev = None
        self.next = None
class operation:
    head = None
    def insertEnd(self,data):
        t = Node(data)
        if operation.head is None:
            operation.head = t
        else:
            q = operation.head
            while q.next is not None:
                q = q.next

            q.next = t
            t.prev = q
        def inserBegin(self,data):
            t = Node(data)
                t.next = operation.head
                if operation.head is not None:
                    operation.head.prev = t
                operation.head = t
        def deletEnd(self):
            q = operation.head
            if q is None:
                return
            if q.next is None:
                return
                
            while(q.next.next is not None):
                q = q.next
            q.next = None
        def deleteBegin(self):
            q = operation.head
            if q is None:
                return
            operation.head = q.next
            if operation.head.next is not None:
                operation.head.prev = None
        def display()
        q = operation.head
        while q.next is not None:
            print(q.d)
            q =q.next


"""

"""
#Queue
class Node:
    def __init__(self,data):
        self.d = data
        self.next = None
class operation:
    head = None
    def insertBegin(self,data):
        t = Node(data)
        t.next = operation.head
        operation.head = t
    def deleteLast(self):
        q = operation.head
        if q is None:
            return
        elif q.next is None:
            return
        else:
            while q.next.next is not None:
                q = q.next
            q.next = None
    def display(self):
        q = operation.head
        while q is not None:
            print(q.d)
            q =q.next


op = operation()
op.insertBegin(111)
op.insertBegin(11)
op.insertBegin(1)
op.deleteLast()
op.display()
"""

"""
def sum1(n,i,s):
    if(i == n+1):
        return s
    s=s+i
    return sum1(n,i+1,s)
print(sum1(5,1,0))

"""
"""
def p(i,n,prod):
    if(i == n+1):
        return prod
    prod = prod*i
    return p(i+1,n,prod)
print(p(1,5,1))
"""

"""
def p(i,n):
    if(i==n+1):
        return 1
    return i*p(i+1,n)
print(p(1,5))
"""



"""
#write a program to find prod of even natural numbers and sum of odd natural numbers
def p(i,n,prod,s):
    if(i == n+1):
        return prod ,s
    if(i%2 == 0):
      return p(i+1,n,prod*i,s)
    if(i%2!=0):
        return p(i+1,n,prod,s+i)
print(p(1,5,1,0))
"""

"""
#write progrAM to find sum of all array element in array
def s(l,s):
    if len(l) ==0:
        return s
    s = s+l[0]
    return s(l[1:],s)
print(s([1,2,3,4],0))
"""

"""
class node:
    def __init__(self,data):
        self.data = data
        self.next = None
class operation:
    head = None
    def insertBegin(self,data):
        t = node(data)
        t.next = operation.head
        operation.head = t
    def length(self):
        count = 0
        q = operation.head
        while q.next is not None:
            q = q.next
            count = count+1
        return count
    def SearchByValue(self,data):
        q = operation.head
        count = 0
    
        while q is not None:
            if q.data == data:
                return count
            else:
                q = q.next
                count = count+1
        return "Not Found"
    def SearchByIndex(self,Index):
        q = operation.head
        count = 0
        while q is not None:
            if count == Index:
                return q.data
            count = count+1
            q = q.next
        return "Not Found"
    def insertEnd(self, data):
        t = node(data)
        if operation.head is None:
            operation.head = t
        else:
            q = operation.head
            while q.l is not None:  # Stop at last node
                q = q.l
            q.l = t  # Link new node
    def insertAnyPos(self,data,pos):
        t = node(data)
        if pos == 0:
            t.l = operation.head
            operation.head= t
            return
        q = operation.head
        count = 0
        while q is not None  and count<pos-1:
            q = q.l
            count+=1
        if q is None:
            print("Invalid bound ")
            return
        t.l = q.l
        q.l= t
            
        
    def DeleteLast(self):
        q = operation.head
        if operation.head is None: 
            return
        if operation.head.l is None:
            operation.head = None
            return
        while q.l.l is not None:
            q = q.l
        q.l = None
    def DeleteFirst(self):
        if operation.head is None:
            return
        operation.head= operation.head.l
            

        
            
    def display(self):
        q = operation.head
        while q is not None:
            print(q.data)
            q = q.next
            
op = operation()
op.insertBegin(111111)
op.insertBegin(11111)
op.insertBegin(1111)
op.insertBegin(111)
op.insertBegin(11)
op.insertBegin(1)
op.display()
print(op.SearchByValue(111))
print(op.SearchByIndex(3))
print(op.length())
"""



"""
class node:
    def __init__(self,data):
        self.data = data
        self.next = None
class operation:
    head = None
    def inbegin(self,data):
        t = node(data)
        q = operation.head
        if q is None:
            t.next = t
            operation.head = t
        else:
            while(q.next!= operation.head):
                q = q.next
            t.next = operation.head
            q.next = t
            operation.head = t
    def insertEnd(self,data):
        t = node(data)
        if operation.head is None:
            t.next = t
            operation.head = t
        else:
            q = operation.head
            while q.next != operation.head:
                q = q.next
            q.next = t
            t.next = operation.head
    def display(self):
        if operation.head is None:
            print("List is empty")
            return
        q = operation.head
        while True:
            print(q.data, end=" ")
            q = q.next
            if q == operation.head:
                break
    def deleteEnd(self):
        q = operation.head
        if operation.head is None:
            return
        if operation.head.next  == operation.head:
            return
        while q.next.next != operation.head:
            q = q.next
        q.next = operation.head
    def deleteBeg(self):
        if operation.head is None:
            return
        if operation.head.next == operation.head:
            operation.head= None
            return
        
        q = operation.head
        while q.next != operation.head:
            q = q.next
        q.next = operation.head.next
        operation.head = operation.head.next
    def insertPos(self, data, pos):
    t = node(data)

    # Case 1: Insert at position 0
    if pos == 0:
        if operation.head is None:
            t.next = t
            operation.head = t
        else:
            q = operation.head
            while q.next != operation.head:
                q = q.next
            q.next = t
            t.next = operation.head
            operation.head = t
        return

    # Case 2: Insert at position > 0
    if operation.head is None:
        print("List is empty, cannot insert at this position.")
        return

    q = operation.head
    count = 0
    while count < pos - 1:
        q = q.next
        count += 1
        if q == operation.head:  # If we've looped the list, position is too big
            print("Position out of bounds")
            return

    # Insert new node after q
    t.next = q.next
    q.next = t
            
                
            

            
        
op = operation()
op.inbegin(111)
op.inbegin(11)
op.inbegin(1)
op.insertPos(2,0)
op.deleteBeg()
op.display()

"""



#binary trees

class node:
    def __init__(self,data):
        self.left = None
        self.right = None
        self.data = data
class operations:
    def __init__(self):
        self.idx = -1
        
    def tree(self,nodes):
        self.idx = self.idx+1
        if self.idx>=len(nodes):
            return
        elif(nodes[self.idx] == -1):
            return None
        newNode = node(nodes[self.idx])
       
       
        newNode.left = self.tree(nodes)
        
        newNode.right = self.tree(nodes)
       
        return newNode
    print("preorder traversal")


    def preorder(self,root):
        if root is None:
            return None
        print(root.data)
        self.preorder(root.left)
        self.preorder(root.right)
    
    def inorder(self,root):
        if root is None:
            return None
        self.inorder(root.left)
        print(root.data)
        self.inorder(root.right)
    def postorder(self,root):
        if root is None:
            return None
        self.postorder(root.left)
        self.postorder(root.right)
        print(root.data)
        
op = operations()
root = op.tree([1,2,4,-1,-1,5,-1,-1,3,-1,6,-1,-1])
op.preorder(root)
print("inorder")
op.inorder(root)
print("postorder")
op.postorder(root)
        
        






    
            
            
                
