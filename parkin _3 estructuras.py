"""
simulacion de un sistema de gestion de parking en donde se registran entradas y salidas
IA utilizada: Geminis 3.1 PRO
"""

import datetime
import os

autos_estacionados = {} # diccionario: placa -> [hora_entrada, modelo, color]
historial_ventas = [] # lista de tuplas inmutables: (placa, minutos_totales, total_pagar)

tarifa_por_minuto = 0.10

while True:

    print("\n| 1. Entrada \n| 2. Salida \n| 3. Cerrar\n| 4. acceder al menu de administracion")
    opcion = input("Elige una opcion: ")
    os.system("cls")

    match opcion:
        case '1':
            placa_vehiculo = input("Ingresa la placa: ").upper() # guarda la placa en mayusculas
            modelo_vehiculo = input("Ingrese el modelo: ").lower()
            color_vehiculo = input("Ingrese el color: ").lower()
            
            if placa_vehiculo in autos_estacionados: # si la placa del vehiculo ya esta adentro
                print(" El auto ya esta adentro.")
            else:
                hora_entrada = datetime.datetime.now()
                autos_estacionados[placa_vehiculo] = [hora_entrada, modelo_vehiculo, color_vehiculo]
                print(" Entrada registrada.")

        case '2':
            placa_vehiculo = input("Placa a retirar: ").upper() # guarda la placa en mayusculas
            
            if placa_vehiculo in autos_estacionados:
                hora_entrada = autos_estacionados[placa_vehiculo][0] # extrae la hora (posicion 0)
                hora_salida = datetime.datetime.now()
                
                minutos_totales = (hora_salida - hora_entrada).total_seconds() / 60
                print(f" Tiempo detectado: {round(minutos_totales, 2)} minutos.")
                
                if minutos_totales <= 1:
                    total_pagar = 0.00
                    print(" Tiempo gratuito (menos de 1 minuto). Salida gratis.")
                else:
                    total_pagar = minutos_totales * tarifa_por_minuto
                
                print(f" Total a pagar: ${total_pagar:.2f}")
                
                # guardamos el recibo como una tupla inmutable dentro de la lista
                registro_venta = (placa_vehiculo, minutos_totales, total_pagar)
                historial_ventas.append(registro_venta)
                
                del autos_estacionados[placa_vehiculo] # borra la placa del diccionario 
                
            else:
                print(" Placa no encontrada.")

        case '3':
            print("Cerrando sistema...")
            break

        case '4':
            print("| 1. para ver los vehiculos estacionados\n")
            print("| 2. para hacer informes y analisis de ventas (max/min de tiempos) \n")

            opci = input(" escriba su opcion: ")
            os.system("cls")
            match opci:
                
                case '1':
                    print("\n--- AUTOS ACTUALMENTE ESTACIONADOS ---")
            
                    if not autos_estacionados:
                        print("El estacionamiento esta vacio.")
                    else:
                        for placa, datos_auto in autos_estacionados.items():
                            hora = datos_auto[0].strftime('%H:%M:%S')
                            modelo = datos_auto[1].capitalize()
                            color = datos_auto[2].capitalize()
                    
                            print(f"Placa: {placa} | Auto: {modelo} {color} | Llegada: {hora}")

                case '2':
                    print("\n--- INFORME Y ANALISIS DE VENTAS ---")
                    
                    if not historial_ventas:
                        print("Aun no se han registrado salidas ni cobros.")
                    else:
                        dinero_total = 0.0
                        tiempo_max = historial_ventas[0][1]
                        placa_max = historial_ventas[0][0]
                        tiempo_min = historial_ventas[0][1]
                        placa_min = historial_ventas[0][0]
                        
                        # desempaquetamos cada tupla directamente en tres variables
                        for placa_actual, minutos_actual, pago_actual in historial_ventas:
                            dinero_total = dinero_total + pago_actual
                            
                            if minutos_actual > tiempo_max:
                                tiempo_max = minutos_actual
                                placa_max = placa_actual
                                
                            if minutos_actual < tiempo_min:
                                tiempo_min = minutos_actual
                                placa_min = placa_actual
                        
                        print(f"Total de autos cobrados: {len(historial_ventas)}")
                        print(f"Dinero total recaudado: ${dinero_total:.2f}")
                        print(f"Tiempo maximo de estadia: {round(tiempo_max, 2)} min (Placa: {placa_max})")
                        print(f"Tiempo minimo de estadia: {round(tiempo_min, 2)} min (Placa: {placa_min})")

                case _:
                    print("adios")

        case _:
            print(" Opcion no valida. Intenta de nuevo.")