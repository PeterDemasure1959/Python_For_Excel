TEMPERATURE_SCALES = ("fahrenheit", "kelvin", "celsius")

def convert_temperature(degrees, source, target):
    source = source.lower()
    target = target.lower()
    if source not in TEMPERATURE_SCALES:
        return f"Source unit '{source}' is not supported."
    if target not in TEMPERATURE_SCALES:
        return f"Target unit '{target}' is not supported."
    if source == target:
        return f"No conversion needed. {degrees:.2f} {source} is {degrees:.2f} {target}."

    if source == "fahrenheit":
        if target == "celsius":
            result = (degrees - 32) * 5 / 9
        elif target == "kelvin":
            result = (degrees - 32) * 5 / 9 + 273.15
    elif source == "celsius":
        if target == "fahrenheit":
            result = degrees * 9 / 5 + 32
        elif target == "kelvin":
            result = degrees + 273.15
    elif source == "kelvin":
        if target == "celsius":
            result = degrees - 273.15
        elif target == "fahrenheit":
            result = (degrees - 273.15) * 9 / 5 + 32

    return f"{degrees:.2f} {source} is {result:.2f} {target}"
print("This is the temperature module.")
