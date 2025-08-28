from  art import logo
print(logo)


while True:

    def run_again():
        result = ""
        first_num = float(input("enter the first number: "))
        oper = input("enter a mathematical operator '+', '-', '*', '/' :  ")
        last_num = float(input("enter the second number: "))

        def add(n1, n2):
            return n1 + n2
        def sub(n1,n2):
            return n1 - n2
        def mul(n1,n2):
            return n1 * n2
        def div(n1,n2):
            return n1 / n2

        add = add(first_num,last_num)
        sub = sub(first_num,last_num)
        mul = mul(first_num,last_num)
        div = div(first_num,last_num)


        calc = {"+": add, "-": sub, "*": mul, "/": div}



        if oper == "+":
            print(f"{first_num} {oper} {last_num} = {add}")
            result = add
        elif oper == "-":
            print(f"{first_num} {oper} {last_num} = {sub}")
            result = sub
        elif oper == "*":
            print(f"{first_num} {oper} {last_num} = {mul}")
            result = mul
        elif oper == "/":
            print(f"{first_num} {oper} {last_num} = {div}")
            result = div



        cont = input(f"Type 'y' to continue calculating with {result}, or type 'n' to start new calculation: ")

        if cont == "n":
            run_again()
        if cont == "y":

            while True:
                oper = input("Pick an operation? '+', '-', '*', '/' ")
                last_num = float(input("what is the next number: "))
                first_num = result

                def add(n1, n2):
                    return n1 + n2

                def sub(n1, n2):
                   return n1 - n2

                def mul(n1, n2):
                   return n1 * n2

                def div(n1, n2):
                   return n1 / n2

                add = add(first_num, last_num)
                sub = sub(first_num, last_num)
                mul = mul(first_num, last_num)
                div = div(first_num, last_num)

                calc = {"+": add, "-": sub, "*": mul, "/": div}

                result = ""

                if oper == "+":
                    print(f"{first_num} {oper} {last_num} = {add}")
                    result = add
                elif oper == "-":
                    print(f"{first_num} {oper} {last_num} = {sub}")
                    result = sub
                elif oper == "*":
                    print(f"{first_num} {oper} {last_num} = {mul}")
                    result = mul
                elif oper == "/":
                    print(f"{first_num} {oper} {last_num} = {div}")
                    result = div

                cont = input(f"Type 'y' to continue calculating with {result}, or type 'n' to start new calculation: ")

                if cont == "y":
                    continue
                else:
                    break









    run_again()



