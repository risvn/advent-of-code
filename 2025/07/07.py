
## https://adventofcode.com/2025/day/7

grid=[list(line.strip("\n")) for line in open('sample.txt') ]


height=len(grid)
weight=len(grid[0])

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

print(split_beam(grid))

