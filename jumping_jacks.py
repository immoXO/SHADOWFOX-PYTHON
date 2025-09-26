def is_yes(ans):
    """Return True for yes-like answers, False otherwise."""
    return ans.strip().lower() in ("y", "yes")

TOTAL = 100       
PER_SET = 10       
completed = 0

num_sets = TOTAL // PER_SET

for set_no in range(1, num_sets + 1):
    input(f"Set {set_no}: Do {PER_SET} jumping jacks now. Press Enter when done...")

    # count the set as done
    completed += PER_SET

    # 
    # if tired
    tired = input("Are you tired? (y/n): ")
    if is_yes(tired):
        # if tired, ask whether to skip remaining sets
        skip = input("Do you want to skip the remaining sets? (y/n): ")
        if is_yes(skip):
            print(f"You completed a total of {completed} jumping jacks.")
            break
        else:
            # continues to next set after showing remaining
            remaining = TOTAL - completed
            print(f"{remaining} jumping jacks remaining.")
            continue
    else:
        # not tired — show remaining and continue
        remaining = TOTAL - completed
        if remaining > 0:
            print(f"{remaining} jumping jacks remaining.")
        # loop continues automatically

else:
    # reached only if loop completes without a break (i.e., all sets done)
    print("Congratulations! You completed the workout")
