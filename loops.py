def solve():
    try:
        N = int(input())
    except EOFError:
        N = 5
    except ValueError:
        return

    for i in range(N):
        
        print(i * i)

if __name__ == '__main__':
    solve()