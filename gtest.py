from pytestlib import do

def fmt(t):
    return ' '.join(str(a) for a in t)+'\n'

def solve(t):
    return str(sum(t))

sample0 = [1,2,3]
sample1 = [-1,1]
sample33 = [0]


#samples = [1,2,3]

tests0 = [list(range(i)) for i in range(1,10)]

tests1 = [[i/10 for i in range(10)]]

do()