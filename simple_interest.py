#we store the values first in variables
principal =10000 
#principal indicates amount 
rate_of_interest=5 
#rate at which the loan is taken
timeperiod=3
#time to clear the loan
#simple interest formula SI = P*T*R/100
simple_interest =(principal*rate_of_interest*timeperiod)/100

# calculate simple_interest
print("Principal (P):", principal)
print("Rate     (R):", f"{rate_of_interest}% per annum")
print("Time     (T):", f"{timeperiod} years")
print(f"Simple Interest = P x R x T / 100 = {simple_interest:.2f}")
print(f"Total amount after {timeperiod} years = {principal + simple_interest:.2f}")
