
def ag(*args):
    print(sum(args))



def add(**kwargs):
    for i,j in kwargs.items():
        print(f"key : {i} Value : {j}")

add(name="ram",age=12)