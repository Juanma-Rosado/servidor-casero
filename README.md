# Servidor casero con Proxmox

Este es mi servidor casero: Proxmox VE con ZFS, dos contenedores LXC y dos máquinas virtuales con Docker. Mi web, https://juanmarosado.com, sale de aquí sin abrir puertos del router, gracias a Cloudflare Tunnel.

He escrito una guía paso a paso de cómo lo monté: https://juanmarosado.com/servidor/

## Qué hay en cada carpeta

| Carpeta | Qué hay | Dónde está en el servidor |
|---|---|---|
| `web/portfolio/` | Mi portfolio (HTML, CSS y JavaScript, sin frameworks) | VM 103, `/srv/data/portfolio` |
| `web/portfolio/servidor/` | La guía del servidor, y dos páginas aparte: los avisos por Telegram y WordPress detrás del túnel | VM 103, `/srv/data/portfolio/servidor` |
| `web/portfolio/guia-dual-w11-mint/` | La guía de dual boot de Windows 11 y Linux Mint, en un PC y en VirtualBox | VM 103, `/srv/data/portfolio/guia-dual-w11-mint` |
| `web/portfolio/guia-active-directory/` | La guía de Active Directory con Windows Server 2025 | VM 103, `/srv/data/portfolio/guia-active-directory` |
| `web/portfolio/guia-ubuntu-server/` | La guía de Ubuntu Server: IP fija, Webmin, Apache, FTP, DHCP, WordPress, cron, discos, cuotas y copias | VM 103, `/srv/data/portfolio/guia-ubuntu-server` |
| `web/portfolio/guia-subredes/` | La guía de subredes y VLSM, con una calculadora | VM 103, `/srv/data/portfolio/guia-subredes` |
| `web/portfolio/guia-linux/` | La guía de comandos de Linux, con una calculadora de permisos | VM 103, `/srv/data/portfolio/guia-linux` |
| `web/portfolio/guia-cmd/` | La guía de comandos de CMD, con un probador de comodines | VM 103, `/srv/data/portfolio/guia-cmd` |
| `web/portfolio/guia-planificacion-de-procesos/` | La guía de planificación de procesos, con un simulador | VM 103, `/srv/data/portfolio/guia-planificacion-de-procesos` |
| `web/portfolio/guia-python/` | Los ejercicios de Python resueltos | VM 103, `/srv/data/portfolio/guia-python` |
| `web/portfolio/guia-java/` | La guía para aprender Java desde cero | VM 103, `/srv/data/portfolio/guia-java` |
| `web/portfolio/guia-html/` | La guía para aprender HTML desde cero, con los ejercicios funcionando | VM 103, `/srv/data/portfolio/guia-html` |
| `web/portfolio/guia-entidad-relacion/` | La guía del modelo entidad-relación, con los diagramas en SVG | VM 103, `/srv/data/portfolio/guia-entidad-relacion` |
| `web/portfolio/guia-diagrama-de-clases/` | La guía de diagramas de clases UML, con los dibujos en SVG | VM 103, `/srv/data/portfolio/guia-diagrama-de-clases` |
| `web/portfolio/guia-git/` | La guía de Git y GitHub para empezar | VM 103, `/srv/data/portfolio/guia-git` |
| `vm103-profesional/stacks/portfolio/` | Compose y nginx del portfolio | VM 103, `/srv/data/stacks/portfolio` |
| `vm103-profesional/stacks/reserfy/` | Reserfy, el proyecto final de SMR: dos WordPress, sus bases de datos y el panel en Flask | VM 103, `/srv/data/stacks/reserfy` |
| `vm102-personal/stacks/nextcloud/` | Nextcloud con MariaDB y Redis | VM 102, `/srv/data/stacks/nextcloud` |
| `vm102-personal/stacks/utilidades/` | Uptime Kuma y Homepage | VM 102, `/srv/data/stacks/utilidades` |
| `vm102-personal/stacks/jellyfin/` | Jellyfin, para ver películas | VM 102, `/srv/data/stacks/jellyfin` |
| `vm102-personal/crontab-juanma.txt` | Tareas de fondo de Nextcloud | VM 102, crontab de juanma |
| `vm102-personal/usr-local-bin-dbdump.sh` | Volcado de la base de datos de Nextcloud | VM 102, `/usr/local/bin/dbdump.sh` |
| `vm10x-*/stacks/portainer/` | Portainer en cada VM | VM 102 y 103, `/srv/data/stacks/portainer` |
| `vm10x-*/etc-docker-daemon.json` | Límite de tamaño de los logs de Docker | `/etc/docker/daemon.json` |
| `lxc101-npm/` | Nginx Proxy Manager y cloudflared | LXC 101, `/opt/npm` y `/opt/cloudflared` |
| `pve/` | El nodo Proxmox: copias (también la del pendrive cifrado), avisos, ventiladores, cron, sanoid, vzdump, almacenamiento y SSH | Nodo `pve` |
| `scripts/` | Scripts para mantener el servidor y el repositorio iguales, montar las guías y publicar la web | Mi PC |
| `CAMBIOS.md` | Resumen de lo que voy cambiando | — |

## Cómo trabajo con este repositorio

El repositorio es la referencia: lo que hay aquí es lo que hay en el servidor. Después de cada cambio:

1. Lo apunto arriba del todo en mi registro con detalle (qué, por qué, la copia previa, cómo lo comprobé y cómo deshacerlo), que no se sube, y en una o dos líneas en `CAMBIOS.md`.
2. Comparo el servidor con el repositorio:
   ```bash
   scripts/sincronizar.sh             # solo compara
   scripts/sincronizar.sh traer       # trae lo que cambié en el servidor, sin secretos
   scripts/sincronizar.sh llevar      # sube lo que edité aquí, con copia previa
   ```
   Distingue un cambio de verdad de uno que solo toca comentarios o espacios, para no pisar nunca los comentarios del repositorio.
3. Si el cambio afecta a algo que explica la guía, la actualizo, con su "Error real" si lo hubo.
4. Si es un proyecto nuevo, lo añado al portfolio.
5. Publico la web, que hace una copia antes, comprueba que todo da 200 y avisa a Bing de lo que ha cambiado:
   ```bash
   scripts/publicar-web.sh
   ```
   Las guías (menos la del servidor) no se editan en `web/portfolio/`. Cada una tiene sus textos en `scripts/guias/`, y `python scripts/guias/montar.py` monta una página por capítulo y las pone en el sitemap.

   Si cambio el icono (`img/logo.svg`) o la imagen para redes (`scripts/imagenes/og.html`), antes vuelvo a generar los PNG con `scripts/generar-imagenes.sh`.
6. Commit y push.

## Cómo está montado

- Nodo Proxmox `pve`: dos discos en espejo ZFS, donde están todas las máquinas, y copias diarias con vzdump y en un pendrive cifrado. Un script avisa por Telegram si un disco falla, queda poco espacio o falta una copia.
- LXC 100 `adguard`: AdGuard Home para el DNS y Tailscale para entrar desde fuera.
- LXC 101 `npm`: Nginx Proxy Manager y el túnel de Cloudflare.
- VM 102 `personal`: Nextcloud, Jellyfin, Uptime Kuma, Homepage y Portainer.
- VM 103 `profesional`: el portfolio y Reserfy. Está aislada y no puede llegar al resto de la red de casa.

## Contraseñas

Aquí no hay ninguna contraseña. En los compose aparecen como `${VARIABLE}` y el valor real solo está en el servidor; `.env.example` sirve de plantilla. Del aviso de Telegram (`pve/etc/pve/notifications.cfg`) quité la URL, la cabecera y el cuerpo porque llevan el token del bot.

Tampoco he subido, a propósito, las reglas del firewall ni la configuración de cada máquina, la configuración de AdGuard Home (lleva el hash de la contraseña), los `.env` de cloudflared y Nextcloud, la base de datos de NPM ni la configuración de Homepage, que puede tener claves de API.
