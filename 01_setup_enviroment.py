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

# ── Cuentas autenticadas 
cuentas = ejecutar_gcloud("gcloud auth list --format=json")
for cuenta in cuentas:
    print(f"Cuenta: {cuenta['account']} - Activa: {cuenta['status'] == 'ACTIVE'}")

# ── Proyecto activo 
resultado = subprocess.run("gcloud config get-value project", shell=True, capture_output=True, text=True)
print(f"Proyecto activo: {resultado.stdout.strip()}") # strip() para eliminar espacios y saltos de línea

# ── Lista de proyectos 
proyectos = ejecutar_gcloud("gcloud projects list --format=json")
for proyecto in proyectos:
    print(f"ID: {proyecto['projectId']} - Nombre: {proyecto['name']} - Estado: {proyecto['lifecycleState']}")

# ── APIs habilitadas ──────────────────────────────────────────────────────────
apis = ejecutar_gcloud("gcloud services list --enabled --format=json")
for api in apis:
    print(f"API habilitada: {api['config']['name']}")

# organizacion id ──────────────────────────────────────────────────────────

organizacion = ejecutar_gcloud("gcloud organizations list --format=json")
for org in organizacion:
    print(f"organizacion: {org['displayName']} - id: {org['name']} - estado: {org['lifecycleState']}")

# listar las carpetas de una organizacion 
carpetas = ejecutar_gcloud("gcloud resource-manager folders list --organization=710139363292 --format=json")
for carpeta in carpetas:
    print(f"carpeta: {carpeta['displayName']} - id: {carpeta['name']} - estado: {carpeta['lifecycleState']}")

# listar las politizcas de una organizacion
politicas = ejecutar_gcloud("gcloud org-policies list --organization=710139363292 --format=json")
#print(politicas) # para ver las claves reales que trae el comando
for politica in politicas:
    print(f"politica: {politica['constraint']} - id: ")

# uso una org policy para bloquear la creacion de instances en cierta region

# comando para ver roles asignados a un proyecto
roles = ejecutar_gcloud("gcloud projects get-iam-policy  aldair-ace-practice --format=json")
#print(roles) # para ver las claves reales que trae el comando
for role in roles["bindings"]:
    print(f"member: {role['members']} - role: {role['role']}")

# asignar un rol a un usuario en un proyecto

asignacion = subprocess.run('gcloud projects add-iam-policy-binding aldair-ace-practice'
                             ' --member="user:aldairruiz1127@gmail.com"'
                               ' --role="roles/viewer"', shell=True, capture_output=True, text=True)
print(f'roles asignados:{asignacion.stdout}-- con exito')                        
#print(asignacion.stderr) # para ver si hubo un error

# remover un rol a un usuario en un proyecto
remover = subprocess.run('gcloud projects remove-iam-policy-binding aldair-ace-practice'
                             ' --member="user:aldairruiz1127@gmail.com"'
                               ' --role="roles/viewer"', shell=True, capture_output=True, text=True)
print(f'roles removidos:{remover.stdout}-- con exito')                        
#print(remover.stderr) # para ver si hubo un error

# habilitar api de organizacion policy para bloquear la creacion de instances en cierta region

#habilitar_api = subprocess.run('gcloud services enable orgpolicy.googleapis.com --project=aldair-ace-practice', shell=True, capture_output=True, text=True)
#print(f'API habilitada:{habilitar_api.stdout}-- con exito')
#print(habilitar_api.stderr) # para ver si hubo un error

deshabilitar_api = subprocess.run('gcloud services disable orgpolicy.googleapis.com --project=aldair-ace-practice', shell=True, capture_output=True, text=True)
print(f'API deshabilitada:{deshabilitar_api.stdout}-- con exito')
print(deshabilitar_api.stderr) # para ver si hubo un error

# comando para ver quotas de un proyecto
quotas = ejecutar_gcloud("gcloud compute project-info describe  --format=json")
print(quotas) # para ver las claves reales que trae el comando
#for quota in quotas["quotas"]:
 #   print(f"quota: {quota['metric']} - limit: {quota['limit']} - usage: {quota['usage']}")  
