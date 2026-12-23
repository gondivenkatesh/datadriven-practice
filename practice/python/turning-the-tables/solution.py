def transpose(grid):
  if not grid or  not grid[0]:
    return []
  row =  len(grid)
  col = len(grid[0])
  result = []
  for i in range(col)  :
    new_row = []
    
    for j in range(row) :
       new_row.append(grid[j][i])
    result.append(new_row)
  return result 
