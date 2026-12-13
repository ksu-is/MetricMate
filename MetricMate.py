def convert(value, from_unit, to_unit):

    # LENGTH
    length = {
        "FT": 0.3048,
        "M": 1,
        "IN": 0.0254,
        "CM": 0.01,
        "MM": 0.001,
        "YD": 0.9144,
        "MI": 1609.344,
        "KM": 1000
    }

    # WEIGHT
    weight = {
        "LB": 0.45359237,
        "KG": 1,
        "OZ": 0.028349523125,
        "G": 0.001
    }

    # VOLUME
    volume = {
        "GAL": 3.785411784,
        "L": 1,
        "ML": 0.001,
        "QT": 0.946352946,
        "PT": 0.473176473
    }

    # TEMPERATURE
    temperature = ["C", "F", "K"]

    from_unit = from_unit.upper()
    to_unit = to_unit.upper()

    if from_unit in length and to_unit in length:
        result = value * length[from_unit] / length[to_unit]

    elif from_unit in weight and to_unit in weight:
        result = value * weight[from_unit] / weight[to_unit]

    elif from_unit in volume and to_unit in volume:
        result = value * volume[from_unit] / volume[to_unit]

    elif from_unit in temperature and to_unit in temperature:

        if from_unit == "C":
            celsius = value

        elif from_unit == "F":
            celsius = (value - 32) * 5 / 9

        elif from_unit == "K":
            celsius = value - 273.15

        if to_unit == "C":
            result = celsius

        elif to_unit == "F":
            result = (celsius * 9 / 5) + 32

        elif to_unit == "K":
            result = celsius + 273.15

        if celsius < -273.15:
            return None

    else:
        return None

    return result




print("================================")
print("   UNIT OF MEASURE CALCULATOR")
print("================================")

while True:

    print("\nAVAILABLE UNITS")

    print("\nLENGTH:")
    print("FT, M, IN, CM, MM, YD, MI, KM")

    print("\nWEIGHT:")
    print("LB, KG, OZ, G")

    print("\nVOLUME:")
    print("GAL, L, ML, QT, PT")

    print("\nTEMPERATURE:")
    print("C, F, K")

    print("\n--------------------------------")

    try:
        value = float(input("Enter measurement: "))

        from_unit = input("Convert FROM: ").upper()

        to_unit = input("Convert TO: ").upper()

        answer = convert(value, from_unit, to_unit)

        if answer is None:
            print("\nInvalid conversion!")
            print("Please select compatible units.")

        else:
            print("\n========== RESULT ==========")
            print(value, from_unit, "=", round(answer, 4), to_unit)
            print("============================")

    except ValueError:
        print("\nInvalid measurement! Please enter a number.")

    again = input("\nWould you like to convert another measurement? : ")

    if again.upper() != "YES" :
        print("\nThank you for using my calculator!")
        break