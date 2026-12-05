print("Qual conversão deseja realizar?")
print("Digite 1 para Fahrenheit > Celsius")
print("Digite 2 para Celsius > Fahrenheit")
print("Digite 3 para Celsius > Kelvin")
print("Digite 4 para Kelvin > Celsius")
print("Digite 5 para Fahrenheit > Kelvin")
print("Digite 6 para Kelvin > Fahrenheit")
print("Digite 7 para Celsius > Romer")
print("Digite 8 para Romer > Celsius")
print("Digite 9 para Celsius > Newton")
print("Digite 10 para Newton > Celsius")
print("Digite 11 para Dellisle > Celsius")
print("Digite 12 para Celsius > Rankine")
print("Digite 13 para Rankine para Celsius")

valor = float(input())

if valor == 1:
    print("Qual a temperatura em Fahrenheit?")
    temperatura = float(input())
    celsius = ((temperatura - 32) * 5) / 9
    print("A temperatura em Celsius é ", celsius)

elif valor == 2:
    print("Qual a temperatura em Celsius?")
    temperatura = float(input())
    fahrenheit = ((temperatura * 9) / 5 + 32)
    print("A temperatura em Fahrenheit é", fahrenheit)

elif valor == 3:
    print("Qual a temperatura em Celsius?")
    temperatura = float(input())
    kelvin = temperatura + 273.15
    print("A temperatura em Kelvin é", kelvin)

elif valor == 4:
    print("Qual a temperatura em Kelvin?")
    temperatura = float(input())
    celsius = temperatura - 273.15
    print("A temperatura em Celsius é", celsius)

elif valor == 5:
    print("Qual a temperatura em Fahrenheit?")
    temperatura = float(input())
    kelvin = ((temperatura - 32) * 5/9 + 273.15)
    print("A temperatura em Kelvin é", kelvin)

elif valor == 6:
    print("Qual a temperatura em Kelvin?")
    temperatura = float(input())
    fahrenheit = ((temperatura - 273.15) * 9/5 + 32)
    print("A temperatura em Fahrenheit é", fahrenheit)

elif valor == 7:
    print("Qual a sua temperatura em Celsius?")
    temperatura = float(input())
    romer = ((temperatura * 21/40) + 7.5)
    print("A temperatura em Romer é", romer)

elif valor == 8:
    print("Qual a temperatura em Romer?")
    temperatura = float(input())
    celsius = ((temperatura - 7.5) * 40/21)
    print("A temperatura em Celsius é", celsius)

elif valor == 9:
    print("Qual a temperatura em Celsius?")
    temperatura = float(input())
    newton = temperatura * 33/100
    print("A temperatura em Newton é", newton)

elif valor == 10:
    print("Qual a temperatura em Newton?")
    temperatura = float(input())
    celsius = temperatura * 100/33
    print("A temperatura em Celsius é", celsius)

elif valor == 11:
    print("Qual a temperatura em Delisle?")
    temperatura = float(input())
    celsius = 100 - (temperatura * 2/3)
    print("A temperatura em Celsius é", celsius)

elif valor ==12: 
    print("Qual temperatura em Delisle você deseja converter? ")
    temperatura= float(input())
    celsius = (100-(temperatura * 2/3))
    print("A temperatura em Celsius é: ", celsius )

elif valor == 13: 
    print("Qual temperatura em Celsius você deseja converter? ")
    temperatura = float(input())
    reaumur = ((temperatura * 0.8))
    print("A temperatura em Delisle é: ", reaumur  )

elif valor ==14: 
    print("Qual temperatura em Reaumur você deseja converter? ")
    temperatura= float(input())
    celsius = ((temperatura * 1.25))
    print("A temperatura em Celsius é: ", celsius )

elif valor == 15: 
    print("Qual temperatura em Celsius você deseja converter? ")
    temperatura = float(input())
    rankine = ((temperatura * 9/5) + 491.67)
    print("A temperatura em Rankine é: ", rankine)

elif valor ==16: 
    print("Qual temperatura em rankine você deseja converter? ")
    temperatura= float(input())
    celsius = ((temperatura - 491.67) * 5/9)
    print("A temperatura em Celsius é: ", celsius )


else:

    print("Digite uma das opçoes!!")



else:
    print("Digite uma das opções!!!")            