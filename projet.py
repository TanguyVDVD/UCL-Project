from sense_hat import SenseHat
import time
sense = SenseHat ()

green = (0, 255, 0)
red = (255, 0, 0)
blue = (0, 0, 255)
white = (255, 255, 255)

#-----Fonction entrée message

def entrer_le_message():
    index = -1
    numbers=[1, 2, 3, 4, 5, 6, 7, 8, 9,"_"]
    choices=[]
    events = sense.stick.get_events()
    while len(choices)<100:
   
      events = sense.stick.get_events()
      for event in events:
      
        if event.action != "released":
          choix = numbers[index%10]
          if event.direction == "left":
            index -= 1
            choix = numbers[index%10]
            sense.show_letter(str(choix), back_colour = red)
            
          elif event.direction == "up":
            choices.append(str(choix))
            
          elif event.direction == "right":
            index += 1
            choix=numbers[index%10]
            sense.show_letter(str(choix), back_colour = red)
            
          elif event.direction == "up":
            choices.append(str(choix))
            print(choices)
          
          elif event.direction == "down":
            for i in choices:
              choices = [str(a) for a in choices]
              sense.show_message(i, back_colour = blue)
              print (choices)
              return choices
 
#-----Fonction orientation

def orientation():
    """
        pré: /
        post: retourne 2 listes, la première contenant des strings correspondants 
        à l'orientatioin du raspberry ex: N(north),W(west),...
        la duxième contenant la position dans l'espace du raspberry ex: B(back), F(front),... 
    """
    boussole = []
    incli = []
    humidity = 0
    while humidity != 10:
        events = sense.stick.get_events()
        for event in events:
            orient = sense.get_compass()
            acceleration = sense.get_accelerometer_raw()
            x = round(acceleration['x'])
            y = round(acceleration['y'])
            z = round(acceleration['z'])
            humidity += 1
            if event.action != "released":
                if event.direction == "up":
                    if orient < 45 or orient > 315:
                        boussole.append('N')    
                    elif orient < 135:
                        boussole.append('E')
                    elif orient < 225:
                        boussole.append('S')
                    else:
                        boussole.append('W')
                    if z == -1:
                        incli.append('B')
                    elif z == 1:
                      incli.append ('F')
                    elif x == -1:
                      incli.append ('U')
                    elif y == -1:
                      incli.append ('H')
                    elif y == 1:
                      incli.append ('G')
                    elif x == 1:
                      incli.append ('M')
    return (boussole, incli)

#-----Fonction rassemblement 2 listes

def tupleliste(liste1,liste2):
    """
        pré : deux listes contenants des listes de strings
        post : retourne une liste contenant les deux listes fusionnées,
        un caractère de chaque liste à la suite des autres
    """
    codefinal = []
    i = 0
    if len(liste1) == len(liste2):
      while i < len(liste1) and i < len(liste2):
        codefinal.append((liste1[i],liste2[i]))
        i += 1
    return codefinal

#-----Fonction cryptage

#-----Corps du programme

test1 = entrer_le_message()
print (test1)
test2, test3 = orientation()
test4 = tupleliste(test2,test3)
print (test4)

test5, test6 = orientation()
test7 = tupleliste(test5,test6)
print (test7)

if test4 == test7:
    print ("inchala soihoezhqgoihqioihfohgoamzqhgogrhqznuimo")
else:
    print ("sorry gros on est dans la merde")


