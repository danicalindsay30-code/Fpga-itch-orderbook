def read_file(filepath):
    with open(filepath,"rb") as f:##rb means read binary 
        data = f.read()
    return data