from file_reader import read_file

def test_read_file(tmp_path):

    ##create the temporary test file
    test_file = tmp_path /"test.bin"
    #tmp_path is a built in pytest fixture,
    #automatically creates the files inside it, write data to those files
    ##read them and delet them automatically after testing

    #write binary date
    test_file.write_bytes(b"\x01\x02\x03\x04")

    #read file using the function
    result = read_file(test_file)

    #check the result
    assert result ==b"\x01\x02\x03\x04"