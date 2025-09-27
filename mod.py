def sum_multiples_3(x, y):
   
    if x > y:
        return None
        
    total_sum = 0

    for num in range(x, y + 1):
        if num % 3 == 0:
            total_sum += num
            
    return total_sum