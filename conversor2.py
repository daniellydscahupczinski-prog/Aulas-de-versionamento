
print("Qual conversão deseja realizar?")
print("Digite 1 para Faherenheit > Celsius")
print("Digite 2 para Celsius > Fahrenheit") 
print("Digite 3 para Celsius > Kelvin")
print("Digite 4 para Kelvin > Celsius")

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
    print("A temperatura em fahrenheit é", fahrenheit)

elif valor == 3:
    print("Qual a temperatura em Celsius?")
    temperatura = float(input())
    kelvin = ((temperatura + 273.15))
    print("A temperatura em Kelvin é", kelvin)

elif valor == 4:
    print("Qual a temperatura em Kelvin?")
    temperatura = float(input())
    celsius = ((temperatura - 273.15))
    print("A temperatura em Celsius é", celsius)

else:
    print("Digite uma das opçoes!!")
