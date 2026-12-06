# Dockerfile para el capitulo 6
# Inicia con un modelo predefinido
FROM python:3.10-slim

#Establece el directorio de trabajo en Docker
WORKDIR /code

# Copia desde el directorio de contexto al directorio de trabajo Docker
COPY requirements.txt /code/

# Instala las librerias de Python contenidas en requirements.txt
RUN pip3 install --no-cache-dir --upgrade -r requirements.txt

# Copia los scripts y las bases de datos del directorio
COPY *.py /code/
COPY *.db /code/

# Echa a andar el servidor WEb Unicorn e inicia la aplicación
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]
