import argparse
import json

# python uvm-interp.py -i emu-output.bin -o dump.json -r 0-100

def mask(n):
    return (1 << n) - 1

def execute(bytecode):
    akk = 0
    memory = [0] * 2048  # запас по памяти

    # Для пятого этапа
    # memory[100] = -3
    # memory[101] = 0
    # memory[102] = 5
    # memory[103] = -1
    # memory[104] = 7
    # memory[105] = 0
    # memory[106] = -9
    # memory[107] = 2

    for i in range(0, len(bytecode), 6):
        command = int.from_bytes(bytecode[i:i+6], "little")
        op = command & 0b1111

        if op == 11:
            B = (command >> 4) & mask(29)
            akk = B
        elif op == 15:
            B = (command >> 4) & mask(7)
            addr = akk + B
            akk = memory[addr]
        elif op == 6:
            B = (command >> 4) & mask(30)
            memory[B] = akk
        elif op == 5:
            B = (command >> 4) & mask(7)
            C = (command >> 11) & mask(30)

            value = memory[C]
            if value > 0:
                result = 1
            elif value < 0:
                result = -1
            else:
                result = 0

            dst = akk + B
            memory[dst] = result

        else:
            print("Unknown opcode:", op)

    return akk, memory


def parse_range(r):
    lo, hi = r.split("-")
    return int(lo), int(hi)


def main():
    parser = argparse.ArgumentParser(description="UVM Interpreter")
    parser.add_argument("-i", "--input", required=True, help="Binary input file")
    parser.add_argument("-o", "--output", required=True, help="Memory dump file (json)")
    parser.add_argument("-r", "--range", required=True, help="Memory range, e.g. 0-100")
    args = parser.parse_args()

    lo, hi = parse_range(args.range)

    with open(args.input, "rb") as f:
        bytecode = f.read()

    akk, memory = execute(bytecode)

    dump = {
        "akk": akk,
        "memory": {str(i): memory[i] for i in range(lo, hi + 1)}
    }

    with open(args.output, "w") as f:
        json.dump(dump, f, indent=2)

    print("Execution finished.")
    print("Accumulator:", akk)
    print(f"Memory dump saved to {args.output}")


if __name__ == "__main__":
    main()
