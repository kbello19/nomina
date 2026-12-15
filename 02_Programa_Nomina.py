# Actividad 3.4 - Modulo de nomina TransCaribeCol
# Autora: Kerlys Bello Domecht - SENA Grupo 3 Manana

# ---------------- constantes (reglas de la guia) ----------------
VALOR_HORA_ADMIN = 20000
VALOR_HORA_EXTRA = 25000
VALOR_HORA_OPERATIVO = 40000
IBC_OPERATIVO = 0.40
SALUD_OPERATIVO = 0.125
PENSION_OPERATIVO = 0.16

# horas mensuales y ARL de cada cargo operativo
CARGOS = {
    "1": ["Conductor", 160, 0.01044],
    "2": ["Oficios Generales", 100, 0.00522],
    "3": ["Vigilancia", 336, 0.0435],
}
ARL_ADMIN = 0.00522

# SUPUESTOS DE TRABAJO (la guia no los da, quedan pendientes de confirmar):
# administrativo: salud 4 % y pension 4 % que descuenta el trabajador
SALUD_ADMIN = 0.04
PENSION_ADMIN = 0.04

ARCHIVO = "03_Registros_Nomina.txt"

# matriz donde se guardan los registros
# cada fila: [nombre, tipo, cargo, HT, salario, HE, TPHE, salud, pension, arl, total]
nomina = []


def leer_entero(mensaje, minimo, maximo):
    while True:
        dato = input(mensaje)
        if dato.isdigit() and minimo <= int(dato) <= maximo:
            return int(dato)
        print(f"   Dato no valido. Escriba un numero entre {minimo} y {maximo}.")


def leer_nombre():
    while True:
        nombre = input("Nombre del trabajador: ").strip()
        if len(nombre) >= 3 and not nombre.isdigit():
            return nombre
        print("   El nombre debe tener al menos 3 letras.")


def calcular_administrativo(nombre, horas, horas_extra):
    salario = horas * VALOR_HORA_ADMIN
    tphe = horas_extra * VALOR_HORA_EXTRA
    devengado = salario + tphe
    salud = devengado * SALUD_ADMIN
    pension = devengado * PENSION_ADMIN
    arl = devengado * ARL_ADMIN          # la paga la empresa, no se descuenta
    total = devengado - salud - pension
    return [nombre, "Administrativo", "Administrativo", horas, salario,
            horas_extra, tphe, salud, pension, arl, total]


def calcular_operativo(nombre, codigo_cargo):
    cargo, horas, porcentaje_arl = CARGOS[codigo_cargo]
    salario = horas * VALOR_HORA_OPERATIVO
    ibc = salario * IBC_OPERATIVO
    salud = ibc * SALUD_OPERATIVO
    pension = ibc * PENSION_OPERATIVO
    arl = ibc * porcentaje_arl
    total = salario - salud - pension - arl
    return [nombre, "Operativo", cargo, horas, salario, 0, 0,
            salud, pension, arl, total]


def mostrar_comprobante(r):
    print("\n========== COMPROBANTE DE PAGO ==========")
    print("TransCaribeCol S.C.A.")
    print(f"Trabajador:        {r[0]}")
    print(f"Tipo / cargo:      {r[1]} / {r[2]}")
    print(f"Horas trabajadas:  {r[3]}")
    print(f"Salario basico:    ${r[4]:,.0f}")
    if r[1] == "Administrativo":
        print(f"Horas extra:       {r[5]}  -> ${r[6]:,.0f}")
    print(f"Salud:            -${r[7]:,.0f}")
    print(f"Pension:          -${r[8]:,.0f}")
    if r[1] == "Operativo":
        print(f"ARL:              -${r[9]:,.0f}")
    else:
        print(f"ARL (la paga la empresa): ${r[9]:,.0f}")
    print(f"TOTAL A PAGAR:     ${r[10]:,.0f}")
    print("=========================================\n")


def registrar():
    nombre = leer_nombre()
    print("Tipo de trabajador: 1. Administrativo  2. Operativo")
    tipo = leer_entero("Opcion: ", 1, 2)
    if tipo == 1:
        horas = leer_entero("Horas trabajadas en el mes: ", 1, 300)
        horas_extra = leer_entero("Horas extra (0 si no tiene): ", 0, 100)
        registro = calcular_administrativo(nombre, horas, horas_extra)
    else:
        print("Cargo: 1. Conductor  2. Oficios Generales  3. Vigilancia")
        codigo = str(leer_entero("Opcion: ", 1, 3))
        registro = calcular_operativo(nombre, codigo)
    nomina.append(registro)
    mostrar_comprobante(registro)


def ver_registros():
    if len(nomina) == 0:
        print("\nNo hay trabajadores registrados.\n")
        return
    print(f"\n{'Nombre':<20}{'Tipo':<16}{'Cargo':<19}{'Total a pagar':>15}")
    for r in nomina:
        print(f"{r[0]:<20}{r[1]:<16}{r[2]:<19}{'$' + format(r[10], ',.0f'):>15}")
    print()


def guardar_txt():
    if len(nomina) == 0:
        print("\nNo hay registros para guardar.\n")
        return
    archivo = open(ARCHIVO, "w", encoding="utf-8")
    archivo.write("Nombre;Tipo;Cargo;HT;Salario;HE;TPHE;Salud;Pension;ARL;Total a pagar\n")
    for r in nomina:
        fila = [r[0], r[1], r[2], str(r[3]), f"{r[4]:.0f}", str(r[5]), f"{r[6]:.0f}",
                f"{r[7]:.0f}", f"{r[8]:.0f}", f"{r[9]:.0f}", f"{r[10]:.0f}"]
        archivo.write(";".join(fila) + "\n")
    archivo.close()
    print(f"\nSe guardaron {len(nomina)} registros en {ARCHIVO}\n")


def leer_txt():
    try:
        archivo = open(ARCHIVO, "r", encoding="utf-8")
    except FileNotFoundError:
        print("\nTodavia no existe el archivo. Primero guarde los registros.\n")
        return
    print(f"\n--- Contenido de {ARCHIVO} ---")
    for linea in archivo:
        print(linea.strip().replace(";", " | "))
    archivo.close()
    print()


def menu():
    while True:
        print("====== NOMINA TRANSCARIBECOL ======")
        print("1. Registrar trabajador y calcular pago")
        print("2. Ver trabajadores registrados")
        print("3. Guardar registros en archivo TXT")
        print("4. Leer archivo TXT")
        print("5. Salir")
        opcion = leer_entero("Elija una opcion: ", 1, 5)
        if opcion == 1:
            registrar()
        elif opcion == 2:
            ver_registros()
        elif opcion == 3:
            guardar_txt()
        elif opcion == 4:
            leer_txt()
        else:
            print("Hasta luego.")
            break


if __name__ == "__main__":
    menu()
