# Arquitectura

[English](../architecture.md) · [Français](../fr/architecture.md) · **Español** · [Italiano](../it/architecture.md) · [Deutsch](../de/architecture.md)

Esta página es para quienes mantienen el módulo o quieren saber cómo funciona.

## Contenedores

Un pod rootless, `dolibarr`, contiene dos contenedores:

- `dolibarr-app`: la imagen oficial `dolibarr/dolibarr`, Apache y PHP. El pod publica su puerto
  80 solo en `127.0.0.1`, Traefik es la única vía de entrada.
- `mariadb-app`: la imagen oficial `mariadb`, en la rama LTS.

| Volumen | Contenido |
| --- | --- |
| `mysql-data` | Datos de MariaDB |
| `dolibarr-documents` | Archivos generados y subidos, registros. Puede estar en un disco adicional |
| `dolibarr-custom` | Módulos adicionales de Dolistore o propios |

Dos archivos del directorio state del módulo se montan en solo lectura en `dolibarr-app`:
`ns8-conf.php`, que la imagen ejecuta antes de que arranque Apache, y `ns8-apache.conf`, que
deniega el asistente de instalación web.

## Ajustes

`dolibarr-apply-config.service` ejecuta `imageroot/dolibarr/apply-config.php` dentro del
contenedor de la aplicación. Escribe el idioma, el remitente, el smarthost y los ajustes LDAP
en la base de datos de Dolibarr, y activa el módulo Tareas programadas. Se ejecuta en cada
configuración, arranque de la aplicación, actualización del módulo, cambio de smarthost y
cambio del dominio de usuarios. Los valores de enlace LDAP proceden de `ldap.env`, que escribe
`discover-ldap` antes de que arranque la aplicación.

## Temporizadores

| Unidad | Cuándo | Qué |
| --- | --- | --- |
| `dolibarr-cron.timer` | cada 5 minutos | `cron_run_jobs.php` con la clave cron de la instancia |
| `dolibarr-ldap-sync.timer` | cada hora, cuando `ldap_sync` está activado | `sync_users_ldap2dolibarr.php`, y después las marcas de administrador |

## Acciones

| Acción | Finalidad |
| --- | --- |
| `create-module` | Contraseñas aleatorias de la base de datos e `instance_unique_id` en `secrets/` |
| `configure-module` | Comprobaciones, ruta de Traefik, entorno, contraseña de admin, enlace con el dominio de usuarios, arranque |
| `get-configuration` | Ajustes para la interfaz |
| `sync-users` | Sincronización inmediata de los usuarios del dominio |
| `restore-module` | Carga el volcado de la base de datos y después ejecuta `configure-module` con los ajustes del origen, con Let's Encrypt desactivado |
| `clone-module` | La misma ejecución de `configure-module`, para una clonación y para un traslado |

`configure-module` acepta sin comprobación el host y el dominio de usuarios ya guardados: una
copia puede compartir el host de su origen, y su dominio puede faltar. Se rechaza un host nuevo
que se use en otro sitio, o un dominio nuevo que no esté en el clúster.

El evento `smarthost-changed` aplica de nuevo los ajustes. `dolibarr-domain-changed` gestiona
`user-domain-changed` y `service-ldap-changed`: un dominio interno que vuelve envía solo el
segundo. Enlaza el dominio, espera al proxy LDAP y aplica los ajustes solo cuando los ajustes
LDAP no son los mismos.

`update-module.d` vuelca la base de datos, reinicia los servicios y aplica los ajustes. Los
scripts de actualización de Dolibarr se ejecutan una vez cuando los archivos son más recientes
que la base de datos.
Las versiones mayores se actualizan una a una: una sola ejecución a través de varias versiones
mayores omitiría las migraciones intermedias.

## Migración desde NethServer 7

`ns7/dolibarr-export` se ejecuta en NS7 y empaqueta la base de datos, los documentos, los
módulos personalizados e `instance_unique_id` en un solo archivo comprimido.
`imageroot/bin/dolibarr-import-ns7` lo carga en una instancia, conserva el identificador para
que las contraseñas guardadas sigan siendo legibles y actualiza la base de datos. La guía del
administrador explica los pasos.
