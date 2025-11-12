from appTransportCompany.model import TransportCompany

def transport_company_risk(input_accident_year_history):
    try:
        transport_company_risk_level_up = TransportCompany.objects.get(traffic_accident_year_history = input_accident_year_history)
        return transport_company_risk_level_up.level_up
    except TransportCompany.DoesNotExist:
        print("Histórico inexistente.")