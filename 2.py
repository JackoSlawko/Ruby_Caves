wood = 0
planks = 0
stone = 0
energy = 100

print("Witaj w Ruby Caves, odkrywco!")

while True:
    print(f"\nMasz {wood} drewna, {planks} desek i {stone} kamienia. Energia: {energy}")
    action = input("Co robisz? (rabie / buduje / kopie / koniec): ")

    if action == "rabie":
        if energy >= 5:
            wood += 10
            energy -= 5
            print(f"Rąbiesz drewno... Pozostała energia: {energy}")
        else:
            print("Masz za mało energii na rąbanie!")

    elif action == "buduje":
        if wood >= 2:
            wood -= 2
            planks += 1
            print("Zbudowałeś deskę!")
        else:
            print("Nie masz dość drewna (potrzebujesz 2)!")

    elif action == "kopie":
        if energy >= 10:
            stone += 5
            energy -= 10
            print(f"Kopiesz kamień... Pozostała energia: {energy}")
        else:
            print("Za mało energii na kopanie!")

    elif action == "koniec":
        print("Zamykanie gry...")
        break

    else:
        print("Nieznana komenda!")