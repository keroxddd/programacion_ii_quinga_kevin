# -*- codigo: uft-8 -*-
Equipo = env['equipo.prestamos.equipo']
Etiquetas =dict(Equipo._fields['estado'].selection)

equipos = Equipo.search([])

print(f'{len(equipos)} equipos encontrados \n')

for estado, etiqueta in Etiquetas.items():
    grupo = equipos.filtered(lambda e: e.estado == estado)
    print(f'{etiqueta} ({len(grupo)})')
    for equipo in grupo:
        print(f'{equipo.codigo or "sin codigo":<12} {equipo.name}')
    print('___===___')