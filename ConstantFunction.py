import math



#(O) 1
numbers = [1,2,3,4,5] # Declara el arreglo

n = len(numbers) # calculamos el tamaño del arreglo o el numero de datos

result = f"Este seria el tiempo de ejecucción O(1) es igual a 5 ya que la funcion es f(n) = 5"

print(result) # Este seria el tiempo de ejecución


# O(log(n))
result = F"Este seria el tiempo de ejecucción O(log(n)) es igual a {math.log2(n)}" # Halla el tiempo de ejecución 

print(result) # Mostrar el tiempo de ejecución


# O(n)
result =  F"Este seria el tiempo de ejecucción O(n) es igual a {2*(n)}" # Halla el tiempo de ejecución 

print(result) # Mostrar el tiempo de ejecución

#O(n^2)
result =  F"Este seria el tiempo de ejecucción O(n^2)  es igual a  {pow(n,2)}"

print(result) # Mostrar el tiempo de ejecución





