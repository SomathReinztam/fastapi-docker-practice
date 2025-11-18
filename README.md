
# 📘 Mis Notas de Docker 

## 🧩 Tips útiles

```bash
# Ver contenedores corriendo
docker ps

# Ver TODOS los contenedores
docker ps -a

# Ver logs de un contenedor
docker logs <id>|<nombre>

# Entrar a un contenedor en ejecución
docker exec -it <id>|<nombre> /bin/bash

```


---

## 🐳 **Docker Images**

```bash
# Listar todas las imágenes
docker images

# Borrar una imagen
docker rmi <id>|<nombre>

# Borrar todas las imágenes
docker rmi $(docker images -q)

# Descargar una imagen del registry
docker pull <nombre>:<tag>

# Construir una imagen desde un Dockerfile (estar en el mismo directorio)
docker build -t <nombre>:<tag> .

# Ejecutar un comando dentro de un contenedor efímero
docker run --rm python:3.6 cat /etc/*release*
```

---

## 🏃 **Docker Run**

```bash
# Ejecutar un contenedor
docker run <imagen>

# Ejecutar en segundo plano (detached)
docker run -d <imagen>

# Ejecutar en modo interactivo (útil para bash)
docker run -it <imagen> /bin/bash

# Mapear puertos (host:container)
docker run -p 8080:80 <imagen>

# Ejecutar con nombre personalizado
docker run --name mi-contenedor <imagen>

# Montar un volumen
docker run -v /ruta/local:/ruta/contenedor <imagen>

# Pasar variables de entorno
docker run -e VARIABLE=valor <imagen>
```

---

## ⏹️ **Docker Stop / Remove**

```bash
# Parar un contenedor
docker stop <id>|<nombre>

# Borrar un contenedor
docker rm <id>|<nombre>

# Parar todos los contenedores
docker stop $(docker ps -aq)

# Borrar todos los contenedores
docker rm $(docker ps -aq)
```

---

## 📦 **Docker Compose**

```bash
# Levantar servicios
docker compose up

# Levantar en segundo plano
docker compose up -d

# Detener y eliminar contenedores, redes, etc.
docker compose down
```


---

# 🐳 Guía de Dockerfile (versión mejorada)

## 📌 Principales comandos en un Dockerfile

```md
## 1. FROM
- Define la imagen base desde la cual se construirá la nueva imagen.
- Normalmente es la primera instrucción.
- Ejemplo:
  FROM python:3.10-slim
```

```md
## 2. RUN
- Ejecuta comandos en la capa de construcción.
- Útil para instalar paquetes o preparar el entorno.
- Ejemplo:
  RUN apt-get update && apt-get install -y git
```

```md
## 3. COPY
- Copia archivos del host hacia el contenedor.
- Se recomienda sobre ADD, salvo casos especiales.
- Ejemplo:
  COPY . /app
```

```md
## 4. ADD
- Similar a COPY pero permite:
  - Descomprimir archivos .tar/.tar.gz automáticamente
  - Usar URLs remotas
- Ejemplo:
  ADD data.tar.gz /data
```

```md
## 5. WORKDIR
- Establece el directorio de trabajo para las instrucciones siguientes.
- Evita el uso de `cd` en RUN.
- Ejemplo:
  WORKDIR /app
```

```md
## 6. CMD
- Comando por defecto al iniciar el contenedor.
- Puede ser sobrescrito por `docker run ...`.
- Solo puede haber uno.
- Ejemplo:
  CMD ["python", "main.py"]
```

```md
## 7. ENTRYPOINT
- Define el comando principal del contenedor.
- No suele ser sobrescrito (salvo usando --entrypoint).
- Ejemplo:
  ENTRYPOINT ["python"]
  CMD ["main.py"]  # Esto actúa como argumentos por defecto
```

```md
## 8. ENV
- Define variables de entorno persistentes en la imagen.
- Ejemplo:
  ENV PORT=8080
```

```md
## 9. EXPOSE
- Documenta qué puertos usa el contenedor.
- No expone puertos por sí mismo.
- Ejemplo:
  EXPOSE 8080
```

```md
## 10. VOLUME
- Crea un punto de montaje para datos persistentes.
- Ejemplo:
  VOLUME /data
```

```md
## 11. LABEL
- Permite agregar metadatos a la imagen.
- Útil para versionamiento, autores, etc.
- Ejemplo:
  LABEL maintainer="thomas@example.com"
```

```md
## 12. USER
- Define el usuario bajo el cual correrán los comandos.
- Mejora la seguridad al evitar root.
- Ejemplo:
  USER appuser
```

```md
## 13. ARG
- Variables usadas solo durante la construcción.
- Se pasan con: docker build --build-arg VERSION=1.0 .
- Ejemplo:
  ARG VERSION=1.0
  RUN echo "Version: $VERSION"
```

---

## 🧠 Notas importantes

### ✔ CMD vs ENTRYPOINT

| ENTRYPOINT                      | CMD                              |
| ------------------------------- | -------------------------------- |
| Define el comando principal     | Define argumentos por defecto    |
| Es persistente                  | Se puede sobrescribir fácilmente |
| Se usa para crear “ejecutables” | Se usa para flexibilidad         |

Ejemplo ideal:

```Dockerfile
ENTRYPOINT ["python"]
CMD ["app.py"]
```

---

### ✔ COPY vs ADD

Usa **COPY** por defecto.
Usa **ADD** solo cuando necesites:

* descomprimir automáticamente un archivo (`.tar`, `.tar.gz`)
* descargar contenido desde una URL

---

# 📦 Guía de Docker Compose

Docker Compose permite definir y ejecutar múltiples contenedores con un solo comando usando un archivo:
`docker-compose.yml` o `docker compose.yml`.

---

## 🧱 Estructura básica de un docker-compose.yml

```yaml
version: "3.9"

services:
  web:
    image: nginx:latest
    ports:
      - "8080:80"

  db:
    image: postgres:15
    restart: always
    environment:
      POSTGRES_USER: user
      POSTGRES_PASSWORD: pass
      POSTGRES_DB: dbname
```

---

## 🔍 Principales elementos del Compose

### **1. services**

Define los contenedores que se ejecutarán.

---

### **2. build**

Permite construir una imagen desde un Dockerfile.

```yaml
services:
  app:
    build:
      context: .
      dockerfile: Dockerfile
    ports:
      - "5000:5000"
```

---

### **3. image**

Usa una imagen existente.

```yaml
image: redis:7
```

---

### **4. ports**

Mapeo de puertos host:contenedor.

```yaml
ports:
  - "8080:80"
```

---

### **5. volumes**

Montaje de volúmenes.

```yaml
volumes:
  - ./data:/var/lib/mysql
```

---

### **6. environment**

Variables de entorno.

```yaml
environment:
  DEBUG: "true"
  PORT: 5000
```

---

### **7. env_file**

Carga variables desde archivo `.env`.

```yaml
env_file:
  - .env
```

---

### **8. depends_on**

Define el orden de arranque entre servicios.

```yaml
depends_on:
  - db
```

---

### **9. restart**

Políticas de reinicio.

```yaml
restart: always
```

Opciones:

* `no`
* `always`
* `on-failure`
* `unless-stopped`

---

## 🚀 Comandos esenciales de Docker Compose

```bash
# Levantar los servicios
docker compose up

# Levantar en segundo plano
docker compose up -d

# Ver logs
docker compose logs -f

# Detener servicios
docker compose down

# Reconstruir imágenes
docker compose build

# Reiniciar contenedor(s)
docker compose restart

# Acceder a un servicio
docker compose exec app /bin/bash
```

---

## 🧠 Ejemplo completo de proyecto con Flask + Postgres

```yaml
version: "3.9"

services:
  web:
    build: .
    ports:
      - "5000:5000"
    environment:
      - DATABASE_URL=postgres://user:pass@db:5432/mydb
    depends_on:
      - db

  db:
    image: postgres:15
    restart: always
    environment:
      POSTGRES_USER: user
      POSTGRES_PASSWORD: pass
      POSTGRES_DB: mydb
    volumes:
      - db_data:/var/lib/postgresql/data

volumes:
  db_data:
```

