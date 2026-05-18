'''
binary Search algorithm checking
'''

def binary_search(my_list,item):    
    low = 0
    high = len(my_list)-1
    
    while low<=high:
        mid = (low+high)//2
        guess= my_list[mid]
        if guess == item:
            return mid
        if guess>item:
            high=mid-1
        else:
            low=mid+1
    return None



my_list=[1,3,5,7]

result = binary_search(my_list, 7)

print(f"Item found at index: {result}")