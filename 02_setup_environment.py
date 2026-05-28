import subprocess
import json

# ── Función reutilizable 
def ejecutar_gcloud(comando): # crea una funcion que recibe un parametro llamado comando
    resultado = subprocess.run(comando, shell=True, capture_output=True, text=True) # ejecuta el comando en la terminal
    if resultado.returncode == 0: # comando exitoso
        return json.loads(resultado.stdout) # si funciono, toma la salida  del comando y la convierte en un lista que puedes recorrer con for 
    else:
        print(f"Error al ejecutar el comando: {resultado.stderr}") # imprimir error si falla
        return []

# ver cuentas de facturación

cuentas = ejecutar_gcloud("gcloud billing accounts list --format=json")
for cuenta in cuentas:
    print(f"cuenta: {cuenta['name']} - id: {cuenta['displayName']} - estado: {cuenta['open']}")

# vincular una cuenta de facturación a un proyecto

vinculacion = subprocess.run('gcloud beta billing projects link aldair-ace-practice'
                             ' --billing-account=0182E0-1EF084-B16675', shell=True, capture_output=True, text=True)
if vinculacion.returncode == 0:
    print("Proyecto vinculado a la cuenta de facturación exitosamente.")
else:
    print(f"Error al vincular el proyecto: {vinculacion.stderr}")   
