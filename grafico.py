import matplotlib.pyplot as plt
# Coordenadas x e y
x = [0, 1, 2]
y = [1, 2, 3]

# Plotando o gráfico
# marker='o' para usar círculos, linestyle='-' para usar uma linha sólida
plt.plot(x, y, marker='o', linestyle='-')

plt.title('Gráfico de Coordenadas x, y')
plt.xlabel('Eixo x')
plt.ylabel('Eixo y')
plt.grid(True) # Adiciona uma grade ao gráfico
plt.show()