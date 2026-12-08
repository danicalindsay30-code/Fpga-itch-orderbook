# rec = bytes.fromhex("42 002A 414E4E202020")

# name = rec[3:9]
# print(name)
# name = name.decode("ascii")
# print(name)
# name = name.rstrip()
# print(name)
# directory = [(7, "ANN"), (12, "BOB"), (3, "CAT")]
# stock = {}
# for i in directory:
#     stock[i[1]] = i[0]

# print(stock)
# id_set = set()
# for key in stock:
#     id_set.add(stock[key])

# print(id_set)
# #sets are unchangeable and unorderable and doo not allow duplicates which is good
# #for storing stock tracking numbers that need to be accessed at the starto fthe day and unchanged 


# stream = [("N", 7, "ANN"), ("N", 12, "BOB"), ("M", 7, "hi"), ("M", 12, "yo"),
#           ("M", 7, "bye"), ("S", 0, "open")]

# wanted_names ={"ANN"}


# stream = [
#     ("N", 7, "ANN"),
#     ("N", 12, "BOB"),
#     ("M", 7, "hi"),
#     ("M", 12, "yo"),
#     ("M", 7, "bye"),
#     ("S", 0, "open")
# ]

# wanted_names = {"ANN"}


# def keep(stream, wanted_names):

#     wanted_ids = set()

#     for record in stream:

#         if record[0] == "N":

#             if record[2] in wanted_names:
#                 wanted_ids.add(record[1])

#         elif record[0] == "M":

#             if record[1] in wanted_ids:
#                 yield record

#         elif record[0] == "S":
#             yield record


# print(list(keep(stream, wanted_names)))

rec = bytes.fromhex("42 002A 414E4E202020")
##1 byte  ,ASCII : type 
##2 bytes: id 
##6 bytes : name

print(rec[0], rec[0:1])
#when you index a byte it returns an integer representing the byte's numerical value 
##when you slice a bytes object python returens another bytes object 
badge_id = int.from_bytes(rec[1:3])
print(badge_id)
badge_name = rec[3:9].decode("ascii").rstrip()
print(badge_name)

directory = [(7, "ANN"), (12, "BOB"), (3, "CAT")]
badges = {}
#stock locate -> ticker 
#id -> name
for badge in directory:
    badges[badge[0]] = badge[1]
wanted = {"BOB", "CAT"}

id_set = set()

for stock_locate in badges:
   if badges[stock_locate] in wanted:
       id_set.add(stock_locate)

print(id_set)
      
      
