import colorama
import random
import time

colorama.init(autoreset=True)
BLUE=colorama.Fore.BLUE
GREEN=colorama.Fore.GREEN
RED=colorama.Fore.RED
YELLOW=colorama.Fore.YELLOW
CYAN=colorama.Fore.CYAN

name = input(f"{YELLOW}Введіть гравця: {BLUE}\n")
time.sleep(1)

sword = [30, "меч", 400]
katana = [20, "катана", 500]
mace = [50, "булава", 3000]
axe = [60, "сокира", 5000]
halebard = [66, "алебарда", 10000]
falchion = [45, "Фальшіон" , 1500]
spear = [70, "спис", 16000]
kings_blade = [120, "Королівський Клинок", 20000]

swordm = [30, "меч", 400]
katanam = [20, "катана", 500]
macem = [50, "булава", 3000]
axem = [60, "сокира", 5000]
halebardm = [66, "алебарда", 10000]
falchionm = [45, "Фальшіон" , 1500]
spearm = [70, "спис", 16000]
kings_bladem = [120, "Королівський Клинок", 20000]

c = 1.5
v = 0.5
cv = [1.5, 1.1]


mv = 0.5
mc = 1.5

fire_m = [50, "магія вогня", 2000]
ice_m = [40, "крижана магія", 700]
earth_m = [45, "земна магія", 800]
telekinesis = [80, "телекінез", 12000]
dark_m = [120, "темна магія", 17000]

fire_mm = [50, "магія вогня", 2000]
ice_mm = [40, "крижана магія", 700]
earth_mm = [45, "земна магія", 800]
telekinesism = [80, "телекінез", 12000]
dark_mm = [120, "темна магія", 17000]

weapon_resis = 0.4
magic_resis = 0.3

attack_first = 2

weapons = [sword, katana, mace, axe, halebard, falchion, spear, kings_blade]
weaponsm = [swordm, katanam, macem, axem, halebardm, falchionm, spearm, kings_bladem]
resistance = [magic_resis, weapon_resis]
magic = [fire_m, ice_m, earth_m, telekinesis, dark_m]
magicb = [fire_mm, ice_mm, earth_mm, telekinesism, dark_mm]
buffs = [v, c, cv]
magic_buffs = [mc, mv]

first_weapons = [sword, katana]
first_magic = [earth_m, ice_m]

player_skill = int(input(f"{YELLOW}Ви будете магом?(1) чи лицарем?(2) {BLUE}\n"))
while player_skill not in [1, 2]:
    print(f"{RED}Ви ввели невірно, Уведіть ще раз.\n")
    player_skill = int(input(f"{YELLOW}Ви будете магом?(1) чи лицарем?(2) {BLUE}\n"))


if player_skill == 2:
    time.sleep(1)
    player_weapon = int(input(f"{YELLOW}Яку зброю ви обираєте меч(1) або катану(2): {BLUE}\n"))
    while player_weapon not in [1, 2]:
        print(f"{RED}Ви ввели невірно, Уведіть ще раз.\n")
        player_weapon = int(input(f"{YELLOW}Яку зброю ви обираєте меч(1) або катану(2): {BLUE}\n"))
    player_weapon -= 1
    time.sleep(1)
    player_buff = int(input(f"{YELLOW}Яке покращення ви обираєте? (вампиризм(1) або критичний удар(2)) {BLUE}\n"))
    while player_buff not in [1, 2]:
        print(f"{RED}Ви ввели невірно, Уведіть ще раз.\n")
        player_buff = int(input(f"{YELLOW}Яке покращення ви обираєте? (вампиризм(1) або критичний удар(2)) {BLUE}\n"))
    player_buff -= 1
    player = [first_weapons[player_weapon], buffs[player_buff], 200, 0]
elif player_skill == 1:
    time.sleep(1)
    player_magic = int(input(f"{YELLOW}Яку магію оберете? (земна магія(1)/крижана магія(2)) {BLUE}\n"))
    while player_magic not in [1, 2]:
        print(f"{RED}Ви ввели невірно, Уведіть ще раз.\n")
        player_magic = int(input(f"{YELLOW}Яку магію оберете? (земна магія(1)/крижана магія(2)) {BLUE}\n"))
    player_magic -= 1
    time.sleep(1)
    player_buffm = int(input(f"{YELLOW}Яке покращення ви обираєте? (магічний вампиризм(1) або покращення магії(2)) {BLUE}\n"))
    while player_buffm not in [1, 2]:
        print(f"{RED}Ви ввели невірно, Уведіть ще раз.\n")
        player_buffm = int(input(f"{YELLOW}Яке покращення ви обираєте? (магічний вампиризм(1) або покращення магії(2)) {BLUE}\n"))
    player_buffm -= 1
    player = [first_magic[player_magic], magic_buffs[player_buffm], 200, 0]
    #print(player)

kills = []
tasks_choise =[]
kill = 0

while player[2] > 0:

    pirate_ghost = [swordm[0], weapon_resis, f"{CYAN}Привид пирата, живе на покинутому кораблі. Охороняє свій корабель від усіх хто забираєтсья на нього.", 500, 120, "привид пирата", 1]
    stone_titan = [45, weapon_resis, f"{CYAN}Живе на горі, Агресивний до усіх.", 800, 135, "кам'яний титан", 2]
    forest_spirit = [earth_mm[0], magic_resis, f"{CYAN}Живе у лісі. Охотиться в ночі, володіє магією землі та має опір до магії", 1200, 150, "лісний дух", 3]
    vampire = [30, magic_resis, f"{CYAN}Вампир вбиває усіх хто завітає до його замку", 1500 , 160, "вампир", 4]
    blodied_warrior = [axem[0]*c, weapon_resis, f"{CYAN}Колишній воїн, що збожеволів на полі бою. Озброєний величезною дворучною сокирою.",3000, 200, "кривавий воїн", 5]
    gladiator = [macem[0]*c, weapon_resis, f"{CYAN}Колишній гладіатор, що використовує дві великі бойові булави.",6000, 300, "гладіатор", 6]
    renegade_king = [halebardm[0]*c, weapon_resis, f"{CYAN}Колишній правитель, що зрадив своє королівство.", 8000, 340, "король відступник", 7 ]
    winter_god = [ice_mm[0]*c, magic_resis, f"{CYAN}Створює арктичні бурі, здатний перетворювати арени на величезні снігові пустелі.",10000, 400, "бог зими", 8]
    phenix = [fire_mm[0]*c, magic_resis, f"{CYAN}Гігантський палаючий птах, що ширяє над ареною.", 14000, 600, "фенікс", 9]
    earth_mage = [earth_mm[0]*c, magic_resis, f"{CYAN}Маг, що керує велетенськими кам'яними плитами.", 16000, 700, "земний маг", 10]
    oracle = [telekinesism[0]*c, magic_resis, f"{CYAN}Здатен бачити майбутнє, найсильніше створіння у всьому всесвіті.", 40000, 2000, "оракал", 11]

    bosses = [pirate_ghost, stone_titan, forest_spirit, vampire, blodied_warrior, gladiator, renegade_king, winter_god, phenix, earth_mage, oracle]
    time.sleep(1)
    print(f" {YELLOW}(1){pirate_ghost[5]} {GREEN}{pirate_ghost[3]}$\n {YELLOW}(2)кам'яний титан {GREEN}{stone_titan[3]}$\n {YELLOW}(3)лісний дух {GREEN}{forest_spirit[3]}$\n {YELLOW}(4)вампир {GREEN}{vampire[3]}$\n {YELLOW}(5)кривавий воїн {GREEN}{blodied_warrior[3]}$\n {YELLOW}(6)гладіатор {GREEN}{gladiator[3]}$\n {YELLOW}(7)король відступник {GREEN}{renegade_king[3]}$\n {YELLOW}(8)бог зими {GREEN}{winter_god[3]}$\n {YELLOW}(9)фенікс {GREEN}{phenix[3]}$\n {YELLOW}(10)земний маг {GREEN}{earth_mage[3]}$\n {YELLOW}(11)оракал {GREEN}{oracle[3]}$\n")
    time.sleep(1)
    task = int(input(f"{YELLOW}Якого боса оберете? {BLUE}\n"))
    while task not in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]:
        print(f"{RED}Нема такого босса, Уведіть ще раз.\n")
        task = int(input(f"{YELLOW}Якого боса оберете? {BLUE}\n"))
    task -= 1
    kill = bosses[task][6]
    if kill in tasks_choise:
        print(f"{YELLOW}Ви вже вбивали цього босса")
        #print(tasks_choise)
        #print(kill)
        time.sleep(1)
    elif kill not in tasks_choise:
        tasks_choise.append(bosses[task][6])
        while player[2] > 0 and bosses[task][4] > 0:
            if player[2] > 0:
                if attack_first == 2:
                    player[2] -= bosses[task][0]
                    time.sleep(1)
                    print(f'{BLUE}{bosses[task][5]} {YELLOW}атакував {BLUE}{name}{YELLOW},тепер у {BLUE}{name} {GREEN}{player[2]} {YELLOW}здоров`я, також у {BLUE}{bosses[task][5]} {GREEN}{bosses[task][4]} {YELLOW}здоров`я\n')
            elif player[2] <= [0]:
                time.sleep(1)
                print(f"{RED}Ви померли у битві з {bosses[task][5]}")
                break
            elif bosses[task][4] <= 0:
                time.sleep(1)
                print(f"{GREEN}{name} переміг {bosses[task][5]}!")  
                break        
            if bosses[task][4] > 0:
                if attack_first == 2:
                    if player[0] != fire_m:
                        if player[1] == v or mv:
                            player[2] += player[0][0] * v
                            bosses[task][4] -= player[0][0]
                            time.sleep(1)
                            print(f'{BLUE}{name} {YELLOW}атакував {BLUE}{bosses[task][5]}{YELLOW},тепер у {BLUE}{bosses[task][5]} {GREEN}{bosses[task][4]} {YELLOW}здоров`я, також у {BLUE}{name} {GREEN}{player[2]} {YELLOW}здоров`я\n')
                        elif player[1] == c or mc:
                            crit_chanse = random.randint(1, 2)
                            if crit_chanse == 1:
                                bosses[task][4] -= player[0][0] * c
                                time.sleep(1)
                                print(f'{BLUE}{name} {YELLOW}атакував {BLUE}{bosses[task][5]}{YELLOW},тепер у {BLUE}{bosses[task][5]} {GREEN}{bosses[task][4]} {YELLOW}здоров`я, також у {BLUE}{name} {GREEN}{player[2]} {YELLOW}здоров`я\n')
                            else:
                                bosses[task][4] -= player[0][0]
                                time.sleep(1)
                                print(f'{BLUE}{name} {YELLOW}атакував {BLUE}{bosses[task][5]}{YELLOW},тепер у {BLUE}{bosses[task][5]} {GREEN}{bosses[task][4]} {YELLOW}здоров`я, також у {BLUE}{name} {GREEN}{player[2]} {YELLOW}здоров`я\n')
                        elif player[1] == cv:
                            if crit_chanse == 1:
                                player[2] += player[0][0] * player[1][1]
                                bosses[task][4] -= player[0][0] * c
                                time.sleep(1)
                                print(f'{BLUE}{name} {YELLOW}атакував {BLUE}{bosses[task][5]}{YELLOW},тепер у {BLUE}{bosses[task][5]} {GREEN}{bosses[task][4]} {YELLOW}здоров`я, також у {BLUE}{name} {GREEN}{player[2]} {YELLOW}здоров`я\n')
                            elif crit_chanse == 2:
                                player[2] += player[0][0] * player[1][1]
                                bosses[task][4] -= player[0][0]
                                time.sleep(1)
                                print(f'{BLUE}{name} {YELLOW}атакував {BLUE}{bosses[task][5]}{YELLOW},тепер у {BLUE}{bosses[task][5]} {GREEN}{bosses[task][4]} {YELLOW}здоров`я, також у {BLUE}{name} {GREEN}{player[2]} {YELLOW}здоров`я\n')
                    elif player[0] == fire_m:
                        if player[1] == v or mv:
                            player[2] += player[0][0] * v
                            bosses[task][4] -= player[0][0]
                            time.sleep(1)
                            print(f'{BLUE}{name} {YELLOW}атакував {BLUE}{bosses[task][5]}{YELLOW},тепер у {BLUE}{bosses[task][5]} {GREEN}{bosses[task][4]} {YELLOW}здоров`я, також у {BLUE}{name} {GREEN}{player[2]} {YELLOW}здоров`я\n')
                            fire_dammage = 0
                            time.sleep(1)
                            print(f"{RED}Ворог горить!")
                            while fire_dammage != 6:
                                #if bosses[task][4] <= 0:
                                #    break
                                bosses[task][4] -= bosses[task][4] * 0.15
                                bosses[task][4] = int(bosses[task][4])
                                time.sleep(1)
                                print(f'{BLUE}{name} {YELLOW}атакував {BLUE}{bosses[task][5]}{YELLOW},тепер у {BLUE}{bosses[task][5]} {GREEN}{bosses[task][4]} {YELLOW}здоров`я, також у {BLUE}{name} {GREEN}{player[2]} {YELLOW}здоров`я\n')
                                fire_dammage += 1
                        elif player[1] == c or mc:
                            crit_chanse = random.randint(1, 2)
                            if crit_chanse == 1:
                                bosses[task][4] -= player[0][0] * c
                                time.sleep(1)
                                print(f'{BLUE}{name} {YELLOW}атакував {BLUE}{bosses[task][5]}{YELLOW},тепер у {BLUE}{bosses[task][5]} {GREEN}{bosses[task][4]} {YELLOW}здоров`я, також у {BLUE}{name} {GREEN}{player[2]} {YELLOW}здоров`я\n')
                                time.sleep(1)
                                print(f"{RED}Ворог горить!")
                                while fire_dammage != 6:
                                    bosses[task][4] -= bosses[task][4] * 0.15 * c
                                    bosses[task][4] = int(bosses[task][4])
                                    time.sleep(1)
                                    print(f'{BLUE}{name} {YELLOW}атакував {BLUE}{bosses[task][5]}{YELLOW},тепер у {BLUE}{bosses[task][5]} {GREEN}{bosses[task][4]} {YELLOW}здоров`я, також у {BLUE}{name} {GREEN}{player[2]} {YELLOW}здоров`я\n')
                                    fire_dammage += 1
                            else:
                                bosses[task][4] -= player[0][0]
                                time.sleep(1)
                                print(f'{BLUE}{name} {YELLOW}атакував {BLUE}{bosses[task][5]}{YELLOW},тепер у {BLUE}{bosses[task][5]} {GREEN}{bosses[task][4]} {YELLOW}здоров`я, також у {BLUE}{name} {GREEN}{player[2]} {YELLOW}здоров`я\n')
                                time.sleep(1)
                                print(f"{RED}Ворог горить!")
                                while fire_dammage != 6:
                                    bosses[task][4] -= bosses[task][4] * 0.15
                                    bosses[task][4] = int(bosses[task][4])
                                    time.sleep(1)
                                    print(f'{BLUE}{name} {YELLOW}атакував {BLUE}{bosses[task][5]}{YELLOW},тепер у {BLUE}{bosses[task][5]} {GREEN}{bosses[task][4]} {YELLOW}здоров`я, також у {BLUE}{name} {GREEN}{player[2]} {YELLOW}здоров`я\n')
                                    fire_dammage += 1
                        elif player[1] == cv:
                            if crit_chanse == 1:
                                player[2] += player[0][0] * player[1][1]
                                bosses[task][4] -= player[0][0] * c
                                time.sleep(1)
                                print(f'{BLUE}{name} {YELLOW}атакував {BLUE}{bosses[task][5]}{YELLOW},тепер у {BLUE}{bosses[task][5]} {GREEN}{bosses[task][4]} {YELLOW}здоров`я, також у {BLUE}{name} {GREEN}{player[2]} {YELLOW}здоров`я\n')
                                time.sleep(1)
                                print(f"{RED}Ворог горить!")
                                while fire_dammage != 6:
                                    bosses[task][4] -= bosses[task][4] * 0.15
                                    bosses[task][4] = int(bosses[task][4])
                                    time.sleep(1)
                                    print(f'{BLUE}{name} {YELLOW}атакував {BLUE}{bosses[task][5]}{YELLOW},тепер у {BLUE}{bosses[task][5]} {GREEN}{bosses[task][4]} {YELLOW}здоров`я, також у {BLUE}{name} {GREEN}{player[2]} {YELLOW}здоров`я\n')
                                    fire_dammage += 1
                            elif crit_chanse == 2:
                                player[2] += player[0][0] * player[1][1]
                                bosses[task][4] -= player[0][0]
                                time.sleep(1)
                                print(f'{BLUE}{name} {YELLOW}атакував {BLUE}{bosses[task][5]}{YELLOW},тепер у {BLUE}{bosses[task][5]} {GREEN}{bosses[task][4]} {YELLOW}здоров`я, також у {BLUE}{name} {GREEN}{player[2]} {YELLOW}здоров`я\n')
                                time.sleep(1)
                                print(f"{RED}Ворог горить!")
                            while fire_dammage != 6:
                                bosses[task][4] -= bosses[task][4] * 0.15
                                bosses[task][4] = int(bosses[task][4])
                                time.sleep(1)
                                print(f'{BLUE}{name} {YELLOW}атакував {BLUE}{bosses[task][5]}{YELLOW},тепер у {BLUE}{bosses[task][5]} {GREEN}{bosses[task][4]} {YELLOW}здоров`я, також у {BLUE}{name} {GREEN}{player[2]} {YELLOW}здоров`я\n')
                                fire_dammage += 1
            if player[2] <= 0:
                time.sleep(1)
                print(f"{RED}Ви померли у битві з {bosses[task][5]}\n")
                #break
            elif bosses[task][4] <= 0:
                time.sleep(1)
                print(f"{GREEN}{name} переміг {bosses[task][5]}!\n")  
                break
        if oracle[4] <= 0:
            time.sleep(1)
            print(f"{YELLOW}Ви перемогли головного боса.{GREEN}{name} пройшов гру!")
            break
        if bosses[task][4] <= 0:
            player[3] += bosses[task][3]
            player[0][0] += 7
            weapons[0][0] += 7
            weapons[1][0] += 7
            weapons[2][0] += 7
            weapons[3][0] += 7
            weapons[4][0] += 7
            weapons[5][0] += 7
            weapons[6][0] += 7
            weapons[7][0] += 7
            magic[0][0] += 7
            magic[1][0] += 7
            magic[2][0] += 7
            magic[3][0] += 7
            magic[4][0] += 7
            if player[2] > 100 and player[2] < 200:
                player[2] += 100
            elif player[2] < 100:
                player[2] = 200
            elif player[2] > 400:
                player[2] = 350
            time.sleep(1)
            print(f"{GREEN}Вітаю ви подалали {bosses[task][5]}")
            if player_skill == 2:
                time.sleep(1)
                town_choise = int(input(f"{YELLOW}Що оберете? Піти далі(1), купити нову зброю(2), або отримати ще одне покращення?(3) {BLUE}"))
                while town_choise != 8:
                    if town_choise == 2:
                        time.sleep(1)
                        print(f"""{YELLOW}Гарне рішення ось уся моя зброю:\n (1){CYAN}{weapons[0][1]}{RED} {weapons[0][0]} шкоди{GREEN} {weapons[0][2]}$ \n
 {YELLOW}(2){CYAN}{weapons[1][1]}{RED} {weapons[1][0]} шкоди{GREEN} {weapons[1][2]}$ \n
 {YELLOW}(3){CYAN}{weapons[2][1]}{RED} {weapons[2][0]} шкоди{GREEN} {weapons[2][2]}$ \n
 {YELLOW}(4){CYAN}{weapons[3][1]}{RED} {weapons[3][0]} шкоди{GREEN} {weapons[3][2]}$ \n
 {YELLOW}(5){CYAN}{weapons[4][1]}{RED} {weapons[4][0]} шкоди{GREEN} {weapons[4][2]}$ \n
 {YELLOW}(6){CYAN}{weapons[5][1]}{RED} {weapons[5][0]} шкоди{GREEN} {weapons[5][2]}$ \n
 {YELLOW}(7){CYAN}{weapons[6][1]}{RED} {weapons[6][0]} шкоди{GREEN} {weapons[6][2]}$ \n
 {YELLOW}(8){CYAN}{weapons[7][1]}{RED} {weapons[7][0]} шкоди{GREEN} {weapons[7][2]}$ \n""")
                        time.sleep(1)
                        buy = int(input(f"{YELLOW}Що оберете? Ваш баланс = {player[3]}$ (якщо нічого не хочете купувати увведіть 9.) {BLUE}"))
                        buy -= 1
                        if buy > -1 and buy < 8:
                            chosen_weapon = weapons[buy]
                            if chosen_weapon[2] <= player[3]:
                                player[3] -= chosen_weapon[2]
                                player[0] = chosen_weapon
                                time.sleep(1)
                                print(f"{YELLOW}Добре тепер ваша зброя це {chosen_weapon[1]} ваш баланс = {GREEN}{player[3]}")
                                break
                            else:
                                time.sleep(1)
                                print(f"{RED}Нажаль у вас не вистачає грошей")
                                time.sleep(1)
                                town_choise = int(input(f"{YELLOW}Що оберете? Піти далі(1), купити нову зброю(2), або отримати ще одне покращення?(3) {BLUE}"))
                        elif buy == 8:
                            time.sleep(1)
                            print("Добре, оберіть інше.")
                            time.sleep(1)
                            town_choise = int(input(f"{YELLOW}Що оберете? Піти далі(1), купити нову зброю(2), або отримати ще одне покращення?(3) {BLUE}"))
                        else:
                            time.sleep(1)
                            print(f"{RED}Ви не правильно написали.")
                            time.sleep(1)
                            town_choise = int(input(f"{YELLOW}Що оберете? Піти далі(1), купити нову зброю(2), або отримати ще одне покращення?(3) {BLUE}"))
                    elif town_choise == 3:
                        if player[1] == v:
                            time.sleep(1)
                            print(f"""{YELLOW}Гарне рішення, Ваш баланс = {player[3]}$""")
                            time.sleep(1)
                            improvement = int(input(f"{YELLOW}Купити критичний удар 2500$(1) або обрати інше(2). {BLUE}"))
                            if improvement == 1:
                                if player[3] >= 2500:
                                    player[3] -= 2500
                                    player[1] == cv
                                    time.sleep(1)
                                    print(f"{YELLOW}Тепер у вас є критична атака і вампиризм.")
                                    time.sleep(1)
                                    town_choise = int(input(f"{YELLOW}Що оберете? Піти далі(1), купити нову зброю(2), або отримати ще одне покращення?(3) {BLUE}"))
                                else:
                                    time.sleep(1)
                                    print(f"{RED}У вас не вистачає грошей")
                                    time.sleep(1)
                                    town_choise = int(input(f"{YELLOW}Що оберете? Піти далі(1), купити нову зброю(2), або отримати ще одне покращення?(3) {BLUE}"))
                            elif improvement == 2:
                                time.sleep(1)
                                town_choise = int(input(f"{YELLOW}Що оберете? Піти далі(1), купити нову зброю(2), або отримати ще одне покращення?(3) {BLUE}"))
                            else:
                                time.sleep(1)
                                print(f"{RED}Ви неправильно ввели.")
                                time.sleep(1)
                                town_choise = int(input(f"{YELLOW}Що оберете? Піти далі(1), купити нову зброю(2), або отримати ще одне покращення?(3) {BLUE}"))
                        elif player[1] == c:
                            time.sleep(1)
                            print(f"""{YELLOW}Гарне рішення, Ваш баланс = {player[3]}$""")
                            time.sleep(1)
                            improvement = int(input(f"{YELLOW}Купити вампиризм(2500)(1) або обрати інше(2). {BLUE}"))
                            if improvement == 1:
                                if player[3] >= 2500:
                                    player[3] -= 2500
                                    player[1] == cv
                                    time.sleep(1)
                                    print(f"{YELLOW}Тепер у вас є критична атака і вампиризм. ")
                                    time.sleep(1)
                                    town_choise = int(input(f"{YELLOW}Що оберете? Піти далі(1), купити нову зброю(2), або отримати ще одне покращення?(3) {BLUE}"))
                                else:
                                    time.sleep(1)
                                    print(f"{RED}У вас не вистачає грошей")
                                    time.sleep(1)
                                    town_choise = int(input(f"{YELLOW}Що оберете? Піти далі(1), купити нову зброю(2), або отримати ще одне покращення?(3) {BLUE}"))
                            elif improvement == 2:
                                time.sleep(1)
                                town_choise = int(input(f"{YELLOW}Що оберете? Піти далі(1), купити нову зброю(2), або отримати ще одне покращення?(3) {BLUE}"))
                            else:
                                time.sleep(1)
                                print(f"{RED}Ви неправильно ввели.")
                                time.sleep(1)
                                town_choise = int(input(f"{YELLOW}Що оберете? Піти далі(1), купити нову зброю(2), або отримати ще одне покращення?(3) {BLUE}"))
                        elif player[1] == cv:
                            time.sleep(1)
                            print(f"{YELLOW}Ви вже придбали це покращення.")
                            time.sleep(1)
                            town_choise = int(input(f"{YELLOW}Що оберете? Піти далі(1), купити нову зброю(2), або отримати ще одне покращення?(3) {BLUE}"))
                    elif town_choise == 1:
                        time.sleep(1)
                        print(f"{YELLOW}Добре обирайте наступного босса.")
                        time.sleep(1)
                        bosses.pop(task)
                        kill = bosses.pop(task)
                        break
            elif player_skill == 1:
                time.sleep(1)
                town_choise = int(input(f"{YELLOW}Що оберете? Піти далі(1), купити нову магію(2), або отримати ще одне покращення?(3) {BLUE}"))
                while town_choise != 8:
                    if town_choise == 2:
                        time.sleep(1)
                        print(f"""{YELLOW}Гарне рішення ось усі мої книги по магії:\n (1){CYAN}{magic[0][1]}{RED} {magic[0][0]} шкоди{GREEN} {magic[0][2]}$ \n
 {YELLOW}(2){CYAN}{magic[1][1]}{RED} {magic[1][0]} шкоди{GREEN} {magic[1][2]}$ \n
 {YELLOW}(3){CYAN}{magic[2][1]}{RED} {magic[2][0]} шкоди{GREEN} {magic[2][2]}$ \n
 {YELLOW}(4){CYAN}{magic[3][1]}{RED} {magic[3][0]} шкоди{GREEN} {magic[3][2]}$ \n
 {YELLOW}(5){CYAN}{magic[4][1]}{RED} {magic[4][0]} шкоди{GREEN} {magic[4][2]}$ \n
 """)
                        time.sleep(1)
                        buy = int(input(f"{YELLOW}Що оберете? Ваш баланс = {player[3]}$ (якщо нічого не хочете купувати увведіть 9.) {BLUE}"))
                        buy -= 1
                        if buy > -1 and buy < 5:
                            chosen_magic = magic[buy]
                            if chosen_magic[2] <= player[3]:
                                player[3] -= chosen_magic[2]
                                player[0] = chosen_magic
                                time.sleep(1)
                                print(f"{YELLOW}Добре тепер ваша магія це {chosen_magic[1]} ваш баланс = {GREEN}{player[3]}")
                                break
                            else:
                                time.sleep(1)
                                print(f"{RED}Нажаль у вас не вистачає грошей на {magic[buy][1]}")
                                time.sleep(1)
                                town_choise = int(input(f"{YELLOW}Що оберете? Піти далі(1), купити нову магію(2), або отримати ще одне покращення?(3) {BLUE}"))
                        elif buy == 8:
                            time.sleep(1)
                            print("Добре, оберіть інше.")
                            time.sleep(1)
                            town_choise = int(input(f"{YELLOW}Що оберете? Піти далі(1), купити нову магію(2), або отримати ще одне покращення?(3) {BLUE}"))
                        else:
                            time.sleep(1)
                            print(f"{RED}Ви не правильно написали.")
                            time.sleep(1)
                            town_choise = int(input(f"{YELLOW}Що оберете? Піти далі(1), купити нову магію(2), або отримати ще одне покращення?(3) {BLUE}"))
                    elif town_choise == 3:
                        if player[1] == mv:
                            time.sleep(1)
                            print(f"""{YELLOW}Гарне рішення, Ваш баланс = {player[3]}$""")
                            time.sleep(1)
                            improvement = int(input(f"{YELLOW}Купити магичний критичний удар 500$(1) або обрати інше(2). {BLUE}"))
                            if improvement == 1:
                                if player[3] >= 500:
                                    player[3] -= 500
                                    player[1] == cv
                                    time.sleep(1)
                                    print(f"{YELLOW}Тепер у вас є магична критична атака і магичний вампиризм.")
                                    time.sleep(1)
                                    town_choise = int(input(f"{YELLOW}Що оберете? Піти далі(1), купити нову зброю(2), або отримати ще одне покращення?(3) {BLUE}"))
                                else:
                                    time.sleep(1)
                                    print(f"{RED}У вас не вистачає грошей")
                                    time.sleep(1)
                                    town_choise = int(input(f"{YELLOW}Що оберете? Піти далі(1), купити нову зброю(2), або отримати ще одне покращення?(3) {BLUE}"))
                            elif improvement == 2:
                                time.sleep(1)
                                town_choise = int(input(f"{YELLOW}Що оберете? Піти далі(1), купити нову зброю(2), або отримати ще одне покращення?(3) {BLUE}"))
                            else:
                                time.sleep(1)
                                print(f"{RED}Ви неправильно ввели.")
                                time.sleep(1)
                                town_choise = int(input(f"{YELLOW}Що оберете? Піти далі(1), купити нову зброю(2), або отримати ще одне покращення?(3) {BLUE}"))
                        elif player[1] == mc:
                            time.sleep(1)
                            print(f"""{YELLOW}Гарне рішення, Ваш баланс = {player[3]}$""")
                            time.sleep(1)
                            improvement = int(input(f"{YELLOW}Купити магичний супер удар 500$(1) або обрати інше(2). {BLUE}"))
                            if improvement == 1:
                                if player[3] >= 500:
                                    player[3] -= 500
                                    player[1] == cv
                                    time.sleep(1)
                                    print(f"{YELLOW}Тепер у вас є магична критична атака і магичний вампиризм. {BLUE}")
                                    time.sleep(1)
                                    town_choise = int(input(f"{YELLOW}Що оберете? Піти далі(1), купити нову зброю(2), або отримати ще одне покращення?(3) {BLUE}"))
                                else:
                                    time.sleep(1)
                                    print(f"{RED}У вас не вистачає грошей")
                                    time.sleep(1)
                                    town_choise = int(input(f"{YELLOW}Що оберете? Піти далі(1), купити нову зброю(2), або отримати ще одне покращення?(3) {BLUE}"))
                            elif improvement == 2:
                                time.sleep(1)
                                town_choise = int(input(f"{YELLOW}Що оберете? Піти далі(1), купити нову зброю(2), або отримати ще одне покращення?(3) {BLUE}"))
                            else:
                                print(f"{RED}Ви неправильно ввели.")
                                time.sleep(1)
                                town_choise = int(input(f"{YELLOW}Що оберете? Піти далі(1), купити нову зброю(2), або отримати ще одне покращення?(3) {BLUE}"))
                    elif town_choise == 1:
                        print(f"{YELLOW}Добре обирайте наступного босса.")
                        break
        if oracle[4] <= 0:
            time.sleep(1)
            print(f"{YELLOW}Ви перемогли головного боса.{GREEN}{name} пройшов гру!")
            break