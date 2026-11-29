from functools import cache
## https://adventofcode.com/2025/day/7

grid=[list(line.strip("\n")) for line in open('input.txt') ]


height=len(grid)
width=len(grid[0])

beam_path=[[0 for i in range(width)] for _ in range(height)]

init_beam=grid[0].index('S')

def split_beam(grid):
    duplicates=0
    splits=0
    beam = {grid[0].index('S')}
    for row in range(1,height):
        new_beam=[]
        for col in beam:
            if grid[row][col]=='^':
                new_beam.append(col-1)
                new_beam.append(col+1)
                splits +=1
            else:
                new_beam.append(col)
        duplicates+=len(new_beam)-len(set(new_beam))
        beam=set(new_beam)
    return splits  

@cache
def path(row,col):

    if row>=height:
        return 1
    if col<0 or col>=width:
        return 0
    if grid[row][col]=='^':
        return path(row,col-1)+path(row,col+1)

    return path(row+1,col)

print(split_beam(grid))
print(path(0,init_beam))

