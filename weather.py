def describe_weather(temp):
    if not isinstance(temp, (int, float)):
        return "Error: Temperature must be a number"
    if temp >= 30:
        return "Hot"
    if temp >= 15:
        return "Warm"
    if temp >= 0:
        return "Cold"
    return "Freezing"
