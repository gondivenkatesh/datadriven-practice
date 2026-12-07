def find_missing_ranges(nums: list, lower: int, upper: int) -> list:
   result = []
   start = lower 
   for num in nums :
     if start < num :
       result.append([start,num - 1])
     start = num + 1
   if start <= upper :
      result.append([start,upper])
   return result 


    
