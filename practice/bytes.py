def hex_dec(str byte_h, end_typ):
   return bytes.fromhex(byte_h) 
   if end_typ == "big":
      

print(hex_dec("12 34"))


