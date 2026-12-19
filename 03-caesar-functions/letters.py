message:str = input("Message: ")

def count_Letters(message: str) -> int:
    count: int = 0

    for character in message:

        if character.isalpha():
            count += 1
    return count

count = count_Letters(message)
print("Letters: ", count)