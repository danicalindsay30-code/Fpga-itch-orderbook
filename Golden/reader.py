import gzip


def reader( binaryFilePath):

    "function: turns the file into a stream of individual messages"
  
    with gzip.open(binaryFilePath,'rb') as f:
        while True:
            length_prefix = f.read(2)
            if length_prefix == b"":
                raise ValueError("File ended without end marker")
            
            if len(length_prefix) == 1:
                raise ValueError("File ended in the middle of prefix")

            N = int.from_bytes(length_prefix,"big")
            
            if  N>0:
                message = f.read(int.from_bytes(length_prefix,"big"))
                if len(message) != int.from_bytes(length_prefix,"big"):
                    raise ValueError("Message not fetched correctly")
                else:
                    yield message

            if  N == 0:
                return 





    

    

