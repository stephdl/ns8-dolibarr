# ns8-dolibarr

[English](README.md) · [Français](README.fr.md) · **Español** · [Italiano](README.it.md) · [Deutsch](README.de.md)

[Dolibarr](https://www.dolibarr.org/) ERP y CRM para [NethServer 8](https://github.com/NethServer/ns8-core).
Presupuestos, facturas, clientes, stock, proyectos, peticiones de días libres, informes de
gastos, miembros y mucho más, en una sola aplicación web. Usted activa solo las partes que
necesita. Su equipo inicia sesión con las cuentas del dominio de usuarios de NS8.

```mermaid
flowchart LR
    B[Browser] -- "https://host/" --> T["Traefik :443"]
    subgraph NS8["NS8 node"]
        T --> A["dolibarr-app<br/>Apache + PHP"]
        A --- M[("mariadb-app")]
        A --- V[("documents<br/>custom")]
        C["timers<br/>cron 5 min, LDAP sync hourly"] --> A
    end
    A -- "LDAP login<br/>and user sync" --> L["NS8 user domain"]
    A -- "SMTP" --> S["Cluster smarthost"]
```

El módulo ejecuta la imagen oficial `dolibarr/dolibarr` con una base de datos MariaDB LTS en un
pod rootless. Traefik publica la aplicación en su propio nombre de host y redirige HTTP a
HTTPS.

Los usuarios del dominio se copian en Dolibarr cada hora e inician sesión con su contraseña del
dominio. Los miembros de un grupo del dominio pasan a ser administradores de Dolibarr. Los
correos pasan por el smarthost del clúster. Las tareas programadas se ejecutan cada 5 minutos.
El módulo se encarga de la copia de seguridad, la restauración, la clonación y las
actualizaciones de la base de datos tras una actualización.

## Documentación

- [Guía de módulos](docs/es/modules-guide.md): los módulos de Dolibarr que puede activar, para
  quién son, y conjuntos ya preparados para un autónomo, una tienda, una empresa de servicios,
  una asociación, RRHH o un contable. Empiece aquí para ver qué puede hacer Dolibarr.
- [Guía del administrador](docs/es/admin-guide.md): instalación, ajustes, usuarios y grupos,
  correo, copia de seguridad, actualización, migración desde NethServer 7, resolución de
  problemas.
- [Guía del usuario](docs/es/user-guide.md): para las personas que trabajan en Dolibarr. Iniciar
  sesión, orientarse, tareas diarias.
- [Arquitectura](docs/es/architecture.md): contenedores, volúmenes, temporizadores y acciones.

## Inicio rápido

```sh
add-module ghcr.io/stephdl/dolibarr:latest 1
```

La salida del comando devuelve el nombre de la instancia, por ejemplo `dolibarr1`. Después,
rellene la página Configuración, o bien:

```sh
api-cli run module/dolibarr1/configure-module --data '{"host": "dolibarr.example.org", "lets_encrypt": false, "language": "fr_FR", "user_domain": "ad.example.org", "admin_group": "Domain Admins", "ldap_sync": true, "mail_from": "", "admin_password": "Choose,a-strong1"}'
```

Let's Encrypt necesita que `host` sea un nombre de dominio público válido que apunte al nodo.
Ponga `lets_encrypt` a `true` solo en ese caso, o la solicitud del certificado fallará.

El primer arranque instala la base de datos y tarda unos dos minutos. Abra
`https://dolibarr.example.org/` e inicie sesión como `admin` con la contraseña que eligió.
Dolibarr pide el nombre y el país de la empresa. Después, active sus primeros módulos con la
[guía de módulos](docs/es/modules-guide.md) y dé permisos a los usuarios del dominio.

## Limitaciones conocidas

- Un usuario del dominio solo puede iniciar sesión después de que la sincronización lo haya
  copiado. Esta se ejecuta en cada configuración y cada hora, o con el botón "Sincronizar los
  usuarios ahora".
- Los usuarios sincronizados no reciben ningún permiso. Asígnelos en Dolibarr, por usuario o
  por grupo de Dolibarr.
- El módulo escribe los ajustes de idioma, remitente, SMTP y LDAP. Un cambio hecho en Dolibarr
  se pierde en la siguiente configuración.
- El asistente de instalación web está denegado. El propio módulo instala y actualiza la base
  de datos.
- El módulo Sitios web puede crear y previsualizar sitios, pero este módulo no puede
  publicarlos en su propio dominio. Para ello se necesita un host virtual de servidor web
  dedicado, que no se proporciona.
- Un clon, o una restauración junto a su origen, tiene el mismo nombre de host que su origen.
  Elimine una de las dos instancias o defina un nuevo nombre de host en una de ellas.
- Una restauración, una clonación y un traslado desactivan Let's Encrypt. Actívelo de nuevo en
  Configuración.
- Sin el smarthost del clúster, Dolibarr no envía ningún correo.

## Pruebas

Pruebe el módulo con el script `test-module.sh`:

```sh
./test-module.sh <NODE_ADDR> ghcr.io/stephdl/dolibarr:latest
```

Las pruebas se hacen con [Robot Framework](https://robotframework.org/).

## Traducciones

La interfaz está traducida al inglés, francés, italiano, alemán, español, portugués, portugués
de Brasil y euskera, en `ui/public/i18n/<lang>/translation.json`. Este README y las páginas de
`docs/` están traducidos al francés, español, italiano y alemán, en `README.<lang>.md` y
`docs/<lang>/`.
