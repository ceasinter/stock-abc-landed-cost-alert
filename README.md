# Clasificación ABC de Inventario y Alertas de Costos en Destino (Odoo 19)
## Prácticas Odoo 19

Módulo personalizado desarrollado para **Odoo 19** Para generar Clasificación ABC automática y alertas de variación de costos aduaneros en destino.

## Caso de Negocio y Contexto Operativo

En cadenas de suministro orientadas a la importación y distribución masiva, los incrementos repentinos en **aranceles aduaneros, fletes internacionales o seguros (Costos en Destino / Landed Costs)** pueden erosionar silenciosamente los márgenes de ganancia, especialmente en productos de alta rotación **(Clase A)**. En los flujos estándar de los ERP, una vez validado un costo en destino, los equipos de compras y precios suelen carecer de alertas inmediatas ante desviaciones críticas del costo unitario.
Diseñado a partir de experiencia real en **Valoración Aduanera, Logística de Importaciones y Control de Inventarios**, este módulo combina la clasificación automática ABC (Pareto) con la auditoría en tiempo real de desviaciones en Costos en Destino dentro de Odoo 19.

## Funcionalidades Principales
* **Clasificación Automática de Inventario ABC (product.template):** Evalúa las entregas salientes a clientes (stock.move) en una ventana móvil de 90 días y clasifica los productos bajo el principio de Pareto:
	* **Clase A (Top 80 % del volumen):+** Artículos de alta rotación críticos para los ingresos.
	* **Clase B (Siguiente 15 % del volumen):** Artículos de rotación media.
	* **Clase C (Último 5 % del volumen):** Artículos de baja rotación.

* **Recálculo Programado y Manual:** Incluye una tarea planificada semanal (ir.cron) y un botón de recálculo inmediato directamente en la ficha del producto.

* **Auditoría de Costos en Destino (stock.landed.cost):** Extiende el método button_validate para comparar el costo adicional (additional_landed_cost) frente al costo anterior (former_cost) en cada línea de ajuste de valoración.

* **Alertas Proactivas en Chatter y Asignación de Tareas:** Cuando un producto Clase A supera su umbral configurable de incremento de costo (por defecto 10 %), Odoo publica automáticamente una advertencia detallada en el Chatter del producto y programa una actividad (mail.activity) para que el responsable revise márgenes y precios de venta.

## Aspectos Técnicos Destacados (Estándares Odoo 19)
* Herencia limpia (_inherit) sobre product.template y stock.landed.cost, integrándose de forma nativa con los módulos stock, stock_landed_costs y mail.
* Procesamiento automático en segundo plano mediante registros XML ir.cron.
* Extensión dinámica de vistas XML mediante xpath dentro de product.product_template_only_form_view.
* Creación automatizada de actividades (mail.activity) y registro de mensajes enriquecidos en el historial (message_post).

## Capturas de Pantalla

### Umbral de Precio
![Umbral de Precio](images/clasea_umbral.png)

### Definición de Costo de Destino
![Costo Destino](images/costo_destino.png)
