def getYesNo(prompt: str):
    while True:
        usrInput=input(prompt)
        if usrInput.lower() in ["y", "yes"]:
            return True
        elif usrInput.lower() in ["n", "no"]:
            return False

def getInt(prompt: str):
    while True:
        usrInput=input(prompt)
        try:
            return int(usrInput)
        except ValueError:
            print("Please enter a valid integer.")