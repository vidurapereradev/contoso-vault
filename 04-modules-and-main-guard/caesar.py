ALPHABET_SIZE: int = 26

def shift_char(character:str, key:int) -> str: 

    if not character.isalpha():
        return character
    if character.isupper():
        base: str = "A"

    else:
        base: str = "a"

    #Calculate the position of the character 
    position: int = ord(character) - ord(base)
    
    #Shift this position based on key, but wrap aroung using modulus
    shifted_position: int = (position + key) % ALPHABET_SIZE
    
    #Convert the shifted position back into ciphertext 
    shifted_character: str = chr(ord(base) + shifted_position)

    return shifted_character

       
#function for encryption
def encrypt(message: str, key: int) -> str:
    ciphertext: str = ""
    #Encryption Loop
    for character in message:
        ciphertext += shift_char(character,key)
    return ciphertext 

#function for decryption
def decrypt(ciphertext: str, key: int) -> str:
    return encrypt(ciphertext, -key)

if __name__ == "__main__":
    
    message: str = input("Message: ")
    key: int = int(input("Key: "))

    ciphertext: str  = encrypt(message,key)
    print("Ciphertext: ",ciphertext)

    plaintext: str = decrypt(ciphertext,key)
    print("Plaintext: ",plaintext)

    assert plaintext == message, "Round Trip is NOT Succesful!"

    