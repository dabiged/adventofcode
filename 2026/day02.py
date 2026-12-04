from lib.filehelper import file_to_str_array, file_to_bald_str_array
from collections import Counter
# pylint: disable=missing-module-docstring

testdata='''vvvvvv'''

class Robot():
    def __init__(self,inputprog):
        self.prog=inputprog
        self.distance=0
        self.position=0
        self.step=0
        self.colours='roygbv'

    def step_one(self,char):
        self.step+=1

        if char == self.colours[self.position]:
            self.distance+=1
            self.position+=1
            if self.position > len(self.colours)-1:
                self.position=0
        while self.colours[self.position]!=char:
            self.position+=1
            self.distance+=1
            if self.position > len(self.colours)-1:
                self.position=0


    def run(self):
        for i in self.prog:
            self.step_one(i)
        return self.distance


def part1(inputdata=testdata):
    myRobot=Robot(inputdata)
    return myRobot.run()

def part2(inputdata=testdata):
    # we need to sort the input by the following:
    # all the r's, then all the v's, then b's, then g's then y's then o's
    newprog=''
    proginstr=Counter(list(inputdata[0]))
    for instr in ['r','v','b','g','y','o']:
        newprog+=instr*proginstr[instr]
    myRobot=Robot(newprog)
    return myRobot.run()


def day01_01():
    """Run part 1 of Day 01's code"""
    path = "./input/02.txt"
    print("0201:", part1("".join(file_to_str_array(path))))

def day01_02():
    """Run part 2 of Day 01's code"""
    path = "./input/02.txt"
    print("0202:", part2(file_to_str_array(path)))

if __name__ == "__main__":
    day01_01()
    day01_02()
