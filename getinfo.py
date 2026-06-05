import subprocess
import re
import customtkinter as ctk
with open('/proc/cpuinfo', 'r') as f:
    nb_proc = sum(1 for line in f if line.startswith('processor'))

mem_info = {}
with open('/proc/meminfo', 'r') as f:
    for line in f:
        parts = line.split()
        if parts:
            mem_info[parts[0]] = parts[1]

mem_total = mem_info.get('MemTotal:', 'N/A')
mem_available = mem_info.get('MemAvailable:', 'N/A')
mem_free = mem_info.get('MemFree:', 'N/A')

df_output = subprocess.check_output(['df', '-h', '/']).decode('utf-8').splitlines()
taille_racine = df_output[1].split()[3]
arch = subprocess.check_output(['uname', '-m']).decode('utf-8').strip()

ps_output = subprocess.check_output(['ps', '-e']).decode('utf-8').splitlines()
nb_processus = len(ps_output) - 1       #enlever la ligne d'en-tête de ps

try:
    dpkg_output = subprocess.check_output(['dpkg-query', '-l']).decode('utf-8').splitlines()
    nb_logiciel = sum(1 for line in dpkg_output if line.startswith('ii'))
except FileNotFoundError:
    nb_logiciel = "N/A (dpkg non trouvé)"
try:

    ip_output = subprocess.check_output(['ip', '-4', 'addr', 'show']).decode('utf-8')
    matches = re.findall(r'inet\s+(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})', ip_output)
    ips = [ip for ip in matches if ip != "127.0.0.1"]
    if ips:
        ip_addr = ips[0]
except Exception:
    pass

VERT = '\033[0;32m'
RESET = '\033[0m'

#interface
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Dashboard Système Ubuntu")
app.geometry("500x520")
app.resizable(False, False)

title_label = ctk.CTkLabel(
    app,
    text="MONITORING SYSTÈME",
    font=("Courier New", 20, "bold"),
    text_color="#F54927" 
)
title_label.pack(pady=20)
data_to_display = {
    "Nombre de cœurs :": nb_proc,
    "Mémoire Totale :": mem_total,
    "Mémoire disponible :": mem_available,
    "Mémoire libre :": mem_free,
    "Taille du disque :": taille_racine,
    "Architecture :": arch,
    "Nombre de processus :": nb_processus,
    "Nombre de logiciels :": nb_logiciel,
    "Adresse IP :": ip_addr

}

for label_text, value in data_to_display.items():
    row_frame = ctk.CTkFrame(app, fg_color="transparent")
    row_frame.pack(fill="x", padx=40, pady=6)

    lbl = ctk.CTkLabel(
        row_frame,
        text=label_text,
        font=("Helvetica", 13, "bold"),
        text_color="#F5E427"
    )
    lbl.pack(side="left")

    val = ctk.CTkLabel(
        row_frame,
        text=str(value),
        font=("Helvetica", 13),
        text_color="#ffffff" #blanc
    )
    val.pack(side="right")

app.mainloop()
