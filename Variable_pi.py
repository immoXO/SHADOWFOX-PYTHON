#assigning pi=22/7
pi =22/7
# as it is rational form to return it in float form we use
type(pi)
from fractions import Fraction
# impoted fractions 
pi_frac =Fraction(22,7)
#this keeps 22/7 exactly as fracion only
print(pi_frac)
type(pi_frac)
#now we import math lib
import math
print(math.pi)
#for decimal we import decimal
from decimal import Decimal,getcontext
getcontext().prec =50
pi_decimal = Decimal(22)/Decimal(7)