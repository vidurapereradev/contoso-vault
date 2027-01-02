def add_tax(fare: int) -> int:
    return fare + 100

#Is the progrm im running, fares.py itself?
if __name__ == "__main__":
    print("Test fare:",add_tax(900))