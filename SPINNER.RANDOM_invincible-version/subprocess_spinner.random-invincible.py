import os
import random
import time

def cls():
    cmd = 'cls' if os.name == 'nt' else 'clear'
    os.system(cmd)


print("\n<< SPINNER.RANDOM INVINCIBLE VERSION >> ")
print("---------------------------------------")
input("\nEnter for setupSpinner ... ")
print("\033[?1049h", end="")



try:
    def enemy_setup():
        cls()
        print("select GAME DIFFICULTY(3)")
        print("\n> easy  =  3\n> mid   =  2\n> hard  =  1\n")

        while True:
            try:
                enemy_diff = int(input("select: "))
                
                if enemy_diff == 3:
                    enemy_list = [
                        "lizard league",
                        "machine head",
                        "elephant",
                        "darkwing II",
                        "multi-paul",
                        "powerplex",
                        "doc seismic",
                        "titan",
                        "master liu"
                    ]
                elif enemy_diff == 2:
                    enemy_list = [
                        "reanimen cyborg army",
                        "the mauler twins",
                        "flaxan army",
                        "sequid army",
                        "lucan",
                        "volcanicca",
                        "viltrumite mark",
                        "sinister mark",
                        "dinosaurus",
                        "anissa"
                    ]
                elif enemy_diff == 1:
                    enemy_list = [
                        "omni man",
                        "thragg",
                        "conquest",
                        "angstrom levy",
                        "battle beast",
                        "emperor argall",
                        "kregg"
                    ]
                else:
                    print("\nenter a valid difficulty...")
                    continue
                break
            except ValueError:
                print("\nenter a valid number, try again ... ")
        return enemy_list, enemy_diff




    def race_spinner(race_list, race_rareness):
        cls()
        print(f"spin RACE/ORIGIN({len(race_list)}):\n")

        input("spin >")
        cls()
        print(f"spin RACE/ORIGIN({len(race_list)}):\n")

        race_combined = list(zip(race_list, race_rareness))
        random.shuffle(race_combined)
        race_list, race_rareness = zip(*race_combined)
        race_list, race_rareness = list(race_list), list(race_rareness)
        race_sel = race_list[-1]
        race_rareness_sel = race_rareness[-1]

        for i in range(len(race_list[:-1])):
            air1 = (20 - len(race_list[i])) * " "
            print(f"- {race_list[i]}" + air1 + str(race_rareness[i]) + "%")
            time.sleep(0.035)
        air2 = (20 - len(race_sel)) * " "
        print(f"+ \033[1m{race_sel}\033[0m" + air2 + str(race_rareness[-1]) + "%", "\n")
        time.sleep(0.1)
        print(f"race selected: \033[1;31m{race_sel}\033[0m")
        input("Enter for powerammountSpinner ... ")
        return race_sel, race_rareness_sel





    def power_looprange_spinner(power_looprange_list):
        cls()
        print(f"spin POWERS SELECTION AMMOUNT(1 - {len(power_looprange_list)}):\n")

        input("spin >")
        cls()
        print(f"spin POWERS SELECTION AMMOUNT(1 - {len(power_looprange_list)}):\n")
        cls()

        random.shuffle(power_looprange_list)
        power_looprange_sel = power_looprange_list[-1]

        for i in power_looprange_list[:-1] * 3:
            print(f"spin POWERS SELECTION AMMOUNT(1 - {len(power_looprange_list)}):\n")
            print(f"> \033[1m{i}\033[0m", flush=True)
            time.sleep(0.05)
            cls()
        print(f"spin POWERS SELECTION AMMOUNT(1 - {len(power_looprange_list)}):\n")
        print(f"+ \033[1m{power_looprange_sel}\033[0m\n")
        time.sleep(0.1)
        if int(power_looprange_sel) == 1:
            print(f"ammount selected: \033[1;31m{power_looprange_sel} power\033[0m")
        elif int(power_looprange_sel) > 1:
            print(f"ammount selected: \033[1;31m{power_looprange_sel} powers\033[0m")
        input("Enter for powerSpinner ... ")
        return power_looprange_sel




    def power_spinner(power_list, power_list_exp, power_loopcounter):
        words = {
            1: "first",
            2: "second",
            3: "third",
            4: "fourth",
            5: "fifth"
        }

        y = words[power_loopcounter]
        cls()
        print(f"spin \033[32m{y}\033[0m POWER/ABILITY({len(power_list)}):\n")
        input("spin >")

        cls()
        print(f"spin \033[32m{y}\033[0m POWER/ABILITY({len(power_list)}):\n")

        power_combined = list(zip(power_list, power_list_exp))
        random.shuffle(power_combined)
        power_list, power_list_exp = zip(*power_combined)
        power_list = list(power_list)
        power_list_exp = list(power_list_exp)
        power_sel = power_list[-1]

        for i in range(len(power_list[:-1])):
            print(f"> {power_list[i]:<20} - \033[3m{power_list_exp[i]}\033[0m")
            time.sleep(0.02)
        print(f"+ \033[1m{power_sel:<20}\033[0m - \033[3m{power_list_exp[-1]}\033[0m")
        time.sleep(0.1)
        
        print(f"\n{y} power selected: \033[1;31m{power_sel}\033[0m")
        input("Enter for nextSpinner ... ")
        return power_sel, power_list, power_list_exp




    def enemy_spinner(enemy_list):
        cls()
        print(f"spin ENEMY/OPPONENT({len(enemy_list)}):\n")

        input("spin >")
        cls()
        print(f"spin ENEMY/OPPONENT({len(enemy_list)}):\n")

        random.shuffle(enemy_list)
        enemy_sel = enemy_list[-1]

        for i in enemy_list[:-1]:
            print(f"- {i}", flush=True)
            time.sleep(0.02)
        print(f"+ \033[1m{enemy_sel}\033[0m\n")
        time.sleep(0.1)
        print(f"enemy selected: \033[1;31m{enemy_sel}\033[0m")

        input("Enter for raceSpinner ... ")
        return enemy_sel





    def final_math(enemy_diff, race_rareness_sel, power_looprange_sel):
        # RACE RARENESS IN float % (race percentage selected)
        if int(race_rareness_sel) > 10:
            rkey = 10
        elif 3 <= int(race_rareness_sel) <= 10:
            rkey = 12
        elif int(race_rareness_sel) < 3:
            rkey = 14

        # POWERS how much superpowers you picked (correct - in intigers)
        if int(power_looprange_sel) == 5:
            pkey = 15
        elif int(power_looprange_sel) == 4:
            pkey = 14
        elif int(power_looprange_sel) == 3:
            pkey = 13
        elif int(power_looprange_sel) == 2:
            pkey = 12
        elif int(power_looprange_sel) == 1:
            pkey = 11

        # ENEMY_DIFF the games difficulty (correct - in intigers)
        # ekey in this instance is imaginative damage or -xp for the positive user
        if enemy_diff == 3:
            ekey = 16
        elif enemy_diff == 2:
            ekey = 20
        elif enemy_diff == 1:
            ekey = 24


        constant = (pkey + rkey) - ekey
        return constant, rkey, pkey, ekey





    def main():
        # ENEMY SETUP / DIFFICULTY SELECT (enemy_setup())
        enemy_list, enemy_diff = enemy_setup()


        # RACE SELECT (powers_spinner())
        race_list = [
            "human", "cyborg", "rognarr", "unopan(advanced)", "martian", "viltrumite(pure)", "magmanite", "demon", "thraxan", 
            "flaxan", "gelderian", "atlantean"
        ]
        race_rareness = [35.5, 13.0, 8.0, 7.5, 6.5, 0.5, 6.0, 5.0, 6.0, 4.0, 3.0, 5.0]
        race_sel, race_rareness_sel = race_spinner(race_list, race_rareness)
        


        # SET LOOP RANGE FOR POWER (power_ammount_spinner())
        power_looprange_list = ["1", "2", "3", "4", "5"]
        power_looprange_sel = power_looprange_spinner(power_looprange_list)
        powers_sel = []
        power_list = [
            "invisibility", "telekinesis", "mind control", "super intelligence", "teleportation", "intangibility",
            "shapeshifting", "reality warping", "time manipulation", "heat vision", "technopathy", "power absorption",
            "x-ray vision", "nothing", "invulnerability", "self healing"
        ]
        power_list_exp = [
            "becoming unseen to the naked eye", "moving or manipulating objects with the mind",
            "controlling the actions and thoughts of others", "cognitive ability far exceeding the best human minds",
            "instantaneously moving from one location to another", "(phasing) passing through solid matter", 
            "morphing into other peoples physical appearance", "altering the laws of physics and reality itself", 
            "the ability to speed up, slow down, stop, or reverse time", "eye-fired heat beams capable of melting objects", 
            "controlling machines and technology with the mind", "syphoning powers from high energy sources", 
            "see through solid objects by emitting radiation from the eyes", "this is a pass, here you get no powers", 
            "immunity to damage", "(healing factor) rapid recovery from injuries"
        ]

        # POWER LOOP (power_spinner())
        for i in range(int(power_looprange_sel)):
            power_loopcounter = i+1
            power_sel, power_list, power_list_exp = power_spinner(power_list, power_list_exp, power_loopcounter)
            powers_sel.append(power_sel)


        # ENEMY SELECT (enemy_spinner())
        enemy_sel = enemy_spinner(enemy_list)


        # MATH (final_math())
        constant, rkey, pkey, ekey = final_math(enemy_diff, race_rareness_sel, power_looprange_sel)

        # PRINT EVERY RETURNED VALUE
        cls()
        print("view SELECTED DATA:")
        print("------------------")
        print("\033[1mplayer:\033[0m")
        print("race:",race_sel)
        print("race value:",rkey)
        print(f"powers({power_looprange_sel}):", end=' ')
        if "nothing" in power_list:
            power_list.remove("nothing")
        print(*powers_sel, sep=", ")
        print("powers value:",pkey)
        print("------------------")
        print("\033[1mopponent:\033[0m")
        print("opponent:",enemy_sel)
        print("opponent value:",ekey)
        print("------------------")
        print("------------------")
        print()
        input("view WINNER >")
        if constant < 0:
            print(f"\033[1;46;30mYou LOSE ({rkey + pkey} : {ekey})\033[0m", end='')
        elif constant == 0:
            print(f"\033[1;46;30mYou are EQUAL ({rkey + pkey} : {ekey})\033[0m", end='')
        elif constant > 0:
            print(f"\033[1;46;30mYou WIN ({rkey + pkey} : {ekey})\033[0m", end='')
        input()


    if __name__ == "__main__":
        main()

finally:
    print("\033[?1049l", end="")