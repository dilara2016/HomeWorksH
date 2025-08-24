def rw(string):
    string = string.replace(" ", "")
    string = string.replace("\t", "")
    string = string.replace("\n", "")
    return string

text = input("enter String:\n")
result = rw(text)
print(result)