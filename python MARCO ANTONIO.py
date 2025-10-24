import numpy as np
import satplotlib. pyplot as plt
#definicion del polinomio: p(x) - a*x^4 + b*x^3 + c*x^2 + d*x + e +-
def p(x,a ,b ,c ,d ,e):
 return a*x**4 + b*x**3 + c*x**2 + d*x + e
#rango de resultados de x
x_vals = p(x_vals,a,b,c,d,e)
#fabricar las graficas
plt.plot(x_vals,label = f'p(x)=(a)x^4 + (b)x^3 + (c)x^2 + (d)x + (e)')
plt.axhline(0,color="black", linewidth = 1 )
 #linea orisontal en y =0
plt.axvline(0,color="black", linewidth = 1)
 #linea vertical en x =0
plt.grid(true,linestyle= "--", alpha =0.6)
plt.legend()                                                                                                
plt.xlabel ("x")
plt.ylabel("p(x)")
plt.title("grafico del polinomio de grao 4")
plt.show()