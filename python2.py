stock_prices = {'company':'EpY','prices':230}
#update
stock_prices['prices']=[190,110]

print(stock_prices)
# get
print(stock_prices['company'])
#del 
del stock_prices['prices']

print(stock_prices)

print(stock_prices.values())

stock_prices.clear()

print(stock_prices)

s = ' A futures contract is a derivative but the future exchange does not call them derivative they call them future'
s=s.lower()
d={}
for i in s.split():
    if i in d:
        d[i]+=1
    else:
        d[i]=1

print(d)