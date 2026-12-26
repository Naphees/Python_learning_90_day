import os
# Python File Handle
# Python provides the open() method to  work with file.

# There are several file mode
# r = Read a file
# w = write a file (overwrites existing content)
# a = append data to a file
# x = create a new file ; error if it exists
# r+ = read and write
# w+ = write and read(overwrites)
# a+ = appendand read

# create a file
file = open("data.txt","w")
file.write("Hello Python , Today I completed python core concept")
file.close()


# read file
with open("data.txt","r") as file:
    print(file.read())


# update file
with open("data.txt","a") as file:
    file.write("\n Add new line")

with open("data.txt","r") as file:
    print(file.read())


# delete a file
if(os.path.exists("data.txt")):
    os.remove("data.txt")
    print("File deleted successfully!")
else:
    print("File does not exists")


# create a directory 
if(os.path.exists("dir")):
        print("dir directory exists")
else:
     os.mkdir("dir")
     print("dir directory created")

# remove empty directory
if(os.path.exists("dir")):
     os.rmdir("dir")
     print("directory removed successfully")