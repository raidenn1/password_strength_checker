import math




def check_password(password):
    #checks for blanks
    if len(password) == 0:
        return None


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
    sequence_number_count = 0
    sequence_letter_count = 0
    character_pool = 0

    has_common = False
    
    

    #checks if there are repeated numbers/values
    #prevents python from accessing a character beyond the string
    for i in range(len(password) - 1):
        #password [i] is the current character
        #[i+1] is the next
        if password[i] == password [i + 1]:
            print("identical letters are next to each other")
            has_repeated = True


    #checks for number sequences
    for i in range(len(password) - 1):
        #checks if it is a number
        if password[i].isdigit() and password[i + 1].isdigit():
            #if the difference/add is 1 then there is a sequence
            if int(password[i + 1]) - int(password[i]) == 1 or int(password[i]) - int(password[i + 1]) == 1:
                sequence_number_count += 1
                if sequence_number_count >= 2:
                    has_sequence = True
                    print("Number Sequence Found")
            else:
                sequence_number_count = 0
        else:
            sequence_number_count = 0

    #checks for letter sequences
    for i in range(len(password) - 1):
        #checks if both characters are letters
        if password[i].isalpha() and password[i + 1].isalpha():
            #ord turns letters into numbers
            #if the difference/add is 1 then there is a sequence
                if ord(password[i + 1].lower()) - ord(password[i].lower()) == 1 or ord(password[i].lower()) - ord(password[i + 1].lower()) == 1:
                    sequence_letter_count += 1
                    if sequence_letter_count >= 2:
                        has_sequence = True
                        print("Letter Sequence Found")
                #if they arent consecutive
                else:
                  sequence_letter_count = 0
        #if false make it 0
        else:
            sequence_letter_count = 0
            
    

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
        if password.lower() in [p.lower() for p in passwords]:
            has_common = True

 
       
    #scoring
    if has_repeated == True:
        score -= 2

    if has_common == True:
        print("Common Found")
        score -= 5    
    
    if has_uppercase:
        score += 1
        character_pool += 26
    
    if has_lowercase:
        score += 1
        character_pool += 26
    
    if has_number:
        score += 1
        character_pool += 10
            
    if has_special:
        score += 1
        character_pool += 33
    
    if all_same == True:
        score -= 2
        print("They are all the same")

    if has_sequence == True:
        score -= 5
    
    #calculates base 2 logarithm
    #multiplying it gives estimated entropy in bits
    entropy = length * math.log2(character_pool)
    print("Password entropy: " + str(entropy))

    # ***theoretical entropy
    #higher entropy means more combinations to guess and lower is less combinations to guess


    #entropy scores 
    if entropy <= 28:
        print("Entropy: Very Low")
    elif entropy <= 35:
        print("Entropy: Low")
    elif entropy <= 59:
        print("Entropy: Moderate")
    elif entropy <= 79:
        print("Entropy: High")
    elif entropy >= 80:
        print("Entropy: Very High")
    
    #password scores
    if score <= 4:
        print("Password: Weak")
    elif score <= 8:
        print("Password: Moderate")
    elif score <= 12:
        print("Password: Good")
    else:
        print("Password: Strong")

    #dictionary
    return{"score": score,
       "entropy": entropy,
       "has_common": has_common,
       "has_sequence": has_sequence,
        "has_uppercase": has_uppercase,
        "has_lowercase": has_lowercase,
        "has_number": has_number,
        "has_special": has_special,
        "has_repeated": has_repeated,
        "all_same": all_same}
    
    

    


results = check_password("Password123!")
print("Score: " + str(results))
