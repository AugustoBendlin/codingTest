from appCargo.model import Cargo

def cargo_risk(input_cargo_type):
    try:
        get_cargo_risk = Cargo.objects.get(cargo_type = input_cargo_type)

        if get_cargo_risk.total_cargo_value > 200000 and get_cargo_risk.has_insurance == False:
            return 3

        if get_cargo_risk.cargo_type == "Produtos Químicos Perigosos":
            return 2
        elif get_cargo_risk.cargo_type == "Alimentos Perecíveis" and get_cargo_risk.total_distance_km > 300:
            return 1
        elif get_cargo_risk.cargo_type == "Eletrônicos Sensíveis" and get_cargo_risk.total_cargo_value > 50000:
            return 1
    except Cargo.DoesNotExist:
        print("Tipo de carga inexistente.")