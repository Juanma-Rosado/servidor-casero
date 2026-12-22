#!/bin/bash
# Vigila lo que no miran ni Uptime Kuma ni los avisos de Proxmox:
#  - un disco que se desconecta una y otra vez (ZFS lo aguanta y no dice nada)
#  - poco espacio en el pool, en el nodo o en las máquinas virtuales
#  - copias que no se han hecho (si no arrancan, tampoco dan error)
#  - el certificado de *.casa, si se acerca la fecha y no se ha renovado
#
# Avisa cuando empieza un problema y cuando se arregla. Si sigue igual, lo
# recuerda una vez por semana, para que el aviso no se convierta en ruido.
#
# Lo lanza cada hora /etc/cron.d/vigilar-servidor. Solo lee: no arregla nada.
# Registro en /var/log/vigilar-servidor.log.

set -u
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
umask 077

# Aquí se guarda una marca por cada problema del que ya se ha avisado
ESTADO=/var/lib/vigilar-servidor
REGISTRO=/var/log/vigilar-servidor.log
DIAS_RECORDATORIO=7

# Un reinicio del enlace suelto es normal; muchos en un día, no
MAXIMO_REINICIOS_DISCO=20
POOL=datos
MINIMO_GB_POOL=20
MAXIMO_USO_DISCO=85
MAQUINAS_VIRTUALES="102 103"

ORIGEN_VZDUMP=/datos/backups/dump
MAQUINAS="100 101 102 103"
REGISTRO_CONFIG=/var/log/backup-config.log
REGISTRO_USB=/var/log/copia-usb.log
# Las copias son diarias: con 30 horas da tiempo a que termine la de esta noche
MAXIMO_HORAS_COPIA=30

SERVIDOR_HTTPS=192.168.0.252:443
NOMBRE_HTTPS=home.casa.juanmarosado.com
# Se renueva solo cuando faltan 30 días: si quedan 14, algo ha fallado
MINIMO_DIAS_CERTIFICADO=14

# Escribe una línea con la fecha en el registro
apuntar() {
  echo "$(date '+%F %T') $*" >> "$REGISTRO"
}

# Manda el aviso a root: Proxmox lo reenvía a Telegram.
# El asunto lleva emojis, así que va codificado en UTF-8 (RFC 2047).
avisar() {
  local asunto="$1"
  local texto="$2"
  local asuntoCodificado
  asuntoCodificado="=?UTF-8?B?$(printf '%s' "$asunto" | base64 -w0)?="
  printf 'Subject: %s\nContent-Type: text/plain; charset=UTF-8\n\n%s\n' "$asuntoCodificado" "$texto" | sendmail root
}

# Decide si hay que avisar. Si el texto del problema está vacío, todo va bien.
revisar() {
  local nombre="$1"
  local titulo="$2"
  local problema="$3"
  local marca="$ESTADO/$nombre"
  if [ -n "$problema" ]; then
    if [ ! -e "$marca" ] || [ -n "$(find "$marca" -mtime +$((DIAS_RECORDATORIO - 1)))" ]; then
      apuntar "PROBLEMA $titulo: $problema"
      avisar "⚠️ $titulo" "$problema" && touch "$marca"
    fi
  elif [ -e "$marca" ]; then
    apuntar "ARREGLADO $titulo"
    avisar "✅ $titulo: arreglado" "Ya no se detecta el problema." && rm "$marca"
  fi
}

# Dice qué disco hay en un puerto SATA (por ejemplo, ata5)
nombreDisco() {
  local puerto="$1"
  local disco
  for disco in /sys/block/sd*; do
    if readlink -f "$disco" | grep -q "/$puerto/"; then
      echo "$(xargs < "$disco/device/model") ($puerto)"
      return
    fi
  done
  echo "$puerto"
}

# Lee los mensajes del kernel del último día. Se quita solo la advertencia de los
# registros cortados por un apagón: cron la mandaría a Telegram cada hora.
mensajesKernel() {
  journalctl _TRANSPORT=kernel --since "24 hours ago" --no-pager --quiet -o cat \
    2> >(grep -v "is truncated, ignoring file" >&2)
}

# Cuenta las veces que se ha reiniciado cada enlace SATA
problemaDiscos() {
  local reinicios
  local puerto
  mensajesKernel | grep -oE '^ata[0-9]+: hard resetting link' | cut -d: -f1 | sort | uniq -c \
    | while read -r reinicios puerto; do
      if [ "$reinicios" -ge "$MAXIMO_REINICIOS_DISCO" ]; then
        echo "El disco $(nombreDisco "$puerto") ha reiniciado la conexión $reinicios veces en 24 horas. Revisa el cable de datos y el puerto."
      fi
    done
}

# Espacio que ZFS todavía puede repartir: de ahí salen las copias
problemaPool() {
  local libreGb
  libreGb=$(($(zfs list -Hp -o avail "$POOL") / 1024 / 1024 / 1024))
  if [ "$libreGb" -lt "$MINIMO_GB_POOL" ]; then
    echo "Al pool $POOL le quedan $libreGb GB para copias."
  fi
}

# Saca "punto de montaje|porcentaje" de cada disco de una VM, con el agente QEMU
usoDiscosMaquina() {
  local id="$1"
  timeout 20 qm agent "$id" get-fsinfo \
    | python3 -c '
import json, sys
for disco in json.load(sys.stdin):
  if disco.get("total-bytes"):
    print(disco["mountpoint"], disco["used-bytes"] * 100 // disco["total-bytes"], sep="|")'
}

# /srv/media no cuenta: son las películas y está casi lleno a propósito
problemaEspacio() {
  local usoNodo
  local id
  local montaje
  local uso
  usoNodo=$(df --output=pcent / | tail -1 | tr -dc '0-9')
  if [ "$usoNodo" -ge "$MAXIMO_USO_DISCO" ]; then
    echo "El disco del nodo está al $usoNodo %."
  fi
  for id in $MAQUINAS_VIRTUALES; do
    usoDiscosMaquina "$id" | while IFS='|' read -r montaje uso; do
      if [ "$montaje" != /srv/media ] && [ "$uso" -ge "$MAXIMO_USO_DISCO" ]; then
        echo "En la VM $id, $montaje está al $uso %."
      fi
    done
  done
}

# Horas que han pasado desde la última línea de un registro que contiene un texto
horasDesdeUltimoOk() {
  local registro="$1"
  local texto="$2"
  local fecha
  fecha=$(grep -F "$texto" "$registro" | tail -1 | cut -d' ' -f1,2)
  if [ -z "$fecha" ]; then
    echo 9999
  else
    echo $((($(date +%s) - $(date -d "$fecha" +%s)) / 3600))
  fi
}

problemaCopias() {
  local id
  for id in $MAQUINAS; do
    if [ -z "$(find "$ORIGEN_VZDUMP" -name "vzdump-*-$id-*.zst" -mmin -$((MAXIMO_HORAS_COPIA * 60)))" ]; then
      echo "La máquina $id no tiene copia reciente."
    fi
  done
  if [ "$(horasDesdeUltimoOk "$REGISTRO_CONFIG" "OK configuracion")" -ge "$MAXIMO_HORAS_COPIA" ]; then
    echo "Falta la copia de la configuración del nodo."
  fi
  if [ "$(horasDesdeUltimoOk "$REGISTRO_CONFIG" "OK volcado")" -ge "$MAXIMO_HORAS_COPIA" ]; then
    echo "Falta el volcado de la base de datos de Nextcloud."
  fi
  if [ "$(horasDesdeUltimoOk "$REGISTRO_USB" "OK copia-")" -ge "$MAXIMO_HORAS_COPIA" ]; then
    echo "Falta la copia en el pendrive."
  fi
}

# Si NPM no responde no se avisa aquí: de eso ya se encarga Uptime Kuma
problemaCertificado() {
  local certificado
  certificado=$(timeout 20 openssl s_client -connect "$SERVIDOR_HTTPS" -servername "$NOMBRE_HTTPS" < /dev/null 2> /dev/null | openssl x509 2> /dev/null)
  if [ -n "$certificado" ] && ! openssl x509 -checkend $((MINIMO_DIAS_CERTIFICADO * 86400)) -noout <<< "$certificado" > /dev/null; then
    echo "El certificado de $NOMBRE_HTTPS caduca en menos de $MINIMO_DIAS_CERTIFICADO días y no se ha renovado."
  fi
}

mkdir -p "$ESTADO"
revisar disco "Disco con cortes" "$(problemaDiscos)"
revisar pool "Poco espacio para copias" "$(problemaPool)"
revisar espacio "Disco casi lleno" "$(problemaEspacio)"
revisar copias "Copias sin hacer" "$(problemaCopias)"
revisar certificado "Certificado a punto de caducar" "$(problemaCertificado)"
