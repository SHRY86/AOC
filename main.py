import day1

def DisplayMenu():
    pass

if __name__ == '__main__':
    with open("./inputs/day1.txt") as f:
        product = day1.Solver().Solve(f)
        print(product)
