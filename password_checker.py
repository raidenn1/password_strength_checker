def check_password(password):
    #length
    length = len(password)

    #checks for uppercase
    has_uppercase = any(char.isupper() for char in password)

    #checks for lowercase
    has_lowercase = any(char.islower() for char in password)

    #checks for numbers
    has_number = any(char.isdigit() for char in password)

    #checks for special numbers
    has_special = any(not char.isalnum() for char in password)

    #score is set as 0
    score = 0


    all_same = True


    has_repeated = False

    #prevents python from accessing a character beyond the string
    for i in range(len(password) - 2):
        #password [i] is the current character
        #[i+1] is the next
        if password[i] == password [i + 2]:
            print("identical letters are next to each other")
            has_repeated = True


    #uses for loop to check password if all characters are next to each other
    for i in range(len(password)):
        #if the first letter is same to the next ones then they are same
        if password[i] != password [0]:
            all_same = False

    if has_repeated == True:
        score -= 2
    
    if length >= 12:
        score += 2
    
    if has_uppercase:
        score += 1
    
    if has_lowercase:
        score += 1
    
    if has_number:
        score += 1
            
    if has_special:
        score += 1
    
    if all_same == True:
        score -= 2
        print("They are all the same")
    


    if score < 2:
        print("password weak")

    elif score > 4:
        print("password is easy to find")
    elif score > 6:
        print("password is not fully safe")
    elif score > 8:
        print("password is okay")
    elif score > 10:
        print("password weak")

    return score


results = check_password("Absda!D.21")

print(results)
