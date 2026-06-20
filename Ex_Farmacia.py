

def mostrar_menu():
    print("\n========== SISTEMA DE FARMACIA ==========")
    print("1. Registrar medicamento")
    print("2. Listar medicamentos")
    print("3. Buscar medicamento por código")
    print("4. Actualizar medicamento")
    print("5. Cambiar estado del medicamento")
    print("6. Registrar ingreso de stock")
    print("7. Registrar venta")
    print("8. Calcular valor total del inventario")
    print("9. Mostrar medicamentos con bajo stock")
    print("10. Mostrar resumen general")
    print("11. Salir")

def calcular_total_venta(cantidad, precio):
    return cantidad * precio

def calcular_valor_stock(cantidad, precio):
    return cantidad * precio

def calcular_total_vendido(ventas):
    total = 0
    for venta in ventas:
        total += venta["total"]
    return total

def generar_codigo(medicamentos):
    return f"M{len(medicamentos) + 1:03}"

def buscar_medicamento(medicamentos, codigo):
    for medicamento in medicamentos:
        if medicamento["codigo"] == codigo:
            return medicamento
    return None

def registrar_medicamento(medicamentos):

    codigo = generar_codigo(medicamentos)

    print("Código generado:", codigo)

    nombre = input("Nombre: ").strip()

    if nombre == "":
        print("Error: El nombre no puede estar vacío.")
        return

    laboratorio = input("Laboratorio: ").strip()
    categoria = input("Categoría: ").strip()

    try:
        cantidad = int(input("Cantidad inicial: "))

        if cantidad < 0:
            print("La cantidad no puede ser negativa.")
            return

        precio = float(input("Precio unitario: "))

        if precio <= 0:
            print("El precio debe ser mayor a 0.")
            return

        stock_minimo = int(input("Stock mínimo: "))

        if stock_minimo < 0:
            print("El stock mínimo no puede ser negativo.")
            return

    except ValueError:
        print("Ingrese datos numéricos válidos.")
        return

    fecha_vencimiento = input("Fecha de vencimiento: ")

    medicamento = {
    "codigo": codigo,

    "datos": {
        "nombre": nombre,
        "laboratorio": laboratorio,
        "categoria": categoria
    },

    "stock": {
        "cantidad": cantidad,
        "precio_unitario": precio,
        "fecha_vencimiento": fecha_vencimiento,
        "stock_minimo": stock_minimo
    },

    "historial": {
        "ingresos": [],
        "ventas": []
    },

    "estado": "Activo"
}

    medicamentos.append(medicamento)

    print("Medicamento registrado correctamente.")



def listar_medicamentos(medicamentos):

    if len(medicamentos) == 0:
        print("No existen medicamentos registrados.")
        return

    print("\n========== LISTA DE MEDICAMENTOS ==========")

    for medicamento in medicamentos:

        print("\nCódigo:", medicamento["codigo"])
        print("Nombre:", medicamento["datos"]["nombre"])
        print("Laboratorio:", medicamento["datos"]["laboratorio"])
        print("Categoría:", medicamento["datos"]["categoria"])
        print("Cantidad:", medicamento["stock"]["cantidad"])
        print("Precio:", medicamento["stock"]["precio_unitario"])
        print("Estado:", medicamento["estado"])


def buscar_medicamento_por_codigo(medicamentos):

    if len(medicamentos) == 0:
        print("No existen medicamentos.")
        return

    codigo = input("Ingrese código: ")

    medicamento = buscar_medicamento(medicamentos, codigo)

    if medicamento is None:
        print("Medicamento no encontrado.")
        return

    print("\n========== REPORTE INDIVIDUAL ==========")

    print("Código:", medicamento["codigo"])
    print("Nombre:", medicamento["datos"]["nombre"])
    print("Laboratorio:", medicamento["datos"]["laboratorio"])
    print("Categoría:", medicamento["datos"]["categoria"])

    print("\n--- STOCK ---")
    print("Cantidad:", medicamento["stock"]["cantidad"])
    print("Precio:", medicamento["stock"]["precio_unitario"])
    print("Fecha Vencimiento:",
          medicamento["stock"]["fecha_vencimiento"])
    print("Stock mínimo:",
          medicamento["stock"]["stock_minimo"])

    valor_stock = calcular_valor_stock(
        medicamento["stock"]["cantidad"],
        medicamento["stock"]["precio_unitario"]
    )

    print("Valor del stock:", valor_stock, "Bs")

    print("\n--- INGRESOS ---")

    if len(medicamento["ingresos"]) == 0:
        print("Sin ingresos.")
    else:
        for ingreso in medicamento["historial"]["ingresos"]:
            print(
                ingreso["fecha"],
                "-",
                ingreso["cantidad"],
                "unidades",
                "-",
                ingreso["proveedor"]
            )

    print("\n--- VENTAS ---")

    if len(medicamento["ventas"]) == 0:
        print("Sin ventas.")
    else:
        for venta in medicamento["historial"]["ventas"]:
            print(
                venta["fecha"],
                "-",
                venta["cantidad"],
                "unidades",
                "-",
                venta["total"],
                "Bs"
            )

    print(
        "\nTotal vendido:",
        calcular_total_vendido(
            medicamento["historial"]["ventas"]),
        "Bs"
    )

    print("Estado:", medicamento["estado"])


def actualizar_medicamento(medicamentos):

    codigo = input("Código: ")

    medicamento = buscar_medicamento(medicamentos, codigo)

    if medicamento is None:
        print("Medicamento no encontrado.")
        return

    print("\n1. Nombre")
    print("2. Laboratorio")
    print("3. Categoría")
    print("4. Precio")

    opcion = input("Seleccione: ")

    if opcion == "1":

        nombre = input("Nuevo nombre: ").strip()

        if nombre == "":
            print("Nombre inválido.")
            return

        medicamento["datos"]["nombre"] = nombre

    elif opcion == "2":

        laboratorio = input("Nuevo laboratorio: ").strip()

        if laboratorio == "":
            print("Laboratorio inválido.")
            return

        medicamento["datos"]["laboratorio"] = laboratorio

    elif opcion == "3":

        categoria = input("Nueva categoría: ").strip()

        if categoria == "":
            print("Categoría inválida.")
            return

        medicamento["datos"]["categoria"] = categoria

    elif opcion == "4":

        try:
            precio = float(input("Nuevo precio: "))

            if precio <= 0:
                print("Precio inválido.")
                return

            medicamento["stock"]["precio_unitario"] = precio

        except ValueError:
            print("Dato inválido.")
            return

    else:
        print("Opción incorrecta.")
        return

    print("Información actualizada.")

def cambiar_estado(medicamentos):

    codigo = input("Código: ")

    medicamento = buscar_medicamento(medicamentos, codigo)

    if medicamento is None:
        print("Medicamento no encontrado.")
        return

    if medicamento["estado"] == "Activo":
        medicamento["estado"] = "Inactivo"
    else:
        medicamento["estado"] = "Activo"

    print("Nuevo estado:", medicamento["estado"])


def registrar_ingreso(medicamentos):

    codigo = input("Código: ")

    medicamento = buscar_medicamento(medicamentos, codigo)

    if medicamento is None:
        print("Medicamento no encontrado.")
        return

    fecha = input("Fecha: ")

    try:
        cantidad = int(input("Cantidad: "))

        if cantidad <= 0:
            print("La cantidad debe ser mayor a 0.")
            return

    except ValueError:
        print("Dato inválido.")
        return

    proveedor = input("Proveedor: ")

    ingreso = {
        "fecha": fecha,
        "cantidad": cantidad,
        "proveedor": proveedor
    }

    medicamento["historial"]["ingresos"].append(ingreso)

    medicamento["stock"]["cantidad"] += cantidad

    print("Ingreso registrado correctamente.")



def registrar_venta(medicamentos):

    codigo = input("Código: ")

    medicamento = buscar_medicamento(medicamentos, codigo)

    if medicamento is None:
        print("Medicamento no encontrado.")
        return

    if medicamento["estado"] == "Inactivo":
        print("No se puede vender un medicamento inactivo.")
        return

    fecha = input("Fecha: ")

    try:
        cantidad = int(input("Cantidad vendida: "))

        if cantidad <= 0:
            print("Cantidad inválida.")
            return

    except ValueError:
        print("Dato inválido.")
        return

    if cantidad > medicamento["stock"]["cantidad"]:
        print("No existe stock suficiente.")
        return

    total = calcular_total_venta(
        cantidad,
        medicamento["stock"]["precio_unitario"]
    )

    venta = {
        "fecha": fecha,
        "cantidad": cantidad,
        "total": total
    }

    medicamento["historial"]["ventas"].append(venta)

    medicamento["stock"]["cantidad"] -= cantidad

    print("Venta realizada.")
    print("Total:", total, "Bs")



def calcular_valor_inventario(medicamentos):

    total = 0

    for medicamento in medicamentos:

        total += calcular_valor_stock(
            medicamento["stock"]["cantidad"],
            medicamento["stock"]["precio_unitario"]
        )

    print("Valor total del inventario:", total, "Bs")


def mostrar_bajo_stock(medicamentos):

    encontrado = False

    print("\n========== BAJO STOCK ==========")

    for medicamento in medicamentos:

        if medicamento["stock"]["cantidad"] <= medicamento["stock"]["stock_minimo"]:

            encontrado = True

            print(
                medicamento["codigo"],
                "-",
                medicamento["datos"]["nombre"],
                "-",
                medicamento["stock"]["cantidad"],
                "unidades"
            )

    if not encontrado:
        print("No existen medicamentos con bajo stock.")


def mostrar_resumen_general(medicamentos):

    if len(medicamentos) == 0:
        print("No existen medicamentos.")
        return

    total_vendido = 0
    valor_inventario = 0
    activos = 0

    mayor_venta = 0
    medicamento_mayor = ""

    for medicamento in medicamentos:

        vendido = calcular_total_vendido(medicamento["ventas"])

        total_vendido += vendido

        valor_inventario += calcular_valor_stock(
            medicamento["stock"]["cantidad"],
            medicamento["stock"]["precio_unitario"]
        )

        if medicamento["estado"] == "Activo":
            activos += 1

        if vendido > mayor_venta:
            mayor_venta = vendido
            medicamento_mayor = medicamento["datos"]["nombre"]

    print("\n========== RESUMEN GENERAL ==========")
    print("Cantidad total de medicamentos:", len(medicamentos))
    print("Medicamentos activos:", activos)
    print("Valor total del inventario:", valor_inventario, "Bs")
    print("Total general vendido:", total_vendido, "Bs")

    if medicamento_mayor != "":
        print(
            "Medicamento más vendido:",
            medicamento_mayor,
            "-",
            mayor_venta,
            "Bs"
        )


def main():

    medicamentos = []

    while True:

        mostrar_menu()

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_medicamento(medicamentos)

        elif opcion == "2":
            listar_medicamentos(medicamentos)

        elif opcion == "3":
            buscar_medicamento_por_codigo(medicamentos)

        elif opcion == "4":
            actualizar_medicamento(medicamentos)

        elif opcion == "5":
            cambiar_estado(medicamentos)

        elif opcion == "6":
            registrar_ingreso(medicamentos)

        elif opcion == "7":
            registrar_venta(medicamentos)

        elif opcion == "8":
            calcular_valor_inventario(medicamentos)

        elif opcion == "9":
            mostrar_bajo_stock(medicamentos)

        elif opcion == "10":
            mostrar_resumen_general(medicamentos)

        elif opcion == "11":
            print("Sistema finalizado correctamente. ")
            break

        else:
            print("Opción inválida.")


main()
