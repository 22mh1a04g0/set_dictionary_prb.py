##1.create a list of squares of numbers 1 to 20
'''l=[x**2 for x in range(1,20)]
print(l)'''
###2.generate a list of even numbers between 1 and 50
'''l=[x for x in range(1,50) if x%2==0]
print(l)'''
###3.generate a list of odd numbers between 1 and 50
'''l=[x for x in range(1,50) if x%2==1]
print(l)'''
###4.create a list if numbers divisible by both 3 and 5 from 1 to 100
'''l=[x for x in range(1,100) if x%3==0 or x%5==0]
print(l)'''
###5.extract all vowels from the string"comprehension" into a list
'''n="comprehension"
d=[x for x in n if x in 'aeiouAEIOU']
print(d)'''
##6.from ["cat","dog","parrot","cow"], create a list of words with more than 3 letters
'''n=["cat","dog","parrot","cow"]
l=[x for x in n if len(x)>3]
print(l)'''
###7.create a list of the ASCII values of characters in "python"
'''n="python"
l=[ord(x)for x in n]
print(l)'''
###8.generate a list of prime nuumbers between 10 and 50
'''l=[x for x in range(10,50) if all(x%y!=0 for y in range(2,x))]
print(l)'''
'''n=[10,11,12,13]
l={x:'prime' if all(x%y!=0 for y in range(2,x))else'not prime' for x in n}
print(l)'''
###9.create a list of (number,square)tuples for numbers from 5 to 10
'''l=[(x,x**2) for x in range(5,10)]
print(l)'''
###10.from a list of names,create a list of names that start with "a"or"A"
'''n=["anil","Aditya","balu","chinni"]
l=[x for x in n if x[0]=="a"or x[0]=="A"]
print(l)'''
###11.flatten a 2D list like [[1,2],[3,4],[5,6]] into a single list
'''n = [[1,2],[3,4],[5,6]]
l = [x for row in n for x in row]
print(l)'''
###12.add elements of two lists element wise-eg:[1,2,3]+[10,20,30]
'''n=[1,2,3]
m=[10,20,30]
l=[x+y for x,y in zip(n,m)]
print(l)'''
###13.find all palidrome words from ['level','python','madam','racecar']
'''n=["level","python","madam","world","rececar"]
l=[x for x in n if x== x[::-1]]
print(l)'''
###14.create a list of products of pairs (i*j)where  in in [2,4,6] and j in [1,3,5]
'''n=[2,4,6]
m=[1,3,5]
l=[x*y for x,y in zip(n,m)]
print(l)'''
'''l=tuple(x**2 for x in range(1,5))
print(l)'''
'''l=tuple( x for x in range(1,15)if x%2==1)
print(l)'''
'''l=[x for x in range(1,50)if x%3==0 or x%5==0]
print(l)'''
'''n="comprehension"
l=tuple( x for x in n if x in 'aeiou')
print(l)'''
'''n=["cat","dog","parrot","cow"]
l=tuple(x for x in n if len(x)>3)
print(l)'''
'''n='python'
l=tuple(ord(x) for x in n)
print(l)'''
'''l=tuple(x for x in range(10,50) if all(x%y!=0 for y in range(2,x)))
print(l)'''
'''l=tuple((x,x**2)for x in range(5,10))
print(l)'''
'''n=["anil","adi","Arya","chinnu"]
l=tuple(x for x in n if x[0]=="a"or x[0]=="A")
print(l)'''
'''n=[[1,2],[3,4],[5,6]]
l=tuple(x for row in n for x in row )
print(l)'''
'''n=[1,2,3]
m=[10,20,30]
l=tuple(x+y for x,y in zip(n,m))
print(l)'''
'''n=["level","python","madam","world","rececar"]
l=tuple(x for x in n if x== x[::-1])
print(l)'''
'''n=[2,4,6]
m=[1,3,5]
l=tuple(x*y for x,y in zip(n,m))
print(l)'''
