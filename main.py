#create class
class employee:
    #initializing
    def __init__(self):
        print("employee created")
    #calling destructor
        print("Destructor called")

def Create_obj():
    print("Making object...")
    obj = employee()
    print("Function ended...")
    return obj

print("Calling Create_obj() function...")
obj = Create_obj()
print("Proggram ended...")