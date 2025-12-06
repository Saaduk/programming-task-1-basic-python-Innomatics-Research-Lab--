def solve():
    # Read the integer N
    try:
        N = int(input())
    except EOFError:
        return
    except ValueError:
        return

    if N % 2 != 0:
        print("Weird")
    else:
        if N >= 2 and N <= 5:
            print("Not Weird")
        
        elif N >= 6 and N <= 20:
            print("Weird")
            
        elif N > 20:
            print("Not Weird")

if __name__ == '__main__':
    solve()