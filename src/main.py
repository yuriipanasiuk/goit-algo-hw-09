coins = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount):
    result = {}

    for coin in coins:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount -= coin * count

    return result


def find_min_coins(amount):

    dp = [float("inf")] * (amount + 1)
    dp[0] = 0
    prev_coin = [-1] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in coins:
            if i >= coin and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                prev_coin[i] = coin

    result = {}
    current = amount

    while current > 0:
        coin = prev_coin[current]
        result[coin] = result.get(coin, 0) + 1
        current -= coin

    return result


if __name__ == "__main__":

    find_coins = find_coins_greedy(113)
    find_min = find_min_coins(113)

    print("find_coins", find_coins)
    print("find_min", find_min)
