from importlib.metadata import distribution

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from fitter import Fitter

recorrido_ripio_datos = pd.read_excel("Recorrido_Ripio_Final_Delta.xlsx",sheet_name="Delta")

# # Histograma de Potencia_Porcentaje
# plt.title("Histograma Potencia_Porcentaje")
# plt.xlabel("Potencia_Porcentaje")
# plt.ylabel("Frecuencia")
# plt.hist(recorrido_ripio_datos.Potencia_Porcentaje, bins=200)
# plt.show()
#
# f = Fitter(recorrido_ripio_datos.Potencia_Porcentaje, distributions=['johnsonsu','genlogistic'])
#
# f.fit()

# print(f.summary(10))

# print(f.get_best(method='sumsquare_error'))

# verificación johnsonsu
a = np.float64(1.0674756466180046)
b = np.float64(1.3489642586500608)
loc = np.float64(12.051053565748859)
scale =  np.float64(3.682863476637719)

f_verif = stats.johnsonsu.rvs(a=a, b=b, loc=loc, scale=scale, size=1176, random_state=None)

# Histograma de verificación johnsonsu
plt.title("Histograma de verificación johnsonsu")
plt.xlabel("Potencia_Porcentaje")
plt.ylabel("Frecuencia")
plt.hist(f_verif, bins=200)
plt.show()

# # verificación laplace_asymmetric
# kappa = np.float64(1.4280371389504314)
# loc = np.float64(9.999999999066251)
# scale =  np.float64(2.9304374221678273)
#
# f_verif = stats.laplace_asymmetric.rvs(kappa=kappa, loc=loc, scale=scale, size=1176, random_state=None)
#
# # Histograma de verificación laplace_asymmetric
# plt.title("Histograma de verificación laplace_asymmetric")
# plt.xlabel("Potencia_Porcentaje")
# plt.ylabel("Frecuencia")
# plt.hist(f_verif, bins=200)
# plt.show()
#
# f = Fitter(f_verif, distributions=['johnsonsu','genlogistic'])
#
# f.fit()
#
# print(f.summary(10))
#
# print(f.get_best(method='sumsquare_error'))