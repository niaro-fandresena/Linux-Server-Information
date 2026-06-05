#!/bin/bash

nb_proc=$(nproc)
mem_total=$(grep MemTotal /proc/meminfo | awk '{print $2}') #kilo-octets
mem_available=$(grep MemAvailable /proc/meminfo | awk '{print $2}')
mem_free=$(grep MemFree /proc/meminfo | awk '{print $2}')
taille_racine=$(df -h / | awk 'NR==2 {print $4}')
arch=$(uname -m)
nb_processus=$(echo "$(ps -e | wc -l) - 1 " | bc -l)
nb_logiciel=$(dpkg-query -l | grep "^ii" | wc -l)
ip_addr=$(ip -4 addr show | grep -oP '(?<=inet\s)\d+(\.\d+){3}' | head -n 1)

#Couleurs
RESET='\033[0m'
VERT='\033[0;32m'

echo "${VERT}Nombre de coeurs :  ${RESET}$nb_proc"
echo "${VERT}NMémoire Total :  ${RESET}$mem_total"
echo "${VERT}NMémoire disponible :  ${RESET}$mem_available"
echo "${VERT}NMémoire libre :  ${RESET}$mem_free"
echo "${VERT}NTaille du disque :  ${RESET}$taille_racine"
echo "${VERT}NArchitecture :  ${RESET}$arch"
echo "${VERT}NNombre de processus :  ${RESET}$nb_processus"
echo "${VERT}NNombre de logiciel :  ${RESET}$nb_logiciel"
echo "${VERT}Adresse ip : ${RESET}$ip_addr"
