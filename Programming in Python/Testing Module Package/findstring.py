# using test driven development
def ispresent(person):
    names = ["Al", "Bob", "N7", "John"]
    if person in names:
        return True
    else:
        return False

def nodigit(person):
    for char in person:
        if char.isdigit():
            return False
    return True 