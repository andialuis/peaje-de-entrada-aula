# Peaje de Entrada al Aula (v2.0 · 100 % Offline)

[![Offline](https://img.shields.io/badge/Offline-100%25_Sin_Red-0D1E36.svg)](index.html)
[![Licencia: MIT](https://img.shields.io/badge/Licencia-MIT-059669.svg)](LICENSE)

Aplicación web de **1 solo archivo (`index.html`, cero dependencias externas y cero rastreo)** para dirigir los primeros 5 minutos de clase con **práctica de recuperación** (Roediger & Karpicke, 2006; Yang et al., 2021) y **marcador cooperativo de curso** (*Didáctica con Viveza Criolla*, Cap. VIII y pág. 30).

**Probar en vivo (GitHub Pages):** https://andialuis.github.io/peaje-de-entrada-aula/

![Vista de aula de Peaje de Entrada al Aula](docs/preview.png)

## Novedades técnicas (v2.0)

- **Consignas dinámicas (2 a 5 preguntas):** agrega o quita consignas en vivo sin límites rígidos.
- **Marcador Cooperativo del Curso:** registra rápidamente cuántas respuestas quedaron en *Ya está*, *Casi está* y *Aún no está* frente a la meta grupal (cero ranking individual).
- **Importar y Exportar `.json` + `localStorage`:** comparte secuencias con otros docentes o cárgales en segundos en cualquier aula sin conexión.
- **Modo Proyector (`F`), Contraste (`T`), atajos de teclado (`Espacio`, `R`, `K`), timbre opcional y Plan B imprimible en papel.**

## 3 formas de usarlo en tu aula

1. **En línea (1 clic):** abre https://andialuis.github.io/peaje-de-entrada-aula/ desde cualquier navegador o proyector.
2. **100 % offline en USB o PC:** descarga únicamente [`index.html`](index.html) y ábrelo con doble clic (no requiere servidor, internet ni instalación).
3. **Comparte secuencias con colegas:** descarga [`plantillas/ejemplo-secuencia.json`](plantillas/ejemplo-secuencia.json), edítalo con tus 2 a 5 consignas y cárgalo desde el botón **Importar `.json`**.

## Pruebas automáticas locales

```bash
python -m unittest discover -s tests -v
```
