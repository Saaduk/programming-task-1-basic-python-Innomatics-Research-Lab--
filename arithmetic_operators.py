def solve():
    # Read the first integer, a
    try:
        a = int(input())
    except EOFError:
        
        a = 3
    except ValueError:
        return


    try:
        b = int(input())
    except EOFError:
        b = 2
    except ValueError:
        return

    print(a + b)

    print(a - b)
    print(a * b)

if __name__ == '__main__':
    solve()