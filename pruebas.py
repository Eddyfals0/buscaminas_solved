for n in range(8):
    for m in range(8):
        if n % 2 == 0:
            if m % 2 == 1:
                print(0,end="")
            else:
                print(1,end="")
        else:
            print(m % 2,end="")
    print()