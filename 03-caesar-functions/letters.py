message:str = input("Message: ")

def count_letters(message: str) -> int:
    count: int = 0

    for character in message:

        if character.isalpha():
            count += 1
    return count

count: int = count_letters(message)
print("Letters: ", count)