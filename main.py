# file_name  = open("hello.txt", 'r')
# file_name.write("Hello Leakey")
# print(file_name)
# # file_contents = file_name.read()
# file_contents = file_name.readlines()
# for i in file_contents:
#  print(i.strip())

file_name  = open("world.txt", "w")
file_name.write("Hello world")
print(file_name)

file_content = file_name.read()
print(file_content)