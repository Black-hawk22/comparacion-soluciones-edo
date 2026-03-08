# ```

# \# Comparación de Soluciones Analíticas y Numéricas

# 

# \## Ecuación diferencial

# 

# Trabajé con la ecuación diferencial separable dy/dt = y con condición inicial y(0) = 1.

# 

# \## Solución analítica

# 

# Separando variables e integrando obtenemos la solución exacta: y = e^t

# 

# \## Método de Euler

# 

# Apliqué el método de Euler con un paso h = 0.2 en el intervalo t entre 0 y 1.

# La fórmula es: y\_{n+1} = y\_n + h \* f(t\_n, y\_n)

# 

# \## Resultados

# 

# La solución de Euler se aproxima bien a la solución exacta pero acumula

# error conforme avanza el tiempo. Con un paso más pequeño el error sería menor.

# 

# \## Archivos

# 

# \- solucion.py — código principal con ambos métodos y la gráfica

# \- comparacion.png — gráfica comparativa generada al ejecutar el código

# 

# \## Cómo ejecutar

# 

# pip install numpy matplotlib

# python solucion.py

# ```

