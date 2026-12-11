# Program: Problem 10 - Keep adding until done

packing_list = []

item = input("Item (done to stop): ")
while item != "done":
    packing_list.append(item)
    item = input("Item (done to stop): ")

print(f"You packed {len(packing_list)} items:")
for thing in packing_list:
    print(f"- {thing}")
