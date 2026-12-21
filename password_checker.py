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
    has_sequence = False
    has_common = False

    #checks if there are repeated numbers/values
    #prevents python from accessing a character beyond the string
    for i in range(len(password) - 1):
        #password [i] is the current character
        #[i+1] is the next
        if password[i] == password [i + 1]:
            print("identical letters are next to each other")
            has_repeated = True


    #checks if all letters are same
    #uses for loop to check password if all characters are next to each other
    for i in range(len(password)):
        #if the first letter is same to the next ones then they are same
        if password[i] != password [0]:
            all_same = False

    #scoring for each character number
    #if it has 5 characters
    if length >= 5:
        #min returns smaller of two numbers
        for i in range(min(length, 20) - 5):
            score += 1


    #opens common passwords file
    #changes the decoding
    #replaces characters instead of crashing    
    with open("common_passwords(100k).txt", "r",  encoding="utf-8", errors="replace") as file:
        #removes that "\n" which will make it false
        passwords = file.read().splitlines()
        #if password is found in reading each line
        if password in passwords:
            has_common = True

    

    # if has_common == True:
    #     print("Identical")


    if has_repeated == True:
        score -= 2

    if has_common == True:
        print("Common Found")
        score -= 5    
    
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
    


    if score <= 2:
        print("password weak")

    elif score <= 4:
        print("password is easy to find")
    elif score > 6:
        print("password is not fully safe")
    elif score > 8:
        print("password is okay")
    elif score > 10:
        print("password weak")

    return score


results = check_password("password123")

print(results)
