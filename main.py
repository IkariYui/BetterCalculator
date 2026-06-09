def addmultiplenumbers(numbers):
    return sum(numbers)
 
 
def multiplymultiplenumbers(numbers):
    result = 1
    for n in numbers:
        result *= n
    return result
 
 
def isiteven(num):
    return isinstance(num, int) and num % 2 == 0
 
 
def isitaninteger(num):
    return isinstance(num, int) or (isinstance(num, float) and num.is_integer())
 
 
def main():
    print("Calculator")
    print("----------")
    print("1. Add numbers")
    print("2. Multiply numbers")
    print("3. Check if even")
    print("4. Check if integer")
 
    choice = input("\nChoose (1-4): ").strip()
 
    if choice in ("1", "2"):
        raw = input("Enter numbers separated by spaces: ").strip()
        numbers = [float(x) for x in raw.split()]
 
        if choice == "1":
            result = addmultiplenumbers(numbers)
        else:
            result = multiplymultiplenumbers(numbers)
 
        print(int(result) if isinstance(result, float) and result.is_integer() else result)
 
    elif choice in ("3", "4"):
        num = float(input("Enter a number: ").strip())
        if num.is_integer():
            num = int(num)
 
        if choice == "3":
            print(isiteven(num))
        else:
            print(isitaninteger(num))
 
    else:
        print("Invalid choice.")
 
 
if __name__ == "__main__":
    main()