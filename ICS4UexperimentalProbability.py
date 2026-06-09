import random
success = 0
attempts =(random.randint(100, 1000))
for i in range(attempts):
    evennum = [2, 4, 6]
    coin = (random.randint(0, 1))
    dice1 =(random.randint(1, 6))
    dice2 =(random.randint(1, 6))
    dice3 =(random.randint(1, 6))
    if coin == 1:
        if (dice1 % 2) == 0:
            if (dice2 % 2) != 0:
                if dice3 in range(2, 5):
                    success += 1
                    print(str(coin), str(dice1), str(dice2), str(dice3), ' success!', str(success))
successrate= (success/attempts)*100
successrate= round(successrate, 2)
print('it succeeded ' + str(success) + ' out of ' + str(attempts) + ' times. That is a success rate of ' + str(successrate) + '%')