from fractions import Fraction
a, b=map(int, input("Enter numbers: ").split())

f=Fraction(a, b)
lcm=a*f.denominator
print(lcm)
