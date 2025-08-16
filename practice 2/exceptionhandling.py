try:
    num1=int(input("Please Enter the fist number: "))
    num2=int(input("Please Enter the second number: "))

    answer=num1/num2
    print(answer)
except ValueError:
    print("oops !")
except ZeroDivisionError:
    print("Divivding by zero.")
finally:
    print("")
