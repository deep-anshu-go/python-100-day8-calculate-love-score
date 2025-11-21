def calculate_love_score(name1, name2):
    true = 0
    love = 0
    
    for char in name1:
        if("t" in char or "r" in char or "u" in char or "e" in char):
            true += 1
        if("l" in char or "o" in char or "v" in char or "e" in char):
            love += 1
            
    for char in name2:
        if("t" in char or "r" in char or "u" in char or "e" in char):
            true += 1
        if("l" in char or "o" in char or "v" in char or "e" in char):
            love += 1
    print(f"\n{name1.capitalize()} & {name2.capitalize()}")
    print(f"Your Love Score: {true}{love}")


first_name = input("Enter first name\n:").lower()
second_name = input("Enter Second name\n:").lower()

calculate_love_score(name1 = first_name, name2 = second_name)