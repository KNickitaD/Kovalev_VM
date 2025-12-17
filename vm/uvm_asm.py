import argparse
import pprint

# python uvm-asm.py -i emu-input.csv -o emu-output.bin -t 1

def asm_read_value():
    output = 0
    output |= 222
    return output.to_bytes(4, 'little')

def asm_write_value():
    output = 0
    output |= 195
    return output.to_bytes(4, 'little')

def asm_load_const(const: int):
    output = 0
    output |= 188
    output |= (const << 8)
    return output.to_bytes(4, 'little')

def asm_eq(offset: int):
    output = 0
    output |= 84
    output |= (offset << 8)
    return output.to_bytes(4, 'little')

def asm(IR):
    bytecode = bytes()
    for op, *arg in IR:
        if op == 'load_const':
            bytecode += asm_load_const(arg[0])
        elif op == 'read_value':
            bytecode += asm_read_value()
        elif op == 'write_value':
            bytecode += asm_write_value()
        elif op == 'equals':
            bytecode += asm_eq(arg[0])
        else:
            print("ERROR ASM FUNC")
    return bytecode

def test():
    assert list(asm_load_const(const=487)) == [0xBC, 0xE7, 0x01, 0x00]
    assert list(asm_read_value()) == [0xDE, 0x00, 0x00, 0x00]
    assert list(asm_write_value()) == [0xC3, 0x00, 0x00, 0x00]
    assert list(asm_eq(661)) == [0x54, 0x95, 0x02, 0x00]

def full_asm(text):
    text = text.strip()
    IR = [i.split(';') for i in text.splitlines()]
    IR = [(cmd, int(arg)) if arg else (cmd, )
        for cmd, arg in IR]
    return asm(IR), IR

def main():
    test()
    parser = argparse.ArgumentParser()        
    parser.add_argument('-i', '--input', required=True)      
    parser.add_argument('-o', '--output', required=True)
    parser.add_argument('-t', '--test', required=True)
    args = parser.parse_args()
    print(args.input, args.output, args.test)

    with open(args.input) as file:
        text = file.read()

    with open(args.output, 'wb') as output_file:
        bytecode, IR = full_asm(text)
        output_file.write(bytecode)
    print(len(IR))

    if args.test == '1': 
        pprint.pprint(IR)
        print(*[hex(i) for i in bytecode])

if __name__ == "__main__":
    main()
