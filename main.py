def cw(a,c,i=0):
    if a == 0:
        return 1
    if a < 0 or i >= len(c):
        return 0
    return(cw(a - c[i],c,i) + cw(a,c,i + 1))
coins = [1,3,4]
amount = 9

print("number of ways can be displayed in:",cw(amount,coins))
