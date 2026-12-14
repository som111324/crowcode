from tools.file_tools import edit_file

result = edit_file(
    "hello.txt",
    "Hello from CrowCode!",
    "Hello from CrowCode v2!"
)

print(result)