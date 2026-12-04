def common_elements(list1, list2):
    common = []

    for item in list1:
        if item in list2:
            common.append(item)

    return common


list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]

result = common_elements(list1, list2)

print("Common elements:", result)
