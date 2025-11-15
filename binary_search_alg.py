#binary search

def do_binary_search(massif: list, search_item) -> int:
    mas_len = len(massif)
    low = 0
    high = mas_len - 1
    
    if mas_len == 0:
        raise ValueError(f"{search_item} is not found")
    if mas_len == 1:
        if massif[0] == search_item:
            return 0
        
    while low <= high:
        mid = (low + high) // 2
        # mid = low + ((high - low) // 2) #more effective
        if (low == high) and massif[mid] != search_item:
            raise ValueError(f"{search_item} is not found")
        elif search_item == massif[mid]:
            return mid
        elif search_item < massif[mid]:
            high = mid - 1
        elif search_item > massif[mid]:
            low = mid + 1
    raise ValueError(f"{search_item} is not found")



print(do_binary_search([-1,0,3,5,9,12], 2))
print(do_binary_search([-1,0,5], 5))
print(do_binary_search([1, 2, 3, 4, 5, 7, 9], 7))
print(do_binary_search(["Bus", "Hello", "meow", "world"], "meow"))
print(do_binary_search([], 2))
print(do_binary_search([], "meow"))
print(do_binary_search([1, 2, 3, 3, 3], "meow"))
print(do_binary_search([], ""))
        
# assert do_binary_search([1, 2, 3, 4, 5, 7, 9], 7) == 5
# assert do_binary_search(["Bus", "Hello", "meow", "world"], "meow") == 2

# try:
#     do_binary_search([], 2)
# except ValueError:
#     pass
# else:
#     raise AssertionError

# print(do_binary_search([], "meow")) == ValueError
# assert do_binary_search([1, 2, 3, 3, 3], "meow") == ValueError
# assert do_binary_search([], "") == ValueError

