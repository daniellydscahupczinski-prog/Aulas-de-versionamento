
print("Qual conversão deseja realizar?")
print("Digite 1 para Fahrenheit > Celsius")
print("Digite 2 para Celsius > Fahrenheit")
print("Digite 3 para Celsius > Kelvin")
print("Digite 4 para Kelvin > Celsius")
print("Digite 5 para Fahrenheit > Kelvin")
print("Digite 6 para Kelvin > Fahrenheit")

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

else:
    print("Digite uma das opções!!!")
