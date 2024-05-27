- Pasar todo por parámetro al gestor y quitar los hardcodeos de la vista
- IMPORTANTE: fijar en los services la relación entre un País con sus Provincias y sus Regiones, en lugar de que se generen aleatoriamente como ahora.
Al generarse automáticamente, hay bodegas que pueden quedar sin un país asignado, lo cual devuelve un None en el reporte generado.
- Implementar ventana principal
- Implementar mejoras visuales
- Abstraer más el código. El código de ambos combobox es muy parecido
- (No obligatorio) generar archivo Excel:
    Implica crear una clase de Interfaz.
    La clase impresora de pantalla hereda los métodos de dicha interfaz.
    El gestor se comunica con la clase interfaz, la clase interfaz con la clase que contenga la lógica para generar el excel
