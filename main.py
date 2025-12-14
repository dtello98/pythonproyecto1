import os
from time import sleep
"""
PROYECTO 1 : CRUD DE EMPRESAS
NOMBRE : DIEGO TELLO
"""

dic_empresas = {
    '100':{
        'razon_social':'TECSUP',
        'direccion' : 'CALLE PERU 123'
    }
}

ANCHO = 50

while(True):
    os.system("clear")
    print(" " * 10 + "GESTIÓN DE EMPRESAS")
    print("="*ANCHO)
    print("""
         [1] REGISTRAR EMPRESA
         [2] MOSTRAR EMPRESAS
         [3] ACTUALIZAR EMPRESA
         [4] ELIMINAR EMPRESA
         [5] SALIR
          """)
    print("=" * ANCHO)
    opcion = int(input('INGRESE OPCIÓN : '))
    os.system("clear")
    if opcion == 1:
        print("=" * ANCHO)
        print(" " * 10 + "REGISTRAR EMPRESA")
        print("=" * ANCHO)

        RUC = input("Ingrese RUC: ")
        razon_social = input("Ingrese Razon Social: ")
        direccion = input("Ingrese Direccion: ")
        dic_nueva_empresa = {
            'razon_social': razon_social,
            'direccion': direccion
        }
        dic_empresas[RUC] = dic_nueva_empresa
        print("Empresa registrada existosamente") 

    elif opcion == 2:
        print("=" * ANCHO)
        print(" " * 10 + "MOSTRAR EMPRESA")
        print("=" * ANCHO)
        for RUC,info in dic_empresas.items():
            print(f"RUC : {RUC}")
            print(f"Razon Social : {info['razon_social']}")
            print(f"Direccion : {info['direccion']}")
            print('*' * ANCHO)

    elif opcion == 3:
        print("=" * ANCHO)
        print(" " * 10 + "ACTUALIZAR  EMPRESA")
        print("=" * ANCHO)
        RUC = input("Ingrese el RUC de la empresa a actualizar : ")
        if RUC in dic_empresas:
            print(f"Empresa Encontrada : {dic_empresas[RUC]['razon_social']}")
            nueva_empresa = input(f"NUEVA RAZON SOCIAL({dic_empresas[RUC]['razon_social']}) : ")
            nueva_direccion = input(f"NUEVA DIRECCION({dic_empresas[RUC]['direccion']}) : ")
            if nueva_empresa:
                dic_empresas[RUC]['razon_social'] = nueva_empresa
            if nueva_direccion:
                dic_empresas[RUC]['direccion'] = nueva_direccion
            print("EMPRESA ACTUALIZADA EXITOSAMENTE!!!")
        else:
            print('No se econtro la empresa para el RUC ingresado')

    elif opcion == 4:
        print("=" * ANCHO)
        print(" " * 10 + "ELIMINAR EMPRESA")
        print("=" * ANCHO)
        
        RUC = input("Ingrese el RUC de la empresa a actualizar : ")
        if RUC in dic_empresas:
            del dic_empresas[RUC]
            print('EMPRESA ELIMINADA EXITOSAMENTE')
        else:
            print('No se econtro la empresa para el RUC ingresado')

    elif opcion == 5:
        print("=" * ANCHO)
        print(" " * 10 + "SALIENDO DEL PROGRAMA")
        print("=" * ANCHO)
        sleep(2)
        break
    
    else:
        
        print("OPCION NO VALIDA... REGRESANDO AL MENU")
        sleep(2)