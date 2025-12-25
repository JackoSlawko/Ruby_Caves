import player_statistics

print("Witaj w Ruby Caves, odkrywco!")

while True:
    print(f"\nMasz {player_statistics.wood} drewna, {player_statistics.planks} desek i {player_statistics.stone} kamienia. Energia: {player_statistics.energy}")
    action = input("Co robisz? (rabie / buduje / kopie / koniec / odpocznij): ")

    if action == "rabie":
        if player_statistics.energy >= 5:
            player_statistics.wood += 10
            player_statistics.energy -= 5
            print(f"Rąbiesz drewno... Pozostała energia: {player_statistics.energy}")
        else:
            print("Masz za mało energii na rąbanie!")

    elif action == "buduje":

        if player_statistics.energy >= 5:

            if player_statistics.wood >= 2:
                player_statistics.wood -= 2
                player_statistics.planks += 1
                player_statistics.energy -= 5

                print("Zbudowałeś deskę!")
        else:
            print("Nie masz dość drewna (potrzebujesz 2)!")

    elif action == "kopie":
        if player_statistics.energy >= 10:
            player_statistics.stone += 5
            player_statistics.energy -= 10
            print(f"Kopiesz kamień... Pozostała energia: {player_statistics.energy}")
        else:
            print("Za mało energii na kopanie!")

    elif action == "koniec":
        print("Zamykanie gry...")
        break

    elif action == "odpocznij":
        player_statistics.energy += 45

        if player_statistics.energy >= 100:
            player_statistics.energy = (player_statistics.max_energy)




    else:
        print("Nieznana komenda!")
