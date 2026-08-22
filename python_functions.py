#### Python Functions
# Arguments are values passed to a function when it is called. 
# They allow functions to receive input data and perform operations using those values.
# def power(num):
#   print(num**2)
# power(12)
# Default argument: Default argument use 
# a predefined value when no value is passed during the function call.
# def power(num, exp = 2):
#   print(num**exp)
# power(12)
# Keyword Arguments: pass values using parameter names, so argument order does not matter.
# def power(num, exp):
#   print(num**exp)
# power(exp = 2,num = 12)
# Keyword Arguments: pass values using parameter names, so argument order does not matter:
# *args collects extra positional arguments as a tuple.
# **kwargs collects extra keyword arguments as a dictionary.
# def names(*args):
#   print(type(args))
#   for x in args:
#     print(x)
# names("Mohammad", "Ahmad", "Haidar")
# def mix(*args, **kwargs):
#   print(type(kwargs))
#   for x in args:
#     print(x)
#   for item in kwargs.items():
#     print(item[0], " : ", item[1])
# mix(1,2,3, name="ahmad", age=45)

