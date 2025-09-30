# Q1
justice_league = ["Superman", "Batman", "Wonder Woman", "Flash", "Aquaman", "Green Lantern"]
print("1. Original Justice League members:", justice_league)

print("   Number of members:", len(justice_league))

justice_league.append("Batgirl")
justice_league.append("Nightwing")
print("\n2. After adding Batgirl and Nightwing:", justice_league)

justice_league.remove("Wonder Woman")
justice_league.insert(0, "Wonder Woman")
print("\n3. After moving Wonder Woman to the beginning:", justice_league)

index_flash = justice_league.index("Flash")
index_aquaman = justice_league.index("Aquaman")

if index_flash < index_aquaman:
    index_flash, index_aquaman = index_aquaman, index_flash

justice_league.remove("Superman")  
justice_league.insert(index_aquaman + 1, "Superman")
print("\n4. After separating Aquaman and Flash with Superman:", justice_league)

justice_league = ["Cyborg", "Shazam", "Hawkgirl", "Martian Manhunter", "Green Arrow"]
print("\n5. After forming the new Justice League team:", justice_league)

justice_league.sort()
print("\n6. Justice League sorted alphabetically:", justice_league)
print("   New leader (0th index):", justice_league[0])
