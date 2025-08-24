# 1. Create a set with integers and print it.
def fun():
    s={1,2,3,4,5}
    return s
print(fun())

# 2. Add a single item to a set.
def fun(s):
    s.add(6)
    return s
s=set(map(int,input("enter a numbers:").split()))
print(fun(s))

# 3. Add multiple items to a set using update().
def fun(s):
    s.update([5,6])
    return s
s=set(map(int,input("enter a numbers:").split()))
print(fun(s))

# 4. Remove an element using remove().
def fun(s):
    s.remove(5)
    return s
s=set(map(int,input("enter a numbers:").split()))
print(fun(s))

# 5. Remove an element using discard().
def fun(s):
    s.discard(5)
    return s
s=set(map(int,input("enter a numbers:").split()))
print(fun(s))

# 6. Pop an item from a set and display it.
def fun(s):
    s1=s.pop()
    print("removed item",s1)
    return s
s=set(map(int,input("enter a numbers:").split()))
print(fun(s))

# 7. Clear a set completely.
def fun(s):
    s.clear()
    return s
s=set(map(int,input("enter a number:").split()))
print(fun(s))

# 8. Check membership of an element in a set.
def fun(s,e):
    if e in s:
        return "true"
    else:
        return "false"
s=set(map(int,input("enter a numbers:").split()))
e=int(input("enter a number:"))
print(fun(s,e))

# 9. Create union of two sets
def fun(s,s1):
    u=s.union(s1)
    return u
s=set(map(int,input("enter a number:").split()))
s1=set(map(int,input("enter a number:").split()))
print(fun(s,s1))

# 10. Find intersection of two sets
def fun(s,s1):
    u=s.intersection(s1)
    return u
s=set(map(int,input("enter a number:").split()))
s1=set(map(int,input("enter a number:").split()))
print(fun(s,s1))

# 11. Find the difference between two sets.
def fun(s1,s2):
    return s1-s2
s1=set(map(int,input("enter a numbers: ").split()))
s2=set(map(int,input("enter a numbers: ").split()))
print(fun(s1,s2))

# 12. Find symmetric difference between sets.
def fun(s1,s2):
    return s1.symmetric_difference(s2)
s1=set(map(int,input("enter a numbers: ").split()))
s2=set(map(int,input("enter a numbers: ").split()))
print(fun(s1,s2))

# 13. Check if one set is subset of another
def fun(s1,s2):
    return s1.issubset(s2)
s1=set(map(int,input("enter a numbers: ").split()))
s2=set(map(int,input("enter a numbers: ").split()))
print(fun(s1,s2))

# 14. Check if one set is a superset of another.
def fun(s1,s2):
    return s1.issuperset(s2)
s1=set(map(int,input("enter a numbers: ").split()))
s2=set(map(int,input("enter a numbers: ").split()))
print(fun(s1,s2))

# 15. Convert a list with duplicates into a set.
def fun(l):
    return set(l)
l=list(map(int,input("enter a list:").split()))
print(fun(l))

# 16. Use set comprehension to create square numbers.
s={1,2,3,4,5}
s1={x*x for x in s}
print(s1)

# 17. Iterate over a set and print items.
def fun(s):
    for x in s:
        print(x)
s=set(map(int,input("enter a numbers:").split()))
fun(s)

# 18. Copy a set using copy().
def fun(s):
    return s.copy()
s=set(map(int,input("enter a numbers:").split()))
print(fun(s))

# 19. Remove duplicates from a list using set().
def fun(l):
    return set(l)
l=list(map(int,input("enter a list:").split()))
print(fun(l))

# 20. Use a set to store unique characters of a string.
def fun(s):
    return set(s)
s=input("enter a string:")
print(fun(s))