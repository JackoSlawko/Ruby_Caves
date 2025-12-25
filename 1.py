wood = 0
planks = 0
stone = 0
energy = 100
print("Witaj w Ruby Caves, odkrywco!")

while True:
    print(f"\nMasz {wood} drewna, {planks} desek i {stone} kamienia.")
    action = input("Co robisz? (rabie / buduje / kopie / koniec): ")

    if action == "rabie":
        wood += 10
        energy-= 5
        #print("Rąbiesz drewno...")
        print(f"energia {energy} ")
            wood -= 2if wood >= 2:
            planks += 1
            print("Zbudowałeś deskę!")
        else:
            print("Nie masz dość drewna!")

    elif action == "kopie":
        stone+= 5
        print("Kopiesz kamień...")




    elif action == "koniec":
        print("Zamykanie gry...")
        break

    else:
        print("Nieznana komenda!")