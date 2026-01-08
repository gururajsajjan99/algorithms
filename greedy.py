# Coins available (sorted in descending order for greedy)
coins = [50, 20, 10, 5, 2, 1]

# Amount to change
amount = int(input("Enter the amount: "))

count = 0
used_coins = []

for coin in coins:
    if amount >= coin:
        num = amount // coin          # number of coins of this type
        count += num
        amount -= num * coin
        used_coins.append((coin, num))

print("Minimum number of coins needed:", count)
print("Coins used:")
for coin, num in used_coins:
    print(f"{num} coin(s) of {coin}")
