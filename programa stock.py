def calcular_pedido(stock_actual, stock_minimo):
	"""Devuelve la cantidad a pedir (0 si no hace falta)."""
	return max(0, stock_minimo - stock_actual)


def generar_lista_pedidos(inventario):
	"""Genera una lista de pedidos: [codigo, nombre, cantidad]."""
	pedidos = []
	for articulo in inventario:
		codigo, nombre, stock_actual, stock_minimo = articulo
		cantidad = calcular_pedido(stock_actual, stock_minimo)
		if cantidad > 0:
			pedidos.append([codigo, nombre, cantidad])
	return pedidos


def imprimir_auditoria(inventario, pedidos):
	print("--- LISTA DE PEDIDOS SUGERIDOS ---")
	for articulo in inventario:
		nombre = articulo[1]
		stock_actual = articulo[2]
		stock_minimo = articulo[3]
		pedido = calcular_pedido(stock_actual, stock_minimo)
		if pedido > 0:
			print(f"Artículo: {nombre} -> Cantidad a pedir: {pedido}")
		else:
			print(f"Artículo: {nombre} -> Stock suficiente. No pedir nada.")
	print()
	print(f"Total artículos a pedir: {len(pedidos)}")
	total_unidades = sum(p[2] for p in pedidos)
	print(f"Total unidades a pedir: {total_unidades}")


def exportar_csv(pedidos, filename='pedidos_sugeridos.csv'):
	try:
		import csv
		with open(filename, 'w', newline='', encoding='utf-8') as f:
			writer = csv.writer(f)
			writer.writerow(['Código', 'Nombre', 'Cantidad a pedir'])
			writer.writerows(pedidos)
		print(f"Exportado CSV: {filename}")
	except Exception as e:
		print(f"Error al exportar CSV: {e}")


def main():
	# Matriz de artículos: [Código, Nombre, Stock Actual, Stock Mínimo]
	inventario = [
		["A001", "Martillos", 12, 15],
		["A002", "Clavos (kg)", 5, 20],
		["A003", "Cinta Métrica", 8, 8],
		["A004", "Destornilladores", 30, 25],
		["A005", "Taladros", 2, 10]
	]

	pedidos = generar_lista_pedidos(inventario)
	imprimir_auditoria(inventario, pedidos)

	if pedidos:
		exportar_csv(pedidos)


if __name__ == '__main__':
	main()

