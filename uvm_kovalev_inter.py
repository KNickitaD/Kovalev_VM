import argparse
import json

# python uvm-interp.py -i emu-output.bin -o dump -r '0-100'
# python uvm_kovalev.py -i kov-prog.asm -o program.bin -t 1
def mask(n):
    return ((1 << n) - 1)

def execute(bytecode):
    akk = 0
    memory = [0] * 20
    for i in range(0,len(bytecode),6):
        command = bytecode[i:i+6]
        command=int.from_bytes(command,'little')
        op = command & 0B1111
        if op == 11:
            const = (command >> 4) & mask(29)
            akk = const
        elif op == 15:
            shift = (command >> 4) & mask(7)
            akk = memory[shift + akk]
        elif op == 6:
            addr = (command >> 4) & mask(30)
            memory[addr] = akk
        elif op == 5:
            shift = (command >> 4) & mask(7)
            adr_c = (command >> 11) & mask(30)

            value = memory[adr_c]

            if value > 0:
                result = 1
            elif value < 0:
                result = -1
            else:
                result = 0

            dst = akk + shift
            memory[dst] = result

        else:
            print("Unknown opcode:", op)
            
    return akk, memory


def parse_range(r):
    lo, hi = r.split("-")
    return int(lo), int(hi)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-i", "--input", required=True)
    parser.add_argument("-o", "--output", required=True)
    parser.add_argument("-r", "--range", required=True)
    args = parser.parse_args()

    lo, hi = parse_range(args.range)

    with open(args.input, "rb") as file:
        bytecode = file.read()

    akk, memory = execute(bytecode)

    dump = {
        "akk": akk,
        "memory": {str(i): memory[i] for i in range(lo, hi+1)}
    }

    with open(args.output, "w") as f:
        json.dump(dump, f, indent=2)

    print("Done. akk =", akk)


if __name__ == "__main__":
    main()