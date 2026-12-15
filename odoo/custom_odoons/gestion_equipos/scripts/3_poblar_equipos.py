# -*- coding: utf-8 -*-

Equipo = env['equipo.prestamos.equipo']
EQUIPOS=[
    {'codigo': 'EQ-0101', 'name': 'Laptop Dell XPS 13', 'categoria': 'laptop'},
    {'codigo': 'EQ-0102', 'name': 'Laptop HP Pavilion', 'categoria': 'laptop'},
    {'codigo': 'EQ-0103', 'name': 'Proyector Epson', 'categoria': 'proyector'},
    {'codigo': 'EQ-0104', 'name': 'Camara Canon', 'categoria': 'camara'},
    {'codigo': 'EQ-0105', 'name': 'Tripode Manfrotto', 'categoria': 'otro'},
]

creado=0

for equipo in EQUIPOS:
    if Equipo.search_count([('codigo','=', equipo['codigo'])]):
        print(f'{equipo["codigo"]} ya existe, se omite')
        continue

    Equipo.create(equipo)
    creado+=1
    print(f'{equipo["codigo"]}: creado')

env.cr.commit()
total = Equipo.search_count([])
print(f'\n {creado} equipos nuevos. total en la base de datos: {total}')