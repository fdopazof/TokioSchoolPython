1. #### **lista Colecciones**

Lista\[]: Mutables. Para colecciones de items que pueden necesitar cambiarse

##### frutas\_lista = \["Manzana", "Banana", "Cereza"]

se pueden modificar a gusto

tienen diferentes funciones 

* &#x09;append():añade al final
* &#x09;insert():inserta en una posición 
* &#x09;remove():Elimina por valor
* &#x09;pop():elimina por índice

  * &#x09;sort():Ordena la lista
  * sum()





#### **2. Tuplas**

**tuplas():Inmutables. Para datos fijos, garantizando que permanezcan constantes** 

##### verduras\_tupla = ("Zanahoria", "Lechuga", "Tomate")

Las tuplas son inmutables, no se pueden modificar ni borrar



#### **3. Conjuntos o Sets**

* **Colección desordenada de elementos únicos.** 
* **Los duplicados los eliminan.**
* **Los datos no están ordenados y tampoco es indexable**
* **Se crean con llaves{} o set()**

##### set = {"Rojo", "Verde", "Azul"}

ejemplo: \[1,,2,2,3,3,3,4,4,4,4] ---> set(\[1,,2,2,3,3,3,4,4,4,4]) ---> {1,2,3,4}

tienen diferentes funciones 

* &#x09;Union(|):Todos los elementos
* &#x09;Interseccion(\&): Elementos comunes.
* &#x09;Diferencia(-):Elementos solo en el primero
* &#x09;Dif Simetrica(^):Elementos no comunes



#### **4. Diccionarios**

**Es como una agenda de contacto**

##### persona dic = {"Nombre": "Francisco", "Ciudad": "Marín", "Curso": "Python"}

tienen manipulación dinámica



Original             Modificar            Añadir                             Eliminar  					      

persona={"edad":28}->persona={"edad":29}->persona=\["profesión"]:"developer"->del persona\["edad"]





### ***Conclusion:***

* Necesito cambiar los datos mas adelante -----> Lista
* los datos tienen que ser una constante que no se pueda alterar  -----> Tupla
* Solo nos interesa los elementos únicos que no hayan duplicados  -----> Conjunto
* Necesitamos una agenda para buscar por un identificador  -----> Diccionario

