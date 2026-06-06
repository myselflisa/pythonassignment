#Write functions to find maximum and minimum in a list without using built-in max()/min().
def find_max(numbers):
    maximum=numbers[0]
    for num in numbers:
        if num>maximum:
            maximum=num
    return maximum

def find_min(numbers):
    minimum=numbers[0]
    for num in numbers:
        if num<minimum:
            minimum=num
        return minimum
nums=[12,45,7,89,23,5]
print("Maximum:",find_max(nums))
print("MInimum:",find_min(nums))