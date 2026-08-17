#Python generation
import string
import secrets #Basically rand but better for passwords


#function
def make_secure_password(length=16, include_uppercase=True, include_numbers=True, 
    include_symbols=True):
    #base passwords

     #  ASCII stands for American Standard Code for Information Interchange,
     #  a character encoding standard that maps 128 specific characters (like English 
     #  letters, digits, and punctuation) to numbers between 0 and 1
        

    chars = string.ascii_lowercase 
    if include_uppercase:
        chars += string.ascii_uppercase
    if include_numbers:
        chars += string.digits
    if include_symbols:
        chars += string.punctuation

    # ^^^^^^^^^^^^^^^^^^^^^^^^
    # Builds the character pool 

    password = "".join(secrets.choice(chars) for _ in range (length) )
    
    #Ensure the passwords meets the criteria
    while True:
        conditions = []
        #conditions is your "placeholder"
        conditions.append(any(c.islower() for c in password))

        if include_uppercase:
            conditions.append(any(c.isupper() for c in password))

        if include_numbers:
            conditions.append(any(c.isdigit() for c in password))

        if include_symbols:
            conditions.append(any(c in string.punctuation for c in password))

        if all(conditions):
              break
        password = "".join(secrets.choice(chars) for _ in range (length) )

    return password

if __name__ == "__main__":

    max_input = 32
    minimum_input = 8
      
    x = int(input("Enter a whole number: "))


    if x > max_input: 
        print(f'sorry, the password length is too long!')
    elif x <= minimum_input:
        print(f'sorry, the password length is too short!')
    else:
        print(f'heres your password: {make_secure_password(length=x, include_uppercase=True, include_numbers=True, include_symbols=True)}')

                    
        

