# Guía de módulos

[English](../modules-guide.md) · [Français](../fr/modules-guide.md) · **Español** · [Italiano](../it/modules-guide.md) · [Deutsch](../de/modules-guide.md)

Dolibarr se compone de módulos. Una instancia nueva muestra solo el módulo Usuarios y grupos y
las herramientas básicas. Usted activa lo que necesita en **Inicio > Configuración > Módulos**,
con un interruptor por módulo. Puede desactivar un módulo más tarde: sus datos permanecen en la
base de datos y vuelven cuando lo activa de nuevo.

Esta guía enumera los módulos de Dolibarr 24, agrupados por necesidad, e indica para quién son.
Termina con conjuntos ya preparados para perfiles habituales. Empiece con poco. Dos o tres
módulos bastan para empezar, y cada uno añade menús que sus usuarios tienen que aprender.

## Módulos que gestiona el módulo de NS8

No los toque, el módulo los configura por usted:

- **Tareas programadas** (Cron) está siempre activado. NS8 ejecuta las tareas pendientes cada 5
  minutos.
- **Inicio de sesión LDAP** en el dominio de usuarios de NS8. Los ajustes LDAP se escriben de
  nuevo en cada configuración, así que un cambio hecho en Dolibarr se pierde.
- **El correo** pasa por el smarthost del clúster. La misma regla: configúrelo en NS8, no en
  Dolibarr.

## Clientes y ventas

| Módulo | Qué hace | Para quién |
| --- | --- | --- |
| Terceros | Clientes, clientes potenciales, proveedores y sus contactos. Casi todos los demás módulos lo necesitan. | Todos |
| Presupuestos | Presupuestos enviados en PDF y firmados en línea por el cliente. | Personal comercial, autónomos |
| Pedidos | Pedidos confirmados por el cliente, convertidos en facturas o expediciones. | Tiendas, mayoristas |
| Contratos/Suscripciones | Contratos de servicio y suscripciones periódicas, con sus fechas de renovación. | Empresas de servicios, soporte informático |
| Intervenciones | Partes de trabajo de las intervenciones in situ, firmados por el cliente. | Técnicos, mantenimiento |
| Expediciones | Albaranes de entrega y seguimiento de los envíos. | Tiendas, mayoristas |
| Tickets | Servicio de asistencia: peticiones por correo o desde una página pública, asignadas a un agente. | Equipos de soporte |
| Sistema de Gestión del Conocimiento | Una base de respuestas para reutilizar en los tickets. | Equipos de soporte |
| Gestión de asociaciones | Seguimiento de socios colaboradores o patrocinadores y de su cuota anual. | Redes, asociaciones |
| Márgenes | Margen de cada presupuesto, pedido y factura. | Directivos, personal comercial |

## Facturación y dinero

| Módulo | Qué hace | Para quién |
| --- | --- | --- |
| Facturas y abonos | Facturas y abonos de clientes, pagos, recordatorios. | Todos los que venden |
| Bancos y Caja | Cuentas bancarias, cajas, conciliación con los extractos. | Contables, directivos |
| Impuestos y gastos especiales | IVA, cargas sociales y fiscales, dividendos. | Contables |
| Salarios | Registra lo que se paga a cada empleado. No calcula la nómina. | Contables, RRHH |
| Préstamos | Préstamos y su plan de amortización. | Contables |
| Donaciones | Donativos recibidos, con justificantes fiscales. | Asociaciones, fundaciones |
| Pagos por domiciliación bancaria | Archivos SEPA de adeudo directo para cobrar las facturas de clientes. | Suscripciones, asociaciones |
| Pago por transferencia bancaria | Archivos SEPA de transferencia para pagar a proveedores o salarios. | Contables |
| Contabilidad (simple) | Volumen de negocio y diarios leídos de las facturas. Sin libro mayor. | Autónomos, pequeñas empresas |
| Contabilidad (doble partida) | Libro mayor completo, balance, exportaciones a otros programas de contabilidad. | Contables, empresas con contable propio |
| Activo fijo | Activos fijos y su amortización, vinculados al libro mayor. | Contables |
| Registros y archivos inalterables | Registro encadenado y de solo lectura de las operaciones de venta. Algunos países lo exigen para una caja registradora. | Tiendas con caja registradora |
| Multimoneda | Precios y documentos en otras monedas. | Exportación, importación |
| PayPal, Stripe | Una página de pago en línea para una factura o un pedido. | Vendedores en línea |

## Compras

| Módulo | Qué hace | Para quién |
| --- | --- | --- |
| Proveedores | Gestión de compras: necesario para los cuatro siguientes. | Compradores |
| Presupuestos de proveedor | Pida precio a varios proveedores antes de comprar. | Compradores |
| Pedidos de Compra | Pedidos enviados a proveedores, con pasos de aprobación. | Compradores |
| Facturas de Proveedor | Facturas de proveedores y su pago. | Contables |
| Recepciones | Registra lo que llega contra un pedido de compra. | Personal de almacén |
| Incoterms | Condiciones de entrega en documentos internacionales. | Exportación, importación |

## Productos, stock y producción

| Módulo | Qué hace | Para quién |
| --- | --- | --- |
| Productos | Catálogo de artículos con precios, peso y tamaño. | Tiendas, mayoristas, fabricantes |
| Servicios | Catálogo de servicios con precios y duración. | Empresas de servicios, autónomos |
| Variantes de productos | Talla, color y otras versiones de un mismo producto. | Ropa, comercio minorista |
| Stocks de productos | Almacenes, movimientos de stock, inventario. | Tiendas, almacenes |
| Transferencia avanzada de Stock | Hojas de traspaso entre almacenes. | Almacenes con varias sedes |
| Lotes de productos | Lotes, números de serie, fechas de caducidad. | Alimentación, salud, electrónica |
| Códigos de barras | Códigos de barras y códigos QR en productos y etiquetas. | Tiendas, almacenes |
| Listas de materiales (BOM) | De qué se compone un producto. | Fabricantes, talleres |
| Órdenes de fabricación (MO) | Planifique y siga la producción a partir de una lista de materiales. | Talleres, pequeñas fábricas |
| Estaciones de trabajo | Máquinas y centros de trabajo con su coste. | Talleres |

## Proyectos y tiempo

| Módulo | Qué hace | Para quién |
| --- | --- | --- |
| Proyectos u Oportunidades | Proyectos y tareas, tiempo dedicado, oportunidades. Cualquier presupuesto o factura se puede vincular a un proyecto para tener una visión completa. | Jefes de proyecto, agencias, consultores |
| Eventos/Agenda | Eventos y reuniones, y un historial automático de lo que ha pasado en cada registro. | Todos, sobre todo el personal comercial |
| Recursos | Salas, coches y dispositivos reservados para eventos. | Responsables de oficina |
| Organización de evento | Conferencias: convocatoria de ponencias, inscripción de asistentes y cuotas. | Organizadores de eventos |

## Personas y RRHH

| Módulo | Qué hace | Para quién |
| --- | --- | --- |
| Usuarios y grupos | Cuentas, grupos, permisos, organigrama. NS8 crea los usuarios del dominio. | Administradores |
| Gestión de días libres | Pedir días libres, aprobarlos, seguir los saldos. | Todos los empleados, RRHH |
| Informe de gastos | Solicitudes de reembolso de viajes y comidas, aprobación, pago. | Todos los empleados, contables |
| RRHH | Puestos de trabajo, competencias, evaluaciones anuales y su comparación. | RRHH, directivos |
| Contratación | Ofertas de empleo, candidatos, entrevistas. | RRHH |
| Miembros | Miembros y su cuota anual, con un formulario público de inscripción. | Asociaciones, clubes |

Las hojas de horas forman parte del módulo Proyectos u Oportunidades. Dolibarr no calcula la
nómina: registra lo que usted ha pagado.

## Documentos y comunicación

| Módulo | Qué hace | Para quién |
| --- | --- | --- |
| GED / SGD (documentos) | Todos los archivos generados o subidos, ordenados por registro, con enlaces para compartir. | Todos |
| Correos electrónicos masivos | Campañas de correo a clientes, clientes potenciales o miembros. | Marketing, asociaciones |
| Notificaciones sobre eventos | Un correo enviado cuando ocurre algo, como una factura validada. | Directivos |
| Recolector de correo | Lee un buzón por IMAP y archiva los correos, o crea oportunidades o tickets. | Equipos de soporte, personal comercial |
| Encuesta o Voto | Encuestas de fechas y sondeos, como Doodle. | Todos |
| Programación de citas en línea | Una página pública para reservar una cita. Todavía experimental. | Autónomos, consultores |
| Portal web | Un portal público para miembros y socios colaboradores. | Asociaciones, redes |
| Sitios web | Un pequeño CMS. Necesita su propia configuración de servidor web, que este módulo de NS8 no proporciona. | Webmasters |
| Punto de venta (POS TakePOS) | Caja registradora táctil para tiendas, bares y restaurantes. | Tiendas, restaurantes |
| Política de privacidad de datos (RGPD) | Anonimiza o elimina los contactos antiguos tras un plazo. | Delegados de protección de datos |

## Herramientas y conexiones

| Módulo | Qué hace | Para quién |
| --- | --- | --- |
| Etiquetas/Categorías | Clasifique clientes, productos o miembros mediante etiquetas. | Todos |
| Importación de datos y Exportaciones de datos | Cargue datos desde una hoja de cálculo, exporte listas. | Administradores, al principio |
| Flujo de trabajo entre módulos | Pasos automáticos, como una factura creada cuando se envía un pedido. | Administradores |
| API / Servicios web (servidor REST) | Permite que otros programas lean y escriban datos de Dolibarr. | Desarrolladores, integradores |
| Webhook | Llama a otro servicio cuando cambia un registro. | Desarrolladores, integradores |
| ClickToDial | Llame a un contacto desde Dolibarr a través de su sistema telefónico, como NethVoice. | Personal comercial, soporte |
| WebDAV | Un recurso compartido WebDAV para archivos. | Usuarios avanzados |
| Impresión con un clic | Impresión con un clic en una impresora de red. | Oficinas |
| Impresoras de tickets | Impresoras de tickets para el punto de venta. | Tiendas |
| IA | Ayuda de IA para redactar textos, con un servicio de IA externo que usted elige. | Todos, si su política lo permite |
| Constructor de módulos | Cree su propio módulo sin mucho código. | Desarrolladores |
| Barra de depuración, Registros de depuración | Registros técnicos. Desactívelos en producción. | Desarrolladores |

Los módulos marcados como experimentales o en desarrollo están ocultos de forma predeterminada.
Muéstrelos con **Configuración > Otras configuraciones**, con la constante
`MAIN_FEATURES_LEVEL` puesta a `1` o `2`. Úselos primero en una instancia de prueba.

## Conjuntos ya preparados

Elija el perfil que se parezca a su caso, active estos módulos y añada más cuando surja la
necesidad.

**Autónomo o consultor.** Terceros, Servicios, Presupuestos, Facturas y abonos, Bancos y Caja,
Contabilidad (simple), Proyectos u Oportunidades, Eventos/Agenda. Añada Programación de citas
en línea para que los clientes pidan cita.

**Pequeña tienda.** Terceros, Productos, Stocks de productos, Facturas y abonos, Bancos y Caja,
Punto de venta, Registros y archivos inalterables, Códigos de barras. Añada Proveedores y
Pedidos de Compra para reponer existencias.

**Empresa de servicios o soporte informático.** Terceros, Servicios, Presupuestos,
Contratos/Suscripciones, Intervenciones, Tickets, Sistema de Gestión del Conocimiento, Facturas y
abonos, Proyectos u Oportunidades, Eventos/Agenda, Recolector de correo. Añada ClickToDial con
NethVoice.

**Mayorista o vendedor en línea.** Terceros, Productos, Variantes de productos, Stocks de
productos, Pedidos, Expediciones, Facturas y abonos, Proveedores, Pedidos de Compra,
Recepciones, Stripe o PayPal, Multimoneda.

**Taller o pequeña fábrica.** Productos, Stocks de productos, Lotes de productos, Listas de
materiales (BOM), Órdenes de fabricación (MO), Estaciones de trabajo, Proveedores, Pedidos de
Compra, Recepciones, Pedidos.

**Asociación o club.** Miembros, Terceros, Donaciones, Facturas y abonos, Bancos y Caja, Pagos
por domiciliación bancaria, Correos electrónicos masivos, Eventos/Agenda, Organización de
evento, Encuesta o Voto, Portal web.

**RRHH de una pequeña empresa.** Usuarios y grupos, Gestión de días libres, Informe de gastos,
RRHH, Contratación, Salarios, Proyectos u Oportunidades para las hojas de horas.

**Contable propio.** Facturas y abonos, Facturas de Proveedor, Bancos y Caja, Impuestos y
gastos especiales, Salarios, Préstamos, Activo fijo, Contabilidad (doble partida), Pago por
transferencia bancaria.

## Más información

El [wiki de Dolibarr](https://wiki.dolibarr.org/index.php/Modules) tiene una página por módulo.
[Dolistore](https://www.dolistore.com) vende módulos adicionales. Colóquelos en la carpeta
`custom`: la copia de seguridad la conserva y sobrevive a las actualizaciones.
