# 1. Create an empty set and add elements one by one.
# def fun(n):
#     s=set()
#     for i in range(1,n+1):
#         s.add(i)
#     return s
# n=int(input("enter a number:"))
# print(fun(n))

# 2. Use a set in a loop to collect unique items.
# def fun(l):
#     return set(l)
# l=set(map(int,input("enter a list:").split()))
# print(fun(l))

# 3. Test if two sets are disjoint.
# def fun(s1,s2):
#     return s1.isdisjoint(s2)
# s1=set(map(int,input("enter a list:").split()))
# s2=set(map(int,input("enter a list:").split()))
# print(fun(s1,s2))

# 4. Convert tuple to set.
# def fun(s):
#     return set(s)
# s=tuple(map(int,input("enter a list:").split()))
# print(fun(s))

# 5. Convert set to list
# def fun(s):
#     return list(s)
# s=set(map(int,input("enter a set:").split()))
# print(fun(s))

# 6. Merge multiple sets into one.
# def fun(s1,s2):
#     s=set()
#     for i in s1:
#         for j in s2:
#             s.update([i,j])
#     return s
# s1=set(map(int,input("enter a set:").split()))
# s2=set(map(int,input("enter a set:").split()))
# print(fun(s1,s2))

# 7. Filter a list using set membership.
# def fun(l,l1):
#     s=set(l1)
#     result=[x for x in l if x in s]
#     return result
# l=list(map(int,input("enter a set:").split()))
# l1=list(map(int,input("enter a set:").split()))
# print(fun(l,l1))

# 8. Find unique words in a sentence using set.
# def fun(s):
#     words=s.split()
#     return set(words)
# s=input("enter a string:")
# print(fun(s))

# 9. Count unique vowels in a string.
# def fun(s):
#     c=0
#     v="aeiou"
#     for i in s:
#         if i in v:
#             c+=1
#     return c
# s=input("enter a string:")
# print(fun(s))

# 10. Get common elements from three sets.
# def fun(s1, s2, s3):
#     return s1 & s2 & s3 
# s1 = set(map(int, input("Enter first set: ").split()))
# s2 = set(map(int, input("Enter second set: ").split()))
# s3 = set(map(int, input("Enter third set: ").split()))
# print(fun(s1, s2, s3))

# 11. Find non-overlapping items between two sets.
# def fun(s1,s2):
#     return s1.symmetric_difference(s2)
# s1 = set(map(int, input("Enter first set: ").split()))
# s2 = set(map(int, input("Enter second set: ").split()))
# print(fun(s1, s2,))

# 12. Use set to find repeated items in a list.
# def fun(l):
#     s1=[]
#     s=set()
#     for i in l:
#         if i not in s:
#             s.add(i)
#         else:
#             s1.append(i)
#     print("the non repeated items",s)
#     print("the repeated items",s1)    
# l = list(map(int, input("Enter first set: ").split()))
# fun(l)

# 13. Compare two sets and print differences.
# def fun(s1,s2):
#     return s1-s2
# s1 = set(map(int, input("Enter first set: ").split()))
# s2 = set(map(int, input("Enter second set: ").split()))
# print(fun(s1, s2,))

# 14. Perform chained union of multiple sets.
# def fun(s1,s2,s3):
#     return s1.union(s2,s3)
# s1 = set(map(int, input("Enter first set: ").split()))
# s2 = set(map(int, input("Enter second set: ").split()))
# s3 = set(map(int, input("Enter third set: ").split()))
# print(fun(s1, s2, s3))

# 15. Use set to filter out special characters from a string.
# def fun(s):
#     allowed = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 ")
#     result = ""
#     for ch in s:w
#         if ch in allowed:
#             result += ch
#     return result
# s = input("Enter a string: ")
# print(fun(s))

# 16. Find all even numbers from 1 to 50 using set.
# def fun(n):
#     s=set()
#     for i in range(1,n+1):
#         if i%2==0:
#             s.add(i)
#     return s
# n=int(input("enter a number:"))
# print(fun(n))
    
# 17. Combine numbers and letters into a single set.
# def fun(n,l):
#     s=set()
#     return s.union(n,l)
# n=list(map(int,input("enter a numbers:").split()))
# l=input("enter characters:")
# print(fun(n,l))

# 18. Identify duplicate words from a paragraph using set.
# def fun(p):
#     s=set()
#     s1=set()
#     words=p.split()
#     for word in words:
#         if word  in s:
#             s1.add(word)
#         else:
#             s.add(word)
#     return s1
# p=input("enter a string:")
# print(fun(p))
        
# 19. Find if any letter is repeated in a string using set.
# def fun(str):
#     seen=set()
#     duplicate=set()
#     for word in str:
#         if word in seen:
#             duplicate.add(word)
#         else:
#             seen.add(word)
#     return duplicate
# s=input("enter a string:")
# print(fun(s))
    
# 20. Print ASCII codes of unique characters in a string.
# def fun(s):
#     res=set()
#     s1=set(s)
#     for ch in s1:
#         res.add(ord(ch))
#     return res
# s=input("enter a string:")
# print(fun(s))