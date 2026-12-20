#!/usr/bin/python3

import sys

# centimeter to inch and inch to centimeter conversion formulas
#
# centimeter = inch * 2.54
# inch = centimeter * .3937008

def cm2in(cm_value):
    cm = float(cm_value)
    inch = cm * .3937008
    return inch


def main(num_args: int, usage: str):
    if len(sys.argv) != num_args:
        this_script = sys.argv[0]
        usage_message = usage.replace("script_name", str(this_script))
        print(usage_message)
        sys.exit(1)
    else:
        print(f"{cm2in(sys.argv[1]):.2f}")


if __name__ == '__main__':
    main(2, 'USAGE: python3 script_name <length_in_centimeters>')
