def decorate(fun):
    def wrapper():
        print("Before function call")
        fun()
        print("After function call")
    return wrapper

@decorate
def greet():
    print("Hello Python")

greet()
