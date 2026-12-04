def list1(list):
    for n in list:
        count = list.count(n)
        if count > 1:
            print(n, "=", count)

list = [22, 33, 44, 55, 66, 22, 44, 77, 88, 11] 
list1(list)
