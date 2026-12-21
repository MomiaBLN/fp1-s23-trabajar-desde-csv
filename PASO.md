# Paso 7 · Preguntar a los datos: introducción a las bases de datos

**Sesión 24 (lunes 21 de diciembre).** Las mismas 200 partidas de la sesión 23, ahora en una **base de datos** SQLite (un solo archivo, `partidas.db`). No hace falta instalar nada: Python ya trae SQLite.

```bash
git fetch                      # si el Codespace es de la sesión 23
git switch paso-7-base-de-datos
```

## Actividad 1 · Del CSV a la tabla (25 min)

1. **La tabla (10 min).** Abrid `tabla_sin_normas.sql`: una tabla `partidas` con una columna por campo y su tipo (recuerdo de la sesión 13: cada dato con su tipo).
2. **Importar (15 min).**

   ```bash
   python importar.py tabla_sin_normas.sql
   ```

   **Predicción antes de ejecutar:** ¿qué pasa con las cinco líneas defectuosas? ¿Las rechaza la base de datos o hay que limpiarlas antes?

   Después, lo mismo con la tabla que lleva las normas dentro (`STRICT` y `CHECK`):

   ```bash
   python importar.py tabla_con_normas.sql
   ```

   ¿Qué líneas rechaza **el programa** y cuáles **la base de datos**? ¿Por qué?

## Actividad 2 · Las mismas preguntas en SQL (35 min)

Abrid la consola y escribid una consulta por pregunta (cada consulta termina en `;`, `salir` para terminar):

```bash
python sql.py
```

- El **récord**.
- Las **partidas de Zoe**.
- La **media de puntos**.
- El **top 5** con `ORDER BY` y `LIMIT`.

Las respuestas deben coincidir con las de la sesión 23 (Íñigo 9996 · Zoe 12 · media 5427,5). Si no coinciden, ¿quién tiene razón? Probad también con la tabla sin normas (`python importar.py tabla_sin_normas.sql`): ¿cuál es ahora el récord?

Para comprobar: `python sql.py preguntas.sql` ejecuta las consultas de referencia, y `pytest` pasa los tests.

## Actividad 3 · Lo que hace la base de datos por nosotros (25 min)

- **¿Quién hace el bucle?** Comparad `preguntas.py` (sesión 23) con `preguntas.sql`. En la consulta se dice **qué** se quiere, no **cómo** buscarlo.
- **El esquema de la sesión 16:** cliente → acción → servidor → SQL → base de datos. Ahora sabéis qué viaja en la flecha SQL.
- **Cuánto cuesta:** la base de datos vive en disco, como el CSV, pero organiza los datos (**índices**) para no recorrerlo todo en cada pregunta. En la consola:

  ```sql
  EXPLAIN QUERY PLAN SELECT * FROM partidas WHERE jugador = 'Zoe';
  CREATE INDEX idx_jugador ON partidas(jugador);
  EXPLAIN QUERY PLAN SELECT * FROM partidas WHERE jugador = 'Zoe';
  ```

  Primero `SCAN` (recorre toda la tabla); con el índice, `SEARCH ... USING INDEX`.

## Gemelo en código

```sql
SELECT jugador, puntos FROM partidas ORDER BY puntos DESC LIMIT 1;  -- récord
SELECT COUNT(*) FROM partidas WHERE jugador = 'Zoe';               -- partidas de Zoe
SELECT AVG(puntos) FROM partidas;                                  -- media
```

Fin de la unidad 6. 31 tests en verde.
