## LES VARIABLES ##

#mon_entier = str(42)

#ma_str = "Hello, World"

#mon_float = 1.2

#print(type(int(mon_float)))

## LA FONCTION

#age = int(input ("What is your age ? "))

#print(age, type(age))


### PREMIER PROGRAMME / CONVERTISSEUR CELSIUS EN FAHRENHEIT

#celsius = float(input("Enter the degres in celsius to convert : "))

#fahrenheit = celsius * 9 / 5 + 32

#print(celsius, "degres Celsius is", fahrenheit, "°F")

#########################################################################################################################################################################
### BOOL ###

#print(bool(7))

### COMPARAISON ###

print(1 > 2)
if 2 < 3:
    print("That's true")

##########################################################################################################################################################################
password = input("What is your password : ")

if len(password) < 6:
    if len(password) == 0:
       print("You need to type something")#
  else:
    print("The password is too short")
  elif password == '123456':
    print("The password is correct")
    print("But isn't very safe")
else:
    print("The password is incorrect")

print("The program is finished")

######################################## PROGRAME 2 ###########################################################################################################################

note = float(input("Quel est ta note : "))

if 12 <= note <14:
    print("Vous avez obtenu la mention Assez Bien")
elif 14 <= note <16:
    print("Vous avez obtenu la mention Bien")
elif 16 <= note <18:
    print("Vous avez obtenu la mension Très Bien")
elif 18<= note <20:
    print("Vous avez obtenu la mention Félicitations du Jury")
else:
    print("Vous n'avez obtenu aucune mention")
