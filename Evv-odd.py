import sys


if len(sys.argv) == 3:
    script_name = sys.argv[0]
    num1 = int(sys.argv[1])
    num2 = int(sys.argv[2])
    print("User provided numbers:")
else:
    script_name = sys.argv[0]
    num1 = 10
    num2 = 15
    print("No input given -- using default numbers:")

print("Script Name:", script_name)

print("Number 1:", num1)
print("Number 2:", num2)
if num1 % 2 == 0:
    n1_status = "EVEN"
else:
    n1_status = "ODD"

if num2 % 2 == 0:
    n2_status = "EVEN"
else:
    n2_status = "ODD"

print("\nNumber 1 is:", n1_status)
print("Number 2 is:", n2_status)