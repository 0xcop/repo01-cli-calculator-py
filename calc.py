import argparse

def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b
def div(a, b): 
    if b == 0:
        raise ZeroDivisionError("b cannot be zero")
    return a / b

def main():
    p = argparse.ArgumentParser()
    p.add_argument("op", choices=["add","sub","mul","div"])
    p.add_argument("a", type=float)
    p.add_argument("b", type=float)
    args = p.parse_args()
    ops = {"add": add, "sub": sub, "mul": mul, "div": div}
    print(ops[args.op](args.a, args.b))

if __name__ == "__main__":
    main()
