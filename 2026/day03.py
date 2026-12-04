from lib.filehelper import file_to_str_array
from collections import defaultdict
# pylint: disable=missing-module-docstring

testdata=[
'#######',
'#######',
'#######',
'#######',
'#######',
'#######',
'#######']


class Grid:
    def __init__(self,grid):
        self.grid=defaultdict(str)
        for rownum,row in enumerate(grid):
            for colnum, char in enumerate(row):
                self.grid[colnum+rownum*1j]=char
        self.numrows=max([int(i.imag) for i in self.grid.keys()])
        self.numcols=max([int(i.real) for i in self.grid.keys()])
        self.squarecount=0

    def is_square(self,start,size):
        #print(start,size)
        squarecount=0
        for i in range(size):
            #              Top left                    Top right                     bottom left                   bottom right
            if  self.grid[start+i] == '#' and self.grid[start+size+i*1j] == '#' and self.grid[start+size*1j-i*1j] == '#' and self.grid[start+size+size*1j-i] == '#':
                squarecount+=1
        return squarecount

    def check_spot(self,start,part1):
        squarecount=0
        #print('checking:',start,'Found:',squarecount)
        rows_to_end=self.numrows+1-int(start.imag)
        cols_to_end=self.numrows+1-int(start.real)
        tocheck=min(rows_to_end,cols_to_end)
        #print(f'{tocheck=}')
        for i in range(1,tocheck):
            squares=self.is_square(start,i)
            if part1:
                if squares:
                    squarecount+=1
            else:
                squarecount+=squares
                
        return squarecount

    def check_all_spots(self,part1):
        squarecount=0
        for im in range(self.numrows):                                                                    
            for re in range(self.numcols):
                squarecount+=self.check_spot(re+im*1j,part1)
        return squarecount
        
    def __str__(self):
        output=''
        for im in range(self.numrows+1):
            for re in range(self.numcols+1):
                output+=self.grid[re+im*1j]
            output+='\n'
        return output

def part1(inputdata=testdata):
    mygrid=Grid(inputdata)
    return mygrid.check_all_spots(part1=True)

def part2(inputdata=testdata):
    mygrid=Grid(inputdata)
    return mygrid.check_all_spots(part1=False)

def day03_01():
    """Run part 1 of Day 3's code"""
    path = "./input/03.txt"
    print("0301:", part1(file_to_str_array(path)))


def day03_02():
    """Run part 2 of Day 3's code"""
    path = "./input/03.txt"
    print("0302:", part2(file_to_str_array(path)))

if __name__ == "__main__":
    day03_01()
    day03_02()
