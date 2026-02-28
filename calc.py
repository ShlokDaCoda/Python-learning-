
while True:
    
    num1 = input("first num: ")
    while not num1.replace(".","").isnumeric(): #only replaces dot on this line to check 
        num1 = input("first num: ")

    op = input("plus, minus, times or divide: ").lower()
    while op not in ["plus", "minus", "times" , "divide"]:
        op = input("plus, minus, times or divide: ").lower()

    num2 = input("sec num: ")
    while not num2.replace(".","").isnumeric():  #only replaces dot on this line to check 
        num2 = input("sec num: ")

    num1 = float(num1)
    num2 = float(num2)
    if op == "plus":
        print(num1 + num2)
    elif op == "minus":
        print(num1 - num2)
    elif op == "times":
        print(num1 * num2)
    elif op == "divide":
        print(num1 / num2)
    
          
