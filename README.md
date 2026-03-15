# Sistema de Ecuaciones 3x3 Solver

<div align="center">

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![NumPy](https://img.shields.io/badge/NumPy-1.21+-green?style=for-the-badge&logo=numpy)
![License](https://img.shields.io/badge/license-MIT-orange?style=for-the-badge)
![Version](https://img.shields.io/badge/version-1.0.0-brightgreen?style=for-the-badge)

### Resuelve sistemas de 3 ecuaciones lineales con 3 incognitas
*Dos metodos: Regla de Cramer y Eliminacion Gaussiana*

</div>


---

## Caracteristicas

### Metodos de Solucion
- **Regla de Cramer** - Calculo mediante determinantes
- **Eliminacion Gaussiana** - Con pivoteo parcial para estabilidad numerica

### Formatos de Entrada
- **Manual** - Ingreso ecuacion por ecuacion
- **Matricial** - Formato de matriz aumentada
- **Ejemplo** - Sistema predefinido para pruebas

### Visualización de Resultados
- Formato decimal con 6 decimales
- Formato fraccionario exacto
- Verificacion automatica de soluciones
- Exportacion a archivo de texto

### Manejo de Errores
- Deteccion de sistemas singulares
- Pivoteo parcial para evitar inestabilidad numerica
- Mensajes claros de error

---

## Requisitos

- **Python** 3.6 o superior
- **NumPy** 1.21 o superior
- **Sistema Operativo**: Windows, Linux, o macOS

---

## Instalación

### Método 1: Clonar con Git

Clona el repositorio
```bash
git clone https://github.com/Jorge-Canales/SistemaDeEcuaciones.git
```

Entra al directorio
```bash
cd SistemaDeEcuaciones
```

Instala las dependencias
```bash
pip install numpy
```

Ejecuta el programa
```bash
python sistema_ecuaciones.py
```

### Método 2: Descarga Directa
Ve a https://github.com/Jorge-Canales/SistemaDeEcuaciones

Haz clic en "Code" y selecciona "Download ZIP"

Extrae el archivo ZIP

Abre una terminal en la carpeta extraida

Ejecuta:

```bash
pip install numpy
python sistema_ecuaciones.py
```

## Como Usar
### Menú Principal
Al ejecutar el programa, verás las siguientes opciones:

```text
OPCIONES DE INGRESO:
   1. Ingreso manual de ecuaciones
   2. Ingreso en formato matricial
   3. Usar sistema de ejemplo
   4. Salir
```

### Opción 1: Ingreso Manual
Ingresa los coeficientes uno por uno:

```text
Ecuacion 1:
   Formato: ax + by + cz = d
   Coeficiente de x: 2
   Coeficiente de y: 3
   Coeficiente de z: -1
   Termino independiente (d): 5
```

### Opción 2: Formato Matricial
Ingresa la matriz aumentada en formato [a b c | d]:

```text
Fila 1: 2 3 -1 | 5
Fila 2: 1 -2 1 | 3
Fila 3: 3 1 -2 | 0
```

### Opción 3: Sistema de Ejemplo
Carga automaticamente el sistema:

```text
2x + 3y -  z =  5
 x - 2y +  z =  3
3x +  y - 2z =  0
```

### Selección de Método
Después de ingresar los datos, elige el metodo con el que desea resolverlo y obtendrás las repsuestas:

```text
METODO DE SOLUCION:
   1. Regla de Cramer
   2. Eliminacion Gaussiana
   3. Ambos metodos
```
