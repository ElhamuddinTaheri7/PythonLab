### class and object
# A class is a user-defined template for creating objects. 
# It bundles data and functions together, making it easier to manage and use them. 
# When we create a new class, we define a new type of object. We can then create multiple instances of this object type.
# Creating a Class
# Classes are defined using the class keyword, followed by the class name and a colon. Attributes are variables defined inside class and represent properties of the class. 
# Attributes can be accessed using dot (.) operator (e.g., MyClass.my_attribute).
# define a class
# class Dog:
#     sound = "bark"  # class attribute
# An object is a specific instance of a class. 
#  It holds its own set of data (instance variables) and can invoke methods defined by its class.
#  Multiple objects can be created from same class, each with its own unique attributes.
# class Dog:
#     sound = "bark"
# Creating object from class
# dog1 = Dog()  
# print(dog1.sound)
# class A:
#     value_1 = "Value"
#     def show(self):
#         print(self.value_1)
# temp = A()
# temp.show()
# print(temp.value_1)