import random
import time

print("=" * 50)
print("🧑‍🌾 INDIAN FARMER VS LION 🦁")
print("=" * 50)

print("\nSelect Difficulty:")
print("1. Normal (1 Lion)")
print("2. Hard (2 Lions)")
print("3. Impossible (5 Lions)")

choice = input("\nEnter choice (1/2/3): ")

if choice == "1":
    lions = 1
elif choice == "2":
    lions = 2
elif choice == "3":
    lions = 5
else:
    print("Invalid choice! Defaulting to Normal.")
    lions = 1

farmer_health = 100
lion_health = 50

print(f"\n🧑‍🌾 Farmer enters the jungle!")
print(f"🦁 Total Lions: {lions}")

for lion in range(1, lions + 1):
    current_lion_health = lion_health

    print(f"\n🔥 Lion {lion} Appears!")

    while current_lion_health > 0 and farmer_health > 0:

        print("\n----------------")
        print(f"🧑‍🌾 Farmer Health: {farmer_health}")
        print(f"🦁 Lion Health: {current_lion_health}")
        print("----------------")

        print("\n1. Attack with Stick")
        print("2. Heavy Attack")
        print("3. Heal")

        move = input("Choose action: ")

        if move == "1":
            damage = random.randint(10, 20)
            current_lion_health -= damage
            print(f"🪵 Farmer hits Lion for {damage} damage!")

        elif move == "2":
            damage = random.randint(20, 35)
            current_lion_health -= damage
            print(f"💥 Heavy attack! {damage} damage!")

        elif move == "3":
            heal = random.randint(10, 20)
            farmer_health += heal
            if farmer_health > 100:
                farmer_health = 100
            print(f"❤️ Farmer healed {heal} HP!")

        else:
            print("Invalid move!")
            continue

        if current_lion_health > 0:
            lion_damage = random.randint(8, 18)
            farmer_health -= lion_damage
            print(f"🦁 Lion attacks for {lion_damage} damage!")

        time.sleep(1)

    if farmer_health <= 0:
        print("\n☠️ Farmer was defeated!")
        print("GAME OVER")
        break

    print(f"\n🎉 Lion {lion} defeated!")

if farmer_health > 0:
    print("\n🏆 CONGRATULATIONS!")
    print("🧑‍🌾 Farmer defeated all lions!")