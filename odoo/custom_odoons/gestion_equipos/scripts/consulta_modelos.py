#instancia de modelo
Etiqueta=env['equipo.prestamos.etiquetas']
#recuperar datos de la base de datos
etiquetas=Etiqueta.search([])
#imprimir ids
etiquetas.ids
# ver lista de un campo
etiquetas.mapped('name')

# tamaño de un arreglo de modelo
len(etiquetas)
len(arreglo)

# filtrar un arreglo de modelos
equipos.filtered(lambda e: e.marca_id.name == 'disponible')
# para ordenar
equipos.sorted('name', reverse=True)
# para ordenar por varios campos
equipos.sorted(key=lambda e: (e.categoria , e.name))
#borrar cache de shell
env.cr.rollback()
env.invalidate_all() #luego volver al mostrar los modelos

