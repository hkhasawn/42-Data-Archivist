import sys


if len(sys.argv) == 2:
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{sys.argv[1]}'")

    try:
        opened_arg = open(sys.argv[1])
        x = opened_arg.read()

        print("---")
        print(x)
        print("---")

        opened_arg.close()

        print(f"File '{sys.argv[1]}' closed")

        a = x.split("\n")
        new_lst = []

        for j in a:
            new_lst += [j + "#"]

        new_content = "\n".join(new_lst)

        print()
        print("Transform data:")
        print("---")
        print(new_content)
        print("---")

        print("Enter new file name (or empty):")

        save_to_newfile = sys.stdin.readline().strip()

        if save_to_newfile == "":
            print("Not saving data.")
        else:
            try:
                temp = open(save_to_newfile, "w")
                temp.write(new_content)
                temp.close()

                print(f"Data saved in file '{save_to_newfile}'.")
            except Exception as error:
                sys.stderr.write(
                    f"[STDERR] Error opening file "
                    f"'{save_to_newfile}': {error}\n"
                )
                print("Data not saved.")

    except Exception as error:
        sys.stderr.write(
            f"[STDERR] Error opening file "
            f"'{sys.argv[1]}': {error}\n"
        )
else:
    print(f"Usage: {sys.argv[0]} <file>")
