def ChkGreater() :
    N1 = int(input("Enter First number :"))
    N2 = int(input("Enter Second number :"))

    if (N1>N2) :
        print(f"{N1} is Greater than {N2}")
    else :
        print(f"{N1} is Smaller than {N2}")


def main() :
    print("Main function calls ChkGreater function")
    ChkGreater()
    print("ChkGreater function executed successfull")

if __name__ == "__main__" :
    main()