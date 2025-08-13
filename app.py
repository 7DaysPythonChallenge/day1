

name =input("whats your name ? \n" )
project_description=input("whats the project description ? \n")
hours_worked=input("hours worked ? \n")
hours_rate=input("hour rate ? \n $")

title="Ndilia Project Qoutas"
project= project_description
hours=hours_worked
rate="$"+hours_rate+"/hour"
total=int(hours_rate)*int(hours_worked)

print(title)
print("project:" + project)
print("hours:" + hours)
print("rate:" + rate)
print("total:" +"$"+str(total))