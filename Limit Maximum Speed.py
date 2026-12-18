# Check whether the speed is above 80.
# Set the speed to 80 only when needed.
# Return the final speed.

def limit_maximum_speed(speed):
    if speed>80:
        speed=80
        return speed
    return speed
speed=int(input("Enter the speed: "))
print(f"Limit Maximum Speed: {limit_maximum_speed(speed)}")
