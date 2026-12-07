from colorama import Fore, Back, Style, init


def CLEARSCREEN():
    print("\033[H\033[J", end="")

print(Fore.LIGHTYELLOW_EX + 'Welcome to the grind.')
input()
CLEARSCREEN()
HORSE = 'Horse'
Fusions = 0
Effective_Attacks = 0
Traps = 0
Magic = 0
Equips = 0
Life_Loss = 0

while True:
    if Fusions >= 15:
        print(Fore.LIGHTGREEN_EX + "Fusions =", Fusions)
    else:
        print(Fore.LIGHTRED_EX + 'Fusions =', Fusions)
    if Effective_Attacks >= 4:
        print(Fore.LIGHTGREEN_EX + "Effective Attacks =", Effective_Attacks)
    else:
        print(Fore.LIGHTRED_EX + 'Effective Attacks =', Effective_Attacks)
    if Traps >= 1:
        print(Fore.LIGHTGREEN_EX + "Traps =", Traps)
    else:
        print(Fore.LIGHTRED_EX + 'Traps =', Traps)
    if Magic >= 1:
        print(Fore.LIGHTGREEN_EX + "Magic =", Magic)
    else:
        print(Fore.LIGHTRED_EX + 'Magic =', Magic)
    if Equips >= 1:
        print(Fore.LIGHTGREEN_EX + "Equips =", Equips)
    else:
        print(Fore.LIGHTRED_EX + 'Equips =', Equips)
    if Life_Loss >= 1000:
        print(Fore.LIGHTGREEN_EX + "Life_loss =", Life_Loss)
    else:
        print(Fore.LIGHTRED_EX + 'Life_loss =', Life_Loss)
    if Fusions >= 15 and Effective_Attacks >= 4 and Traps >= 1 and Magic >= 1 and Equips >= 1 and Life_Loss >= 1000:
        HORSE = 'reset'
        input("You're in go-mode. Press enter to reset.")
        CLEARSCREEN()

    if HORSE != 'reset':
        coke = input(Fore.LIGHTWHITE_EX + '\n\nFuse: f\nEffective Attack: ea\nTrap: t\nMagic: m\nEquip: e\nLife Loss (1000): l\n').lower()
        if coke == 'f':
            Fusions += 1
            CLEARSCREEN()
        elif coke == 'ea':
            Effective_Attacks += 1
            CLEARSCREEN()
        elif coke == 't':
            Traps += 1
            CLEARSCREEN()
        elif coke == 'm':
            Magic += 1
            CLEARSCREEN()
        elif coke == 'e':
            Equips += 1
            CLEARSCREEN()
        elif coke == 'l':
            Life_Loss += 1000
            CLEARSCREEN()
        else:
            print("What???")
            input('press enter to continue.')
            CLEARSCREEN()

    else:
        ##SET ALL COUNTERS TO 0 and HORSE TO HORSE
        Fusions = 0
        Effective_Attacks = 0
        Traps = 0
        Magic = 0
        Equips = 0
        Life_Loss = 0
        HORSE = 'Horse'