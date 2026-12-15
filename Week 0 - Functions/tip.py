def main():
     dollars = dollars_to_float(input("How much was the meal? "))
     percent = percent_to_float(input("What percentage would you like to tip? "))
     tip = dollars * percent
     print(f"Leave ${tip:.2f}")
def dollars_to_float(d):
      dollars_to_float=d.replace("$","")
      dollars_to_float=float(dollars_to_float)
      return(dollars_to_float)

def percent_to_float(p):
       percent_to_float=p.replace("%","")
       percent_to_float=float(percent_to_float)/100
       return(float(percent_to_float))
main()
