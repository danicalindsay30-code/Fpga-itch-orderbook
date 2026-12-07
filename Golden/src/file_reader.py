import gzip


def reader( binaryFilePath,require_end_marker = True):

    """FUNCTION: turns the file into a stream of individual messages
       INPUT: path to a .gz BinaryFile 
       OUTPUT: one message's bytes at a time"""
  
    with gzip.open(binaryFilePath,'rb') as f:
        while True:
            length_prefix = f.read(2)

            if length_prefix == b"":
                if require_end_marker:
                    raise ValueError("File ended without end marker")
                return
            
            if len(length_prefix) == 1:
                raise ValueError("Truncated error")

            N = int.from_bytes(length_prefix,"big")
            
            if  N>0:
                message = f.read(N)
                if len(message) != N:
                    raise ValueError("Message not fetched correctly")
                else:
                    yield message

            if  N == 0:
                return 





    

    

