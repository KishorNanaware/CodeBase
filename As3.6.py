#program to display Type, size , memory address of variable 

def get_type(var_type):
    print("Type of variable ",type(var_type))

def get_memory_address(var_address):
    print("Memeory address of :",id(var_address))    

def get_size(var_size):
    print("Size of varable   ",len(var_size))


def main():
    str_var=input("Default variable :")    
    get_size(str_var)
    get_memory_address(str_var)
    get_type(str_var)

    print("************************")
    print("Chaeck for digit")
    if(str_var.isdigit()):
        int_var=int(str_var)
        get_memory_address(int_var)
        get_type(int_var)
    #get_size(int_var)
    
    print("************************")
    print("Chaeck for bool")
    if(str_var.strip().lower() in ("true","false")):
            float_var=bool(str_var)
            print("After type casting str to bool")
            get_memory_address(float_var)
            get_type(float_var)

    #get_size(float_var)
    
    


if __name__=="__main__":
    main()


