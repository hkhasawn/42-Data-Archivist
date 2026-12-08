def secure_archive(
    file_name: str,
    action: str = "read",
    content: str = ""
) -> tuple[bool, str]:
    try:
        if action == "read":
            with open(file_name, "r") as file:
                data = file.read()
                return (True, data)

        elif action == "write":
            with open(file_name, "w") as file:
                file.write(content)
                return (True, "Content successfully written to file")
        return (False, "Invalid action")
    except Exception as error:
        return (False, str(error))
