#### MAP
# map() function in Python applies a function to every element of one or more iterables and 
# returns a map object (iterator) containing the transformed results. 
# It is commonly used for element-wise operations and can often replace explicit loops with shorter and more readable code.
# s = [1, 2, 3, 4]
# temp = lambda x : x**2
# res = map(temp, s)
# print(list(res))
### reduce
# reduce() function (from the functools module) applies a function cumulatively to the elements of an iterable and returns a single final value. 
# It processes elements step-by-step, combining two elements at a time until only one result remains.
# from functools import reduce
# a = ["Geeks", "for", "Geeks"]
# r = reduce(lambda x, y: x + " " + y, a)
# print(r)
### filter
# filter() function is used to extract elements from an iterable (like a list, tuple or set) that satisfy a given condition. 
# It works by applying a function to each element and keeping only those for which function returns True.
# def starts_a(w):
#     return w.startswith("a")
# li = ["apple", "banana", "avocado", "cherry", "apricot"]
# res = filter(starts_a, li)
# print(list(res))