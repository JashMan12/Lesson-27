answer=input("Do you want me to shutdown?")
if answer == "yes":
    print("System is shutting down...")
elif answer == "no":
    print("Shutdown aborted!")
    exit()
else:
    print("Sorry, i don't understand")
