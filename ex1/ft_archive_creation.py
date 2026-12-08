import sys


if len(sys.argv) == 2:
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{sys.argv[1]}'")
    try:
        opend_arg = open(sys.argv[1])
        x = opend_arg.read()
        print("---")
        print(f"{x}")
        print("---")
        opend_arg.close()
        print(f"File '{sys.argv[1]}' closed")
        a = x.split("\n")
        new_lst = []
        for j in a:
            new_lst += [j + "#"]
        new_content = "\n".join(new_lst)
        print("\n")
        print("Transform data:")
        print("---")
        print("\n")
        print(f"{new_content}")
        print("---")
        save_to_newfile = input("Enter new file name (or empty):")
        if save_to_newfile == "":
            print("Not saving data.")
        else:
            temp = open(save_to_newfile, "w")
            temp.write(new_content)
            temp.close()
            print(f"Data saved in file {save_to_newfile}.")
            print("Data saved in file 'filename'.")
    except Exception as error:
        print(f"Error opening file  '{sys.argv[1]}' :  {error}")
else:
    print(f"Usage: {sys.argv[0]} <file>")
