# ! this is the string slicing method ..we can  print only the some slice of our string
# ! by using the slicing method in python ..it is very useful when we want to print only some part of our string and not the whole string


NAME = "SAHIL AND THIS IS THE TUTORIAL OF SLICING IN PYTHON"

# suppose i want to print only the  tutorial part og the name string ..then this we can do this 

print(NAME[22:31]) # ! this will print the tutorial part of the string

print(NAME[-29:-21:2])

# * this is means start:stop:step
#  *step means kitne character skip karne hain 
# *.for example if we want to print only the odd index character of the string then we can use the step value as 2 
# * and if we want to print only the even index character of the string then we can use the step value as 1