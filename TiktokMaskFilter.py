#-*- coding: utf-8 -*-
# Created on Tue Sep 19 16:18:16 2023
# @author: Monjaraz Briseno Luis Fernando

import cv2 as cv
import numpy as np

# Carga del clasificador de cascada para detección de rostros
cascPath = cv.data.haarcascades + 'haarcascade_frontalface_default.xml'
faceCascade = cv.CascadeClassifier(cascPath)

if faceCascade.empty():
    print('Error: No se pudo cargar el clasificador de cascada')
    exit()

# Carga de la imagen del filtro
filtro = cv.imread("Felyne Emote.png", cv.IMREAD_UNCHANGED)

if filtro is None:
    print('Error: No se pudo cargar la imagen del filtro')
    exit()

video_capture = cv.VideoCapture(0, cv.CAP_DSHOW)

if not video_capture.isOpened():
    print('Error: No se pudo acceder a la cámara')
else:
    while True:
        ret, frame = video_capture.read()
        
        if not ret:
            print('Error: No se pudo leer el frame')
            break
        
        frame = cv.flip(frame, 1)
        imagenGrises = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
        
        faces = faceCascade.detectMultiScale(
            imagenGrises,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30)
        )
        
        for (x, y, w, h) in faces:
            # Redimensionar el filtro al tamaño del rostro detectado
            filtro_resized = cv.resize(filtro, (w, h))
            roi = frame[y:y+h, x:x+w]
            
            # Aplicar el filtro usando alpha blending
            if filtro_resized.shape[2] == 4:  # Si tiene canal alfa
                alpha = filtro_resized[:, :, 3] / 255.0
                for c in range(3):
                    roi[:, :, c] = (alpha * filtro_resized[:, :, c] + 
                                    (1 - alpha) * roi[:, :, c]).astype('uint8')
            else:
                # Si no tiene canal alfa, reemplazar directamente
                roi[:] = filtro_resized[:, :, :3]
        
        cv.imshow('Video', frame)
        
        if cv.waitKey(1) & 0xFF == ord('q'):
            break

video_capture.release()
cv.destroyAllWindows()