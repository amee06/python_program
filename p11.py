with open("test.txt", "w") as f: 
    f.write("Hello Students this is python!") 
    with open("test.txt", "r") as f:
     content = f.read() 
     print("File content:", content) 