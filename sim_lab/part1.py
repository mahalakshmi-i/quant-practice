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

#Task4

def six():
    n = 100000
    total = 0

    for i in range (n):
        count = 0
        while True:
            x = random.randint(1, 6)

            count += 1

            if x == 6:
                break

        total += count

    return (total/n)

print(six())


#Task5

def real(d, t):
    return 1 - ((6 ** d - 1)/6**d) ** t

def sim(d, t):

    n = 100000

    wins = 0

    for i in range (n):
        for j in range (t):
            count = 0
            for k in range (d):
                if random.randint(1, 6) == 6:
                    count += 1
            if count == d:
                wins += 1
                break
        
    return wins/n          

    
def demere():
    a_real = real(1, 4)
    a_sim = sim(1, 4)
    b_real = real(2, 24)
    b_sim = sim(2, 24)

    winner = None

    if a_real > b_real:
        winner ="Game A"
    else:
        winner = "Game B"


    print("-----Game A-----")
    print("Exact: " + str(round(a_real, 4)))
    print("Sim: " + str(round(a_sim, 4)))
    print("Diff: " + str(round(abs(a_real - a_sim),4)))

    print("-----Game B-----")
    print("Exact: " + str(round(b_real, 4)))
    print("Sim: " + str(round(b_sim, 4)))
    print("Diff: " + str(round(abs(b_real - b_sim),4)))

    print("----------")
    print("Most likely to win: " + winner)







