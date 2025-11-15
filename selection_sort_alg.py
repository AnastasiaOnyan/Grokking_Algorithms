#selecion sort algorithm

my_array = [64, 34, 64, 25, 12, 22, 11, 90, 5, -100, 0, 0, 0, 34, 34, 34]
# my_array = [1, 5, 0, -5, -10, 3]
# my_array = []
# my_array = [-1, -1, -1]

#firts version (this version is better than from Grokking algorithms)
def sort_elements(arr_of_elems):
    n = len(arr_of_elems)
    if n == 0:
        return []
    
    for i in range(n):
        min_index = i
        for j in range(i+1, n):
            if arr_of_elems[j] < arr_of_elems[min_index]:
                min_index = j
        arr_of_elems[i], arr_of_elems[min_index] = arr_of_elems[min_index], arr_of_elems[i]
    return arr_of_elems


print(sort_elements(my_array))


#second version (from Grokking algorithms book)
def find_minimal(arr_of_elems):
    if len(arr_of_elems) == 0:
        print("No elements in the array!")
        return None
    min_elem = arr_of_elems[0]
    min_index = 0
    for i in range(len(arr_of_elems)):
        if arr_of_elems[i] < min_elem:
            min_elem = arr_of_elems[i]
            min_index = i
    return min_index

def sort_elements(arr_of_elems):
    sorted_arr = []
    if len(arr_of_elems) == 0:
        print("No elements in the array!")
        return None
    for i in range(len(arr_of_elems)):
        min_index = find_minimal(arr_of_elems)
        min_elem = arr_of_elems[min_index]
        arr_of_elems.pop(min_index)
        sorted_arr.append(min_elem)
    return sorted_arr

print(sort_elements(my_array))
    
    
