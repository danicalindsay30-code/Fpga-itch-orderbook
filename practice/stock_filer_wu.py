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


stream = [("N", 7, "ANN"), ("N", 12, "BOB"), ("M", 7, "hi"), ("M", 12, "yo"),
          ("M", 7, "bye"), ("S", 0, "open")]

wanted_names ={"ANN"}


stream = [
    ("N", 7, "ANN"),
    ("N", 12, "BOB"),
    ("M", 7, "hi"),
    ("M", 12, "yo"),
    ("M", 7, "bye"),
    ("S", 0, "open")
]

wanted_names = {"ANN"}


def keep(stream, wanted_names):

    wanted_ids = set()

    for record in stream:

        if record[0] == "N":

            if record[2] in wanted_names:
                wanted_ids.add(record[1])

        elif record[0] == "M":

            if record[1] in wanted_ids:
                yield record

        elif record[0] == "S":
            yield record


print(list(keep(stream, wanted_names)))
