import argparse

# python uvm-interp.py -i emu-output.bin -o dump -r '0-100'

def mask(n):
    return ((2**n)-1)

def execute(bytecode):
    stack = []
    memory = [0] * 20
    for i in range(0,len(bytecode),4):
        command = bytecode[i:i+4]
        command=int.from_bytes(command,'little')
        op = command & 0B1111_1111
        if op == 188:
            const = (command >> 8) & mask(23)
            stack.append(const)
        elif op == 222:
            addr = stack.pop()
            arg = memory[addr]
            stack.append(arg)
        elif op == 195:
            arg = stack.pop()
            addr = stack.pop()
            memory[addr] = arg
        elif op == 84:
            addr = stack.pop()
            const = (command >> 8) & mask(19-8+1)
            sumaddr = addr + const
            arg1 = memory[sumaddr]
            arg2 = stack.pop()
            stack.append(arg1==arg2)
    return stack, memory


def main():
    parser = argparse.ArgumentParser()        
    parser.add_argument('-i', '--input', required=True)      
    parser.add_argument('-o', '--output', required=True)
    parser.add_argument('-r', '--range', required=True)
    args = parser.parse_args()
    print(args.input, args.output, args.range)

    with open(args.input, "rb") as file:
        bytecode = file.read()
    print(bytecode)
    stack, memory = execute(bytecode)
    print(stack, memory)

if __name__ == "__main__":
    main()