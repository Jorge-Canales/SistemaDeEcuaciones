#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
SISTEMA DE ECUACIONES 3x3 SOLVER
Resuelve sistemas de tres ecuaciones lineales con tres incognitas
Metodos: Regla de Cramer y Eliminacion Gaussiana
"""

import numpy as np
from fractions import Fraction
import sys

class SistemaEcuaciones3x3:
    """
    Clase para resolver sistemas de ecuaciones 3x3
    """
    
    def __init__(self):
        self.coeficientes = None
        self.terminos_independientes = None
        self.soluciones = None
        
    def titulo(self):
        """Muestra un titulo atractivo"""
        print("\n" + "="*60)
        print(" SISTEMA DE ECUACIONES 3x3 SOLVER ".center(60))
        print("="*60)
        print(" Resuelve sistemas de 3 ecuaciones con 3 incognitas".center(60))
        print(" Metodos: Regla de Cramer | Eliminacion Gaussiana".center(60))
        print("="*60 + "\n")
    
    def ingresar_ecuaciones_manual(self):
        """
        Metodo 1: Ingreso manual de ecuaciones
        """
        print("\nINGRESO MANUAL DE ECUACIONES")
        print("-" * 40)
        
        self.coeficientes = []
        self.terminos_independientes = []
        
        for i in range(1, 4):
            print(f"\nEcuacion {i}:")
            print("   Formato: ax + by + cz = d")
            
            fila = []
            for j, var in enumerate(['x', 'y', 'z']):
                while True:
                    try:
                        coef = float(input(f"   Coeficiente de {var}: "))
                        fila.append(coef)
                        break
                    except ValueError:
                        print("   Error: Ingresa un numero valido")
            
            while True:
                try:
                    d = float(input(f"   Termino independiente (d): "))
                    self.terminos_independientes.append(d)
                    break
                except ValueError:
                    print("   Error: Ingresa un numero valido")
            
            self.coeficientes.append(fila)
        
        self.coeficientes = np.array(self.coeficientes)
        self.terminos_independientes = np.array(self.terminos_independientes)
    
    def ingresar_ecuaciones_matricial(self):
        """
        Metodo 2: Ingreso en formato matricial
        """
        print("\nINGRESO EN FORMATO MATRICIAL")
        print("-" * 40)
        print("Matriz de coeficientes [A] | Vector de terminos [B]")
        print("Formato: [a11 a12 a13 | b1]")
        print("         [a21 a22 a23 | b2]")
        print("         [a31 a32 a33 | b3]")
        print("\nEjemplo: 2 3 -1 | 5")
        print("         1 -2 1 | 3")
        print("         3 1 -2 | 0\n")
        
        self.coeficientes = []
        self.terminos_independientes = []
        
        for i in range(1, 4):
            while True:
                try:
                    entrada = input(f"Fila {i}: ").strip()
                    partes = entrada.split('|')
                    
                    if len(partes) != 2:
                        print("Error: Debe incluir '|' para separar coeficientes y termino independiente")
                        continue
                    
                    coefs = [float(x) for x in partes[0].split()]
                    if len(coefs) != 3:
                        print("Error: Debe tener 3 coeficientes")
                        continue
                    
                    b = float(partes[1].strip())
                    
                    self.coeficientes.append(coefs)
                    self.terminos_independientes.append(b)
                    break
                    
                except ValueError:
                    print("Error: Ingresa numeros validos")
                except Exception as e:
                    print(f"Error: {e}")
        
        self.coeficientes = np.array(self.coeficientes)
        self.terminos_independientes = np.array(self.terminos_independientes)
    
    def mostrar_ecuaciones(self):
        """
        Muestra las ecuaciones ingresadas
        """
        print("\nECUACIONES INGRESADAS:")
        print("-" * 40)
        
        for i in range(3):
            ecuacion = ""
            for j, coef in enumerate(self.coeficientes[i]):
                var = ['x', 'y', 'z'][j]
                if j == 0:
                    ecuacion += f"{coef:.2f}{var} "
                else:
                    signo = "+" if coef >= 0 else ""
                    ecuacion += f"{signo} {coef:.2f}{var} "
            
            ecuacion += f"= {self.terminos_independientes[i]:.2f}"
            print(f"E{i+1}: {ecuacion}")
    
    def resolver_cramer(self):
        """
        Resuelve usando la Regla de Cramer
        """
        print("\nMETODO: REGLA DE CRAMER")
        print("-" * 40)
        
        A = self.coeficientes
        B = self.terminos_independientes
        
        # Calcular determinante principal
        det_A = np.linalg.det(A)
        
        print(f"Determinante principal (Δ): {det_A:.4f}")
        
        if abs(det_A) < 1e-10:
            print("El determinante es cero. El sistema podria no tener solucion unica.")
            return self.resolver_gaussiana()  # Intentar con otro metodo
        
        # Calcular determinantes para cada variable
        soluciones = []
        variables = ['x', 'y', 'z']
        
        for i in range(3):
            A_i = A.copy()
            A_i[:, i] = B
            det_i = np.linalg.det(A_i)
            valor = det_i / det_A
            soluciones.append(valor)
            print(f"Δ{variables[i]}: {det_i:.4f} → {variables[i]} = {valor:.4f}")
        
        self.soluciones = soluciones
        return soluciones
    
    def resolver_gaussiana(self):
        """
        Resuelve usando Eliminacion Gaussiana
        """
        print("\nMETODO: ELIMINACION GAUSSIANA")
        print("-" * 40)
        
        # Crear matriz aumentada
        A = self.coeficientes.copy()
        B = self.terminos_independientes.copy()
        
        # Mostrar matriz inicial
        print("Matriz aumentada inicial:")
        for i in range(3):
            print(f"[{A[i][0]:8.2f} {A[i][1]:8.2f} {A[i][2]:8.2f} | {B[i]:8.2f}]")
        
        # Eliminacion hacia adelante
        n = len(B)
        
        for i in range(n):
            # Pivoteo parcial
            max_row = i + np.argmax(np.abs(A[i:, i]))
            if max_row != i:
                A[[i, max_row]] = A[[max_row, i]]
                B[[i, max_row]] = B[[max_row, i]]
                print(f"\nPivoteo: intercambiando fila {i+1} con fila {max_row+1}")
            
            pivot = A[i, i]
            if abs(pivot) < 1e-10:
                print("Pivote cercano a cero. El sistema podria ser singular.")
                return None
            
            # Normalizar fila i
            A[i] = A[i] / pivot
            B[i] = B[i] / pivot
            
            # Eliminar columna i en filas inferiores
            for j in range(i + 1, n):
                factor = A[j, i]
                if abs(factor) > 1e-10:
                    A[j] = A[j] - factor * A[i]
                    B[j] = B[j] - factor * B[i]
        
        # Sustitucion hacia atras
        x = np.zeros(n)
        for i in range(n - 1, -1, -1):
            x[i] = B[i] - np.sum(A[i, i+1:] * x[i+1:])
        
        # Mostrar proceso
        print("\nMatriz despues de eliminacion:")
        for i in range(3):
            print(f"[{A[i][0]:8.2f} {A[i][1]:8.2f} {A[i][2]:8.2f} | {B[i]:8.2f}]")
        
        print(f"\nSoluciones:")
        for i, var in enumerate(['x', 'y', 'z']):
            print(f"{var} = {x[i]:.4f}")
        
        self.soluciones = x
        return x
    
    def mostrar_soluciones(self):
        """
        Muestra las soluciones de forma atractiva
        """
        if self.soluciones is None:
            print("\nNo hay soluciones para mostrar")
            return
        
        print("\n" + "="*50)
        print("SOLUCIONES DEL SISTEMA".center(50))
        print("="*50)
        
        # Version decimal
        print("\nFormato decimal:")
        for i, (var, val) in enumerate(zip(['x', 'y', 'z'], self.soluciones)):
            print(f"   {var} = {val:.6f}")
        
        # Version fraccionaria
        print("\nFormato fraccionario:")
        for i, (var, val) in enumerate(zip(['x', 'y', 'z'], self.soluciones)):
            frac = Fraction(val).limit_denominator()
            print(f"   {var} = {frac}")
        
        # Verificacion
        print("\nVERIFICACION:")
        print("-" * 30)
        for i in range(3):
            resultado = sum(self.coeficientes[i][j] * self.soluciones[j] for j in range(3))
            esperado = self.terminos_independientes[i]
            diferencia = abs(resultado - esperado)
            
            print(f"Ecuacion {i+1}: {resultado:.6f} ≈ {esperado:.6f} ", end="")
            if diferencia < 1e-6:
                print("OK")
            else:
                print("ERROR")
        
        print("="*50)
    
    def guardar_resultados(self, filename="resultados_sistema.txt"):
        """
        Guarda los resultados en un archivo
        """
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("="*60 + "\n")
                f.write("RESULTADOS DEL SISTEMA DE ECUACIONES 3x3\n")
                f.write("="*60 + "\n\n")
                
                f.write("ECUACIONES:\n")
                for i in range(3):
                    ecuacion = ""
                    for j, coef in enumerate(self.coeficientes[i]):
                        var = ['x', 'y', 'z'][j]
                        if j == 0:
                            ecuacion += f"{coef:.4f}{var} "
                        else:
                            signo = "+" if coef >= 0 else ""
                            ecuacion += f"{signo} {coef:.4f}{var} "
                    ecuacion += f"= {self.terminos_independientes[i]:.4f}"
                    f.write(f"E{i+1}: {ecuacion}\n")
                
                f.write("\nSOLUCIONES:\n")
                for i, (var, val) in enumerate(zip(['x', 'y', 'z'], self.soluciones)):
                    frac = Fraction(val).limit_denominator()
                    f.write(f"{var} = {val:.6f} = {frac}\n")
                
                f.write(f"\nArchivo generado: {filename}\n")
            
            print(f"\nResultados guardados en '{filename}'")
            
        except Exception as e:
            print(f"Error al guardar archivo: {e}")
    
    def menu_principal(self):
        """
        Menu interactivo principal
        """
        while True:
            self.titulo()
            
            print("OPCIONES DE INGRESO:")
            print("   1. Ingreso manual de ecuaciones")
            print("   2. Ingreso en formato matricial")
            print("   3. Usar sistema de ejemplo")
            print("   4. Salir")
            
            opcion = input("\nSelecciona una opcion (1-4): ").strip()
            
            if opcion == '1':
                self.ingresar_ecuaciones_manual()
            elif opcion == '2':
                self.ingresar_ecuaciones_matricial()
            elif opcion == '3':
                self.sistema_ejemplo()
            elif opcion == '4':
                print("\n¡Hasta luego!")
                sys.exit(0)
            else:
                print("Opcion no valida")
                continue
            
            # Mostrar ecuaciones y resolver
            self.mostrar_ecuaciones()
            
            print("\nMETODO DE SOLUCION:")
            print("   1. Regla de Cramer")
            print("   2. Eliminacion Gaussiana")
            print("   3. Ambos metodos")
            
            metodo = input("Selecciona metodo (1-3): ").strip()
            
            if metodo == '1':
                self.resolver_cramer()
            elif metodo == '2':
                self.resolver_gaussiana()
            elif metodo == '3':
                self.resolver_cramer()
                self.resolver_gaussiana()
            else:
                print("Opcion no valida, usando Cramer por defecto")
                self.resolver_cramer()
            
            self.mostrar_soluciones()
            
            # Opcion de guardar
            guardar = input("\nGuardar resultados en archivo? (s/n): ").strip().lower()
            if guardar == 's':
                self.guardar_resultados()
            
            input("\nPresiona Enter para continuar...")
    
    def sistema_ejemplo(self):
        """
        Sistema de ejemplo para probar
        """
        print("\nSISTEMA DE EJEMPLO:")
        print("-" * 40)
        print("2x + 3y -  z =  5")
        print(" x - 2y +  z =  3")
        print("3x +  y - 2z =  0")
        
        self.coeficientes = np.array([
            [2.0, 3.0, -1.0],
            [1.0, -2.0, 1.0],
            [3.0, 1.0, -2.0]
        ])
        
        self.terminos_independientes = np.array([5.0, 3.0, 0.0])

def main():
    """
    Funcion principal
    """
    # Verificar si numpy esta instalado
    try:
        import numpy
    except ImportError:
        print("Error: NumPy no esta instalado")
        print("Instalalo usando: pip install numpy")
        sys.exit(1)
    
    # Crear instancia y ejecutar
    solver = SistemaEcuaciones3x3()
    
    try:
        solver.menu_principal()
    except KeyboardInterrupt:
        print("\n\nPrograma terminado por el usuario")
    except Exception as e:
        print(f"\nError inesperado: {e}")
        print("Por favor, reporta este error")

if __name__ == "__main__":
    main()