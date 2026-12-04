from lib.filehelper import file_to_str_array
from collections import Counter
# pylint: disable=missing-module-docstring

testdata='''57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76'''


def part1(inputdata=testdata):
    count=Counter(inputdata)
    item_product=1
    for item, cnt in count.most_common(3):
        item_product*=int(item)
    return item_product

def part2(inputdata=testdata):
    count=Counter(inputdata)
    item_product=1
    for item, cnt in count.most_common()[:-3-1:-1]:
        item_product*=int(item)
    return item_product


def day01_01():
    """Run part 1 of Day 01's code"""
    path = "./input/01.txt"
    print("0101:", part1(file_to_str_array(path)))

def day01_02():
    """Run part 2 of Day 01's code"""
    path = "./input/01.txt"
    print("0102:", part2(file_to_str_array(path)))

if __name__ == "__main__":
    day01_01()
    day01_02()
