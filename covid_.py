from covid import Covid
c = Covid()
cases = c.get_status_by_country_name("")

for x in cases:
    print(x, ":", cases[x])