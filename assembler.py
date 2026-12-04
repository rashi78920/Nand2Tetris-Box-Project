
import sys

# Hack Assembly instruction tables

DEST = {
    "": "000", "M": "001", "D": "010",
    "MD": "011", "A": "100", "AM": "101",
    "AD": "110", "AMD": "111"
}

JUMP = {
    "": "000", "JGT": "001", "JEQ": "010",
    "JGE": "011", "JLT": "100", "JNE": "101",
    "JLE": "110", "JMP": "111"
}

COMP = {
    "0":"0101010", "1":"0111111", "-1":"0111010",
    "D":"0001100", "A":"0110000", "M":"1110000",
    "!D":"0001101", "!A":"0110001", "!M":"1110001",
    "-D":"0001111", "-A":"0110011", "-M":"1110011",
    "D+1":"0011111", "A+1":"0110111", "M+1":"1110111",
    "D-1":"0001110", "A-1":"0110010", "M-1":"1110010",
    "D+A":"0000010", "D+M":"1000010",
    "D-A":"0010011", "D-M":"1010011",
    "A-D":"0000111", "M-D":"1000111",
    "D&A":"0000000", "D&M":"1000000",
    "D|A":"0010101", "D|M":"1010101"
}

SYMBOLS = {
    "SP":0, "LCL":1, "ARG":2, "THIS":3, "THAT":4,
    "SCREEN":16384, "KBD":24576
}

for i in range(16):
    SYMBOLS["R" + str(i)] = i


def clean_file(filename):
    lines = []

    with open(filename, "r") as file:
        for line in file:
            line = line.split("//")[0].strip()
            if line:
                lines.append(line)

    return lines


def assemble(filename):
    lines = clean_file(filename)
    symbols = SYMBOLS.copy()

    # First pass: Find labels
    rom = 0

    for line in lines:
        if line.startswith("(") and line.endswith(")"):
            label = line[1:-1]

            if label in symbols:
                raise ValueError("Duplicate label: " + label)

            symbols[label] = rom
        else:
            rom += 1

    # Second pass: Convert instructions
    output = []
    next_variable = 16

    for line in lines:

        if line.startswith("("):
            continue

        if line.startswith("@"):
            value = line[1:]

            if value.isdigit():
                number = int(value)
            else:
                if value not in symbols:
                    symbols[value] = next_variable
                    next_variable += 1

                number = symbols[value]

            output.append(format(number, "016b"))

        else:
            dest = ""
            jump = ""

            if ";" in line:
                line, jump = line.split(";")

            if "=" in line:
                dest, comp = line.split("=")
            else:
                comp = line

            comp = comp.strip()
            dest = dest.strip()
            jump = jump.strip()

            if comp not in COMP or dest not in DEST or jump not in JUMP:
                raise ValueError("Invalid instruction: " + line)

            binary = "111" + COMP[comp] + DEST[dest] + JUMP[jump]
            output.append(binary)

    return output, symbols


if __name__ == "__main__":

    try:
        filename = sys.argv[1]

        machine_code, symbols = assemble(filename)

        output_file = filename.replace(".asm", ".hack")

        with open(output_file, "w") as file:
            file.write("\n".join(machine_code) + "\n")

        with open("symbols.txt", "w") as file:
            for name, address in sorted(symbols.items()):
                file.write(name + " = " + str(address) + "\n")

        print("Assembly successful!")
        print("Machine code saved in:", output_file)
        print("Symbol table saved in: symbols.txt")

    except Exception as error:
        print("Error:", error)
