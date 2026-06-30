import pandas as pd

m = float(input("Enter the monthly amount: "))
p = float(input("Enter the annual rate of interest: "))
years = float(input("Enter the number of years: "))
mp = p/100
months = years*12

df = pd.DataFrame({ "month" : range(1,int(months)+ 1) })
df["sip_value"] = m * (1 + mp) ** (months - df["month"])
print(df)
total_sum = df["sip_value"].sum()
#print(total_sum)
lumpsum_value = (months*m) + (1 + mp)**months
#print(lumpsum_value)

print(f"---SIP VS LUMPSUM--- \nTotal Investment : {months*m} \nSIP Value : {total_sum.round(2)} \nLumpsum Value : {lumpsum_value}")

#print("Total investment :", months*m)
