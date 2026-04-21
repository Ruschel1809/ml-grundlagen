import numpy as np

#Erzeuge einen numpy Array mit 100 Zufallszahlen zwischen 0 und 50
zufall = np.random.uniform(0,50,100)

print(zufall)

#Berechne den Durchschnittswert dieser Zufallszahlen
durchsch = np.mean(zufall)
print(durchsch)

#Finde das Maximum und das Minimum in diesem Array

min = np.min(zufall)
max = np.max(zufall)
print(min)
print(max)

#Erzeuge einen neuen Array, der nur Zahlen enthält, die größer als der Durchschnittswert sind.

gadurchsch = zufall[zufall > durchsch]
print(gadurchsch)

#Sortiere diesen neuen Array in aufsteigender Reihenfolge
sortiert = np.sort(gadurchsch)
print(sortiert)