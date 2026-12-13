#!/bin/bash
# Curva más silenciosa para el ventilador de la CPU (nodo pve, placa ASRock AB350M Pro4-F).
#
# La curva de la BIOS no baja del 50 % (unas 1780 rpm) aunque la CPU esté a 40 °C.
# Este script cambia los puntos de la curva que guarda el propio chip de la placa
# (Nuvoton NCT6779, modo SmartFan IV). La curva la sigue aplicando la placa:
# si el script falla o no se ejecuta, se queda la de la BIOS, que es más ruidosa
# pero igual de segura.
#
# La ejecuta ventiladores.service en cada arranque, porque al reiniciar se pierde.
set -euo pipefail

# Puntos de la curva: temperatura de la CPU en milésimas de grado y velocidad (0-255).
# 30 % hasta 40 °C, 45 % a 55 °C, 67 % a 68 °C y 100 % desde 80 °C.
temperaturas=(40000 55000 68000 80000 80000)
velocidades=(77 115 170 255 255)

# Busca la carpeta del chip de la placa entre los sensores del sistema
buscarSensorPlaca() {
  local carpeta
  for carpeta in /sys/class/hwmon/hwmon*; do
    if [ "$(cat "$carpeta/name")" = "nct6779" ]; then
      echo "$carpeta"
      return 0
    fi
  done
  return 1
}

modprobe nct6775

if ! sensor="$(buscarSensorPlaca)"; then
  echo "No se encuentra el chip nct6779: se queda la curva de la BIOS" >&2
  exit 1
fi

# pwm2 es el conector CPU_FAN1. El modo 5 (SmartFan IV) es el que ya pone la BIOS.
if [ "$(cat "$sensor/pwm2_enable")" != "5" ]; then
  echo "pwm2 no está en modo SmartFan IV: no se toca" >&2
  exit 1
fi

for punto in 1 2 3 4 5; do
  indice=$((punto - 1))
  echo "${temperaturas[$indice]}" > "$sensor/pwm2_auto_point${punto}_temp"
  echo "${velocidades[$indice]}" > "$sensor/pwm2_auto_point${punto}_pwm"
done

echo "Curva aplicada: $(cat "$sensor/fan2_input") rpm con la CPU a $(( $(cat "$sensor/temp13_input") / 1000 )) °C"
