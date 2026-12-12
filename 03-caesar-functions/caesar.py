ALPHABET_SIZE = 26

message: str = input("Message: ")
key: int = int(input("Key: "))

def shift_Char(character:str, key:int) -> str:

   #UpperCase
    if "A" <= character <= "Z":                  #ALTERNATIVE: if character >= "A" and character <= "Z":
        shifted: int = ord(character) + key      #Shifting the character by the key value and then get the ASCII value of the shifted character
        if shifted > ord("Z"):                   #If the shifted character is greater than "Z", we need to wrap around to the beginning of the alphabet
            shifted -= ALPHABET_SIZE            

        elif shifted < ord("A"):                   #If the shifted character is greater than "Z", we need to wrap around to the beginning of the alphabet
            shifted += ALPHABET_SIZE  

        return chr(shifted)
    
    #LowerCase
    elif "a" <= character <= "z":                  #ALTERNATIVE: if character >= "a" and character <= "z":
            shifted: int = ord(character) + key      #Shifting the character by the key value and then get the ASCII value of the shifted character
            if shifted > ord("z"):                   #If the shifted character is greater than "z", we need to wrap around to the beginning of the alphabet
                shifted -= ALPHABET_SIZE            
    
            elif shifted < ord("a"):                   #If the shifted character is greater than "z", we need to wrap around to the beginning of the alphabet
                shifted += ALPHABET_SIZE  
    
            return chr(shifted)

    else: 
        return character #Keep spaces unchanged

       
#function for encryption
def encrypt(message: str, key: int) -> str:
    ciphertext: str = ""
    #Encryption Loop
    for character in message:
        ciphertext += shift_Char(character,key)
    return ciphertext 


#function for decryption
def decrypt(ciphertext: str, key: int) -> str:
    return encrypt(ciphertext, -key)

def count_Letters(message: str) -> int:
    count: int = 0

    for character in message:
        if "A" <= character <= "Z":
            count += 1
        elif "a" <= character <= "z": 
            count += 1
    return count


ciphertext = encrypt(message,key)
print("Ciphertext: ",ciphertext)

plaintext = decrypt(ciphertext,key)
print("Plaintext: ",plaintext)

count = count_Letters(message)
print("Letters hold: ", count)

assert plaintext == message, "Round Trip is NOT Succesful!"