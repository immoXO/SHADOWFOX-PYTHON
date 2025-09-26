

# the given list
justice_league = ["Superman", "Batman", "Wonder Woman", "Flash", "Aquaman", "Green Lantern"]
print("Initial:", justice_league)

# Number of members
print("1) Number of members:", len(justice_league))

# Batman recruited Batgirl and Nightwing -> add to list
justice_league.extend(["Batgirl", "Nightwing"])
print("2) After recruiting Batgirl and Nightwing:", justice_league)

# Make Wonder Woman the leader -> move her to the beginning
if "Wonder Woman" in justice_league:
    ww = justice_league.pop(justice_league.index("Wonder Woman"))
    justice_league.insert(0, ww)
print("3) After moving Wonder Woman to the beginning:", justice_league)

#Separate Aquaman and Flash by placing "Green Lantern" between them
chosen = "Green Lantern"
if chosen in justice_league and "Aquaman" in justice_league and "Flash" in justice_league:
    justice_league.remove(chosen)
    a_idx = justice_league.index("Aquaman")
    f_idx = justice_league.index("Flash")
    insert_at = min(a_idx, f_idx) + 1       # place chosen between the two
    justice_league.insert(insert_at, chosen)
print("4) After inserting Green Lantern between Aquaman and Flash:", justice_league)

# if Crisis occur replace the whole list with the new team
justice_league = ["Cyborg", "Shazam", "Hawkgirl", "Martian Manhunter", "Green Arrow"]
print("5) After Superman assembles a new team (list replaced):", justice_league)

# Sort alphabetically
justice_league.sort()
print("6) After sorting alphabetically:", justice_league)
print("New leader (index 0):", justice_league[0])
