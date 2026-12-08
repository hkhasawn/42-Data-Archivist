import sys

if len(sys.argv) == 2:
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{sys.argv[1]}'")
    try:
        opend_arg = open(sys.argv[1])
        x = opend_arg.read()
        print("---")
        print(f"{x}")
        print("---")
        opend_arg.close()
        print(f"File '{sys.argv[1]}' closed")
    except Exception as error:
        print(f"Error opening file  '{sys.argv[1]}' :  {error}")
else:
    print(f"Usage: {sys.argv[0]} <file>")
