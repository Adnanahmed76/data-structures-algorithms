#game for coins and diamonds
def coins_diamonds(coins, diamonds):
    print("welcome to the game of coins and diamonds")
    print("you are a player in this game")
    result=coins*10+diamonds*20
    return result

coins=int(input("enter the number of coins you have: "))
diamonds=int(input("enter the number of diamonds you have: "))
print(coins_diamonds(coins, diamonds))