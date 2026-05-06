
def finding_day(day):
     match day:
          case 1:
               return "sunday"
          case 2:
               return "monday"
          case 3:
               return "tuesday"
          case 4:
               return "wednesday"
          case 5:
               return "thursday"
          case 6:
               return "friday"
          case 7 :
               return "saturday"
          case _:
               return "invalid input"
          
print(finding_day(4))          


