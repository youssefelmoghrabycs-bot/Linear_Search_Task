#linearsearch
   
   
list1=[5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100]
try:
 target=int(input("Enter the target number: "))

 for i in list1:
    if i==int(target):
        print("Target number found in the list at index: ", list1.index(i)) 
        break
 else:
 
    print("Target number not found in the list.")
        
except ValueError:
    print("Error : Wrong value Please Try Agian🔄️")
   
   
   