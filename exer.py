import matplotlib.pyplot as plt

qtde = 200
final = 10

x = [i*final/qtde for i  in range(-100, 101)]
y = [i**3 for i in x]
print(x)

plt.plot(*x, y, marker='o', linestyle='-')

plt.title('Gráfico de Coordenada x, y')
plt.xlabel ('Eixo x')
plt.ylabel('Eixo y')
plt.grid(True)
