# Oficio — Generador de Papel Oficio Legal (Venezuela)

**Aplicación en línea:** [https://oficiove.vercel.app/](https://oficiove.vercel.app/)

Herramienta web gratuita para redactar y exportar documentos legales venezolanos en formato **Papel Oficio / Papel Sellado (330 × 216 mm)** en PDF, listos para notarías y registros públicos.

## Características

- **Formato oficial venezolano:** 30 líneas en anverso (páginas impares) y 34 líneas en reverso (páginas pares), con tope de 16 palabras por línea.
- **Márgenes diferenciados:**
  - **Anverso:** superior 5,5 cm · inferior 1,5 cm · izquierdo 3,0 cm · derecho 2,0 cm.
  - **Reverso:** superior 2,5 cm · inferior 1,5 cm · izquierdo 2,0 cm · derecho 3,0 cm.
- **Tipografía y diseño:** Times New Roman 12 pt justificado, bloque de visado de abogado (I.P.S.A.) en la primera página, foliado en números y letras (`1 / UNO`) y numeración opcional de líneas.
- **Privacidad:** El borrador se guarda únicamente en `localStorage` del navegador (24 h) y el PDF se genera en memoria sin almacenar copias en el servidor.

Base legal: *Ley de Timbres Fiscales* (Gaceta Oficial N° 6 del 18/11/2014), Cap. II, Art. 31, Parágrafo Primero.

## Desarrollo local

```bash
uv sync
uv run uvicorn app:app --reload
```

Abre `http://localhost:8000` en tu navegador.
