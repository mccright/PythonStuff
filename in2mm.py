#!/usr/bin/python3

import sys

# inch to millimeter to inch and inch to millimeter conversion formulas
#
# millimeter = inch * 25.4
# inch = millimeter * 0.03937008

def in2mm(in_value):
    inch = float(in_value)
    mm = inch * 25.4
    return mm

def mm2in(mm_value):
    mm = float(mm_value)
    inch = mm * 0.03937008
    return inch


def main(num_args: int, usage: str):
    if len(sys.argv) != num_args:
        this_script = sys.argv[0]
        usage_message = usage.replace("script_name", str(this_script))
        print(usage_message)
        sys.exit(1)
    else:
        print(f"{in2mm(sys.argv[1]):.2f}")


if __name__ == '__main__':
    main(2, 'USAGE: python3 script_name <length_in_inches>')
