# Guía del administrador

[English](../admin-guide.md) · [Français](../fr/admin-guide.md) · **Español** · [Italiano](../it/admin-guide.md) · [Deutsch](../de/admin-guide.md)

Esta guía es para el administrador de NS8 que instala y gestiona Dolibarr. Para elegir qué
módulos de Dolibarr activar, lea la [guía de módulos](modules-guide.md).

## Instalación

Cree una instancia del módulo con:

    add-module ghcr.io/stephdl/dolibarr:latest 1

La salida del comando devuelve el nombre de la instancia, por ejemplo `dolibarr1`:

    {"module_id": "dolibarr1", "image_name": "dolibarr", "image_url": "ghcr.io/stephdl/dolibarr:latest"}

El volumen `dolibarr-documents` se puede colocar en un disco adicional durante la instalación.

## Configuración

Rellene la página Configuración, o ejecute `configure-module` con estos parámetros:

- `host`: nombre de dominio completo de la aplicación
- `lets_encrypt`: solicitar un certificado Let's Encrypt (true/false)
- `language`: idioma predeterminado de Dolibarr, uno de `auto` (idioma del navegador), `en_US`,
  `en_GB`, `fr_FR`, `it_IT`, `de_DE`, `es_ES`, `pt_PT`, `pt_BR`, `eu_ES`, `nl_NL`
- `user_domain`: dominio de usuarios de NS8 para el inicio de sesión LDAP, vacío para usar solo
  cuentas locales
- `admin_group`: grupo del dominio de usuarios cuyos miembros reciben la marca de administrador
  de Dolibarr, vacío para ninguno
- `ldap_sync`: sincronizar los usuarios del dominio cada hora (true/false)
- `mail_from`: remitente de los correos de Dolibarr, vacío para `noreply@<host>`
- `admin_password`: contraseña de la cuenta local `admin` de Dolibarr, al menos 8 caracteres
  con minúsculas, mayúsculas, un número y un símbolo. Obligatoria en la primera configuración,
  opcional después

```bash
api-cli run configure-module --agent module/dolibarr1 --data - <<EOF
{
  "host": "dolibarr.domain.com",
  "lets_encrypt": false,
  "language": "fr_FR",
  "user_domain": "ad.domain.com",
  "admin_group": "Domain Admins",
  "ldap_sync": true,
  "mail_from": "",
  "admin_password": "Choose,a-strong1"
}
EOF
```

Let's Encrypt necesita que `host` sea un nombre de dominio público válido que apunte al nodo.

El primer arranque instala la base de datos de Dolibarr y tarda unos dos minutos. Dolibarr pide
el nombre y el país de la empresa en el primer inicio de sesión de `admin`. El asistente de
instalación web está denegado: el módulo instala y actualiza la base de datos desde la línea de
comandos.

El módulo escribe sus ajustes en Dolibarr en cada configuración, arranque de la aplicación,
actualización del módulo, cambio de smarthost y cambio del dominio de usuarios. Los ajustes
escritos por el módulo (idioma, remitente, SMTP, LDAP) se sobrescriben si se cambian desde la
interfaz de Dolibarr.

Obtenga la configuración actual con:

    api-cli run get-configuration --agent module/dolibarr1

## Usuarios y grupos

Dolibarr no crea los usuarios en su primer inicio de sesión LDAP: un usuario del dominio debe
existir antes en Dolibarr. El módulo ejecuta el script de Dolibarr
`sync_users_ldap2dolibarr.php` en cada configuración, y cada hora con `ldap_sync` mediante la
unidad de usuario `dolibarr-ldap-sync.timer`. Crea los usuarios que faltan y actualiza su
nombre, tomado de `displayName`, y su correo. Las contraseñas nunca se copian: el dominio las
comprueba en cada inicio de sesión. Los usuarios eliminados del dominio permanecen en Dolibarr
con su historial y ya no pueden iniciar sesión.

El botón "Sincronizar los usuarios ahora" de la página Configuración ejecuta la sincronización
de inmediato. Desde la línea de comandos:

    api-cli run sync-users --agent module/dolibarr1

Los miembros de `admin_group` reciben la marca de administrador de Dolibarr, los demás usuarios
del dominio la pierden. Si no se puede leer el dominio, las marcas se conservan tal como están.
Si el grupo no existe en el dominio, todos los usuarios del dominio pierden la marca y se
registra una advertencia. Las cuentas locales de Dolibarr nunca se modifican.

Un usuario sincronizado todavía no tiene ningún permiso. Asígnelos en Dolibarr, por usuario o
con un grupo de Dolibarr, desde **Usuarios y grupos**.

La autenticación es `ldap,dolibarr`: la cuenta local `admin` funciona siempre, incluso cuando
el dominio de usuarios está caído. Un usuario del dominio llamado `admin` nunca se sincroniza y
no puede iniciar sesión, por lo que nunca puede abrir la sesión de la cuenta local.

## Correo electrónico

Dolibarr usa los ajustes del smarthost del clúster en modo SMTP. Cuando el smarthost está
desactivado, el módulo elimina los ajustes SMTP que escribió, y se conserva un servidor SMTP
definido a mano en Dolibarr. El EHLO de SMTP usa el nombre de host de Dolibarr.

La imagen no tiene servidor de correo local. Sin el smarthost y sin un servidor SMTP definido a
mano, el módulo desactiva todos los correos de Dolibarr, ya que de lo contrario fallaría cada
envío. Vuelven cuando se activa de nuevo el smarthost.

## Tareas programadas

La unidad de usuario `dolibarr-cron.timer` ejecuta `scripts/cron/cron_run_jobs.php` cada 5
minutos con la clave cron de la instancia. Active las tareas que deban ejecutarse desde la
página Tareas programadas de Dolibarr.

## Copia de seguridad, restauración y clonación

La copia de seguridad contiene un volcado de la base de datos, los secretos y los volúmenes
`dolibarr-documents` y `dolibarr-custom`. Los secretos incluyen `instance_unique_id`, que cifra
las contraseñas LDAP, SMTP y cron guardadas en la base de datos: la restauración y la
clonación lo conservan.

Una restauración, una clonación y un traslado dan una copia idéntica: mismo nombre de host,
ajustes, datos y contraseñas. También se conserva un dominio de usuarios que no esté en el
clúster: solo las cuentas locales inician sesión hasta que vuelva, y entonces Dolibarr se
configura de nuevo sin que haya que hacer nada.

Un clon, o una restauración junto a un original en ejecución, comparte con él el nombre de
host, y puede responder cualquiera de los dos. Ambos ejecutan sus tareas programadas. Elimine
uno de ellos o defina un nuevo nombre de host para uno de ellos en Configuración.

Una restauración, una clonación y un traslado desactivan Let's Encrypt, porque el DNS puede
seguir apuntando al nodo antiguo. Actívelo de nuevo en Configuración cuando el nombre de host
apunte al nuevo.

## Actualización

El punto de entrada de la imagen no actualiza una base de datos ya instalada. Tras una
actualización de la imagen, el módulo vuelca la base de datos en
`state/dolibarr-before-update.sql`, reinicia los servicios y después ejecuta una vez los
scripts de actualización de Dolibarr si los archivos son más recientes que la base de datos.
El resultado se registra en el diario del módulo y en `documents/ns8-upgrade.log`. Una
aplicación detenida durante la actualización ejecuta la actualización de la base de datos en su
siguiente arranque.

Renovate abre las PR de actualización de las imágenes. MariaDB permanece en la rama 12.3 LTS.
Solo se proponen etiquetas de Dolibarr simples `x.y.z`, y las actualizaciones mayores no se
fusionan automáticamente. La página Acerca de muestra la versión de Dolibarr junto a la versión
del módulo.

## Migración desde NethServer 7

La herramienta de migración de NS7 no conoce nethserver-dolibarr, así que dos scripts trasladan
los datos. Se probaron desde nethserver-dolibarr 17.0.2 hasta Dolibarr 24.0.3.

Si Dolibarr usa los usuarios de NS7, migre primero el proveedor de cuentas.
Dolibarr identifica a sus usuarios por el inicio de sesión, `uid` para OpenLDAP y `sAMAccountName` para Active Directory.
NS7 usaba `cn` con Active Directory, que tiene el mismo valor en los usuarios creados desde la interfaz de NS7.
Un usuario cuyo `cn` es distinto, por ejemplo uno creado con herramientas de Windows, aparece como un usuario nuevo de Dolibarr.

En NS7, descargue y ejecute el script de exportación.
Escribe la base de datos, los documentos, los módulos personalizados y el identificador de cifrado en `/root/dolibarr-ns7-export.tar.gz`:

    curl -fsSLo /root/dolibarr-export https://raw.githubusercontent.com/stephdl/ns8-dolibarr/main/ns7/dolibarr-export
    bash /root/dolibarr-export

Copie el archivo comprimido al nodo NS8.
Instale el módulo y configúrelo desde la interfaz: nombre de host, dominio de usuarios y los demás ajustes.
Busque el identificador del módulo, que también se muestra en la página de la aplicación en la interfaz:

    runagent -l | grep dolibarr

Después importe el archivo, sustituyendo `dolibarr1` por el identificador del módulo:

    runagent -m dolibarr1 dolibarr-import-ns7 < dolibarr-ns7-export.tar.gz

La importación reemplaza la base de datos y los archivos, y después actualiza la base de datos de versión mayor en versión mayor.
Rechaza una instancia que ya contenga terceros, productos o proyectos. Añada `--force` para reemplazarlos.

Tras la importación, la cuenta admin tiene su contraseña de NS7.
Defina una nueva desde la página Configuración. El módulo la pide.
Los módulos en `custom` escritos para PHP 7.3 pueden fallar con PHP 8. Desactívelos si una página deja de funcionar.
El archivo comprimido contiene toda la base de datos en texto claro. Elimínelo en los dos servidores.

## Resolución de problemas

Mostrar el entorno del módulo:

    runagent -m dolibarr1 env

Abrir una shell en el contenedor de Dolibarr:

    runagent -m dolibarr1 podman exec -ti dolibarr-app bash

Aplicar de nuevo los ajustes del módulo a Dolibarr:

    runagent -m dolibarr1 systemctl --user start dolibarr-apply-config.service

Ejecutar ahora la sincronización de los usuarios del dominio:

    runagent -m dolibarr1 systemctl --user start dolibarr-ldap-sync.service

## Desinstalación

    remove-module --no-preserve dolibarr1
