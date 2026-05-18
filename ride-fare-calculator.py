#Develop a Python program to calculate ride fare based on distance, ride type, and peak/non-peak timing.
distance = int(input("Enter the kms: "))
timing = input("Enter peak or nonpeak: ")

if timing == "peak":
    fare = distance * 10 + 200

else:
    ride_type = input("Enter normal or premium: ")

    if ride_type == "premium":
        fare = distance * 10 + 100
    else:
        fare = distance * 10

print("Fare:", fare)
print("Thank you!")

