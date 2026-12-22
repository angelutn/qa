# DemoQA – Form Test Automation

## Descripción

Proyecto de práctica de automatización funcional de un formulario web utilizando Python y Playwright.

## Aplicación bajo prueba

https://demoqa.com/automation-practice-form

## Tecnologías

- Python
- Playwright
- Visual Studio Code
- Git y GitHub

## Cobertura documentada

- Interacción con campos del formulario.
- Selección de género y fecha de nacimiento.
- Selección de materias y pasatiempos.
- Carga de archivo de prueba.
- Selección de estado y ciudad.
- Envío del formulario y verificación del modal de confirmación.

## Archivos

- `test_demoqa_form.py`: script de automatización.
- `test-data/upload.txt`: archivo utilizado para probar la carga.
- `DemoQA_Form_Automation.pdf`: informe del ejercicio.
- `DemoQA_Automation_Evidence.mp4`: video de evidencia.

## Instalación

```bash
pip install playwright
python -m playwright install chromium
```

## Ejecución

Desde esta carpeta:

```bash
python test_demoqa_form.py
```

El script utiliza un archivo de prueba incluido en el repositorio, por lo que no depende de una ruta personal de Windows.

## Resultados

El PDF y el video documentan la ejecución registrada. El script debe volver a ejecutarse en un entorno local para confirmar su funcionamiento con la versión actual del sitio DemoQA; no se afirma una ejecución nueva con esta actualización del repositorio.
