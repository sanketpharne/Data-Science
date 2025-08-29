# Basic Data Processing Script: Calculate Average Temperature

def calculate_average(temperatures):
    """Function to calculate average temperature from a list."""
    if len(temperatures) == 0:
        return None
    return sum(temperatures) / len(temperatures)

if __name__ == "__main__":
    # Example data (temperatures in Celsius)
    temps = [30.5, 32.0, 29.8, 31.2, 33.1, 28.9, 30.0]

    average = calculate_average(temps)

    print("Temperatures recorded:", temps)
    print("Average Temperature:", round(average, 2), "°C")
