def missing_num(arr):
    sorted_ = sorted(arr)

    for i in range(len(sorted_)):
        if sorted_[i] != i + 1:
            return i + 1
    
print(missing_num([1,4,3,2,6]))