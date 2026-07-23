USD_TO_ARS = 1400.50
COMMISSION_RATE = 0.03

usd_amount = float(input("Enter amount in USD: "))

ars_amount = (usd_amount * USD_TO_ARS)
discount = (ars_amount * COMMISSION_RATE)
net_amount = (ars_amount - discount)

print(f"ARS amount: {round(ars_amount, 2)}, discount: ARS{round(discount, 2)}, net ARS amount: {round(net_amount, 2)}")