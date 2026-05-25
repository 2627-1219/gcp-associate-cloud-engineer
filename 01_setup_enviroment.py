import subprocess
import json

resultado = subprocess.run("gcloud auth list --format=json", shell=True, capture_output=True, text=True)
cuentas = json.loads(resultado.stdout)
print(cuentas)
# shell=True permite ejecutar el comando en la terminal, capture_output=True captura la salida del comando, text=True devuelve la salida como texto en lugar de bytes.
# capture_output=true captura lo que imprime 
# text=true lo convierte a texto normal

# muestra cada cuenta con un print legible

for cuenta in cuentas:
    print(f"Cuenta: {cuenta['account']} - Activa: {cuenta['status'] == 'ACTIVE'}")  

# ver el proyecto activo. El comando es gcloud config get-value project
resultado = subprocess.run("gcloud config get-value project", shell=True, capture_output=True, text=True)
print(f"Proyecto activo: {resultado.stdout}")

# listar todos tus proyectos. El comando es gcloud projects list --format=json
resultado = subprocess.run("gcloud projects list --format=json", shell=True, capture_output=True, text=True)
proyectos = json.loads(resultado.stdout)
# print(proyectos)

# Recórrelos con un bucle y muestra solo projectId, name y lifecycleState
for proyecto in proyectos:
    print(f"ID: {proyecto['projectId']} - Nombre: {proyecto['name']} - Estado: {proyecto['lifecycleState']}")   

# listar las APIs habilitadas en el proyecto activo. El comando es gcloud services list --enabled --format=json.
resultado = subprocess.run("gcloud services list --enabled --format=json", shell=True, capture_output=True, text=True)
apis = json.loads(resultado.stdout)
# print(apis)

# Recórrelas con un bucle y muestra solo config.name
for api in apis:
    print(f"API habilitada: {api['config']['name']}")
    