from appOperation.model import Operation

def weather_risk(input_weather):
    try:
        weather_risk_level_up = Operation.objects.get(route_weather_forecast = input_weather)
        return weather_risk_level_up.level_up
    except Operation.DoesNotExist:
        print("Condição climática inexistente.")