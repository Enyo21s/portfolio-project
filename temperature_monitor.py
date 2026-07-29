while True:
    temperature = float(input("Enter Temperature (°C): "))
    if temperature == -999.0:
        break
    elif temperature < 15 or temperature > 25:
        print("WARNING: Temperature out of range")
    else: print("Temperature is stable")
