# Memory structure in the Python
# After the python Software started it takes RAM memory from Operating System
# RAM Memory is classfied into follows:

# 1) Claas/Method: 
# In this area contain function block,class,methods,All types of structure.
# 

# 2)Stack Memory
# In the stack memory the layer are formed like stack 1,2,3,4,5
# methdo/class/function variable is stored in this section 
# files variable(Regular variables) are stored n stack memory but it is stored till the last 
# line of code execution 


# 3)Heap Memory


# 4)PC(Program counter)


# 5)Native Memory




name="Just Byte Coder" 
# in above "name variable is stored in stcak memory as a file variable "
# and the data of name variable [Just Byte coder]data here is stored in Heap memory (object)
fullName=name  
# These both also the file  variables so, it aslo stores in stack memory.
print(name)
# if we give any excution in code it store in stack memory 

def sum(a,b,):
    return a+b
# All tyep of fnction or class i.e.structures are store in class/metod area.
sum(10,20)
sum(30,80)
sum(90,30)
sum(50,80)
# Above all the execution is stored in stcak memory
# it is stored in layer type like 1) sum is stored in stack 1 and it is destroy after
# immediately execution of line.
# it is one by one create and destroy immediately 
# means that line no.38 sum function i screted and destroy after extcution of line no.38
# like this happen for every function call execution line.