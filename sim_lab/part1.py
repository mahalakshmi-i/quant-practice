import random

random.seed(9)

#Task1
def coin_toss (n):

    heads = 0

    for i in range(0, n, 1):
        x = random.randint(0, 1)

        if x == 0:
            heads += 1

    prop = heads/n

    return prop

#Task2


def biased_coin(n, p):
    heads = 0
    for i in range(0, n, 1):
        x = random.random()
        
        if x < p:
            heads += 1
    
        
    prop = heads/n
    
        
    return prop



#Task3

def dice():

    n = 100000

    trueprob = [1/36, 1/18, 1/12, 1/9, 5/36, 1/6, 5/36, 1/9, 1/12, 1/18, 1/36]
    simcount = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

    for i in range(n):
        x = random.randint(1, 6)
        y = random.randint(1, 6)

        simcount[x + y - 2] += 1

    print("sum simprop trueprob diff")

    for i in range (0, 11):
        print((i+2), round(simcount[i]/n,4), round(trueprob[i], 4), round(abs(trueprob[i] - simcount[i]/n), 4))


dice()

