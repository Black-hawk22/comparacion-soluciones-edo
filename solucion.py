import numpy as np
import matplotlib.pyplot as plt

# ── ECUACIÓN: dy/dt = y, condición inicial y(0) = 1 ──

# ── SOLUCIÓN ANALÍTICA ──
# Separando variables: dy/y = dt
# Integrando: ln|y| = t + C
# Solución exacta: y = e^t

t_analitico = np.linspace(0, 1, 100)
y_analitico = np.exp(t_analitico)

# ── MÉTODO DE EULER ──
# y_{n+1} = y_n + h * f(t_n, y_n)
# donde f(t, y) = y

h = 0.2
t_euler = np.arange(0, 1 + h, h)
y_euler = np.zeros(len(t_euler))
y_euler[0] = 1  # condición inicial

for i in range(len(t_euler) - 1):
    y_euler[i+1] = y_euler[i] + h * y_euler[i]

# ── TABLA DE COMPARACIÓN ──
print(f"{'t':>6} | {'Euler':>10} | {'Exacta':>10} | {'Error':>10}")
print("-" * 45)
for i in range(len(t_euler)):
    exacta = np.exp(t_euler[i])
    error = abs(y_euler[i] - exacta)
    print(f"{t_euler[i]:>6.1f} | {y_euler[i]:>10.6f} | {exacta:>10.6f} | {error:>10.6f}")

# ── GRÁFICA ──
plt.figure(figsize=(8, 5))
plt.plot(t_analitico, y_analitico, 'b-', label='Solución exacta: y = e^t', linewidth=2)
plt.plot(t_euler, y_euler, 'ro--', label='Método de Euler (h=0.2)', linewidth=1.5, markersize=6)
plt.xlabel('t')
plt.ylabel('y')
plt.title('Comparación: Solución Analítica vs Método de Euler\ndy/dt = y,  y(0) = 1')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('comparacion.png', dpi=150)
plt.show()
print("\nGráfica guardada como comparacion.png")