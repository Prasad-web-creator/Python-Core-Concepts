

# def Animal(func):
#     def wrapper():
#         print("It is an animal")
#         func()
#     return wrapper



# def domesticAnimal(func):
#     def wrapper():
#         print("It is a domestic animal")
#         func()
#     return wrapper

# @Animal
# @domesticAnimal


def Word(fun):
    def fun1():
        print("This is an animal")
        fun()
    return fun1


@Word
def dog():
    print("Barking")
dog()