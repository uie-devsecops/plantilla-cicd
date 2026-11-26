# Plantilla — Pipeline CI/CD seguro (Tema 16)

Repositorio **plantilla** para el laboratorio autoguiado del Tema 16 de la asignatura
*Seguridad en el Software y Desarrollo Seguro de Aplicaciones*.

> **Aviso:** esta aplicacion es **deliberadamente vulnerable** y existe solo con fines
> docentes. No la despliegues en un entorno real.

## Que hay aqui

- `app.py`, `config.py` — una mini-aplicacion Python con fallos a proposito
  (una inyeccion SQL, un hash MD5, un `yaml.load` inseguro y **secretos escritos
  en el codigo**).
- `requirements.txt` — dependencias con **versiones antiguas y vulnerables**.
- `.github/workflows/pipeline.yml` — el **pipeline de CI/CD** con tres comprobaciones
  de seguridad y un despliegue simulado.

## El pipeline

En cada `push` o pull request se ejecutan, en paralelo:

| Comprobacion | Herramienta | Que busca |
|---|---|---|
| **SAST** | Bandit | Fallos en el codigo (inyeccion, MD5, yaml inseguro) |
| **SCA** | Trivy | Vulnerabilidades conocidas (CVE) en las dependencias |
| **Secretos** | Trivy | Credenciales escritas en el codigo |

El trabajo **`deploy`** (despliegue simulado) solo se ejecuta si las tres pasan
(`needs: [sast, sca, secrets]`). Esa es la **politica de bloqueo del despliegue**.

## La practica

1. Usa este repositorio como plantilla (boton **«Use this template»**).
2. Mira la pestana **Actions**: el pipeline fallara y el despliegue quedara bloqueado.
3. Interpreta los hallazgos de las tres comprobaciones.
4. Modifica la **politica de bloqueo** (las lineas marcadas `>>> POLITICA DE BLOQUEO <<<`
   en el workflow) y observa el efecto.
5. Arregla los problemas de verdad (quita el secreto, sube las dependencias) y comprueba
   que el pipeline pasa a verde y el despliegue se ejecuta.

Sigue el guion del estudiante para el paso a paso.
