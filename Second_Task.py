def remove_duplicate(data) :
    unique_data = list(dict.fromkeys(data))
    
    cleaned_data = [x for x in unique_data if x >= 0]
    return cleaned_data


raw_data = {2,3,4,5,2,3,-1,-3,-3}
print(remove_duplicate(raw_data))