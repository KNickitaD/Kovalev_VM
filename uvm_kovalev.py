import argparse
import pprint

#load 997
#read 67
#write 566
#sgn 118 215
# python uvm_kovalev.py -i program.asm -o emu-output.bin -t 1

def mask(n):
    return (1 << n) - 1

def load(A: int, B: int):
    cmd = 0
    cmd |= (A & mask(4))
    cmd |= (B & mask(29)) << 4
    return cmd.to_bytes(6, "little")

def read(A: int, B: int):
    cmd = 0
    cmd |= (A & mask(4))
    cmd |= (B & mask(7)) << 4
    return cmd.to_bytes(6, "little")

def write(A: int, B: int):
    cmd = 0
    cmd |= (A & mask(4))
    cmd |= (B & mask(30)) << 4
    return cmd.to_bytes(6, "little")

def sgn(A: int, B: int, C: int):
    cmd = 0
    cmd |= (A & mask(4))
    cmd |= (B & mask(7)) << 4
    cmd |= (C & mask(30)) << 11
    return cmd.to_bytes(6, "little")

def test():
    assert list(load(11, 997)) == [0x5B, 0x3E, 0x00, 0x00, 0x00, 0x00]
    assert list(read(15, 67)) == [0x3F, 0x04, 0x00, 0x00, 0x00, 0x00]
    assert list(write(6, 566)) == [0x66, 0x23, 0x00, 0x00, 0x00, 0x00]
    assert list(sgn(5, 118, 215)) == [0x65, 0xBF, 0x06, 0x00, 0x00, 0x00]

def asm(IR):
    bytecode = bytes()
    for op, *arg in IR:
        if op == "load":
            bytecode += load(11, arg[0])
        elif op == "read":
            bytecode += read(15, arg[0])
        elif op == "write":
            bytecode += write(6, arg[0])
        elif op == "sgn":
            bytecode += sgn(5, arg[0], arg[1])
        else:
            print("ERROR ASM FUNC")
    return bytecode


def parse(text):
    IR = []
    for line in text.splitlines():
        parts = line.strip().split()
        if not parts:
            continue
        cmd = parts[0]
        args = tuple(int(x) for x in parts[1:])
        IR.append((cmd, *args))
    return IR


def main():
    test()

    parser = argparse.ArgumentParser()
    parser.add_argument("-i", "--input", required=True)
    parser.add_argument("-o", "--output", required=True)
    parser.add_argument("-t", "--test", required=True)
    args = parser.parse_args()

    with open(args.input) as file:
        text = file.read()

    IR = parse(text)
    bytecode = asm(IR)

    with open(args.output, "wb") as output:
        output.write(bytecode)

    print("Commands:", len(IR))

    if args.test == "1":
        pprint.pprint(IR)
        print("Bytecode:")
        for i in range(0, len(bytecode), 6):
            print(" ".join(hex(b) for b in bytecode[i:i+6]))



if __name__ == "__main__":
    main()
