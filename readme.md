# Nuclear Explosion Dataset

Este dataset contiene registros de explosiones nucleares. La feature escogida por el autor como objetivo para el story telling de este análisis es "purpose" que por motivos de ux fue procesada para reducirse a 3 categorías.

## Correlaciones

![](./frames/extended_correlation_heatmap.png)

Las correlaciones más interesantes son:

<details>
<summary><b>1. Políticas de control de pruebas (year, depth y type)</b></summary>

Conforme las negociaciones entre paises se fue desarrollando, los acuerdos empujaron a reducir las pruebas en la atmósfera (type_ATMOSPH, type_AIRDROP con correlación negativa) y se optó por pruebas menos contaminantes bajo tierra (type_SHAFT y type_TUNNEL con correlación positiva).

</details>

<details>
<summary><b>2. Excepción en 1960 y las pruebas de Francia</b></summary>

Si bien el análisis numérico no lo muestra, a finales de la década de los 50s e inicios de la 60s, las explosiones se redujeron drásticamente por negociaciones en proceso. Pero, en 1960 las únicas 3 explosiones fueron causadas por Francia y dejaron uno de los casos de corrupción relacionados más indignantes. (Nota periodistica en: [El impacto de las pruebas nucleares realizadas por Francia aún persiste en Argelia](https://www.aa.com.tr/es/mundo/el-impacto-de-las-pruebas-nucleares-realizadas-por-francia-a%C3%BAn-persiste-en-argelia/2144080#:~:text=Los%20historiadores%20argelinos%2C%20sin%20embargo%2C%20estiman%20el,desierto%20del%20Sahara%2C%20al%20suroeste%20de%20Argelia.))

```text
Length: 1, dtype: str
(Pdb) total_1960
     date_long  year  id_no country  ... purpose             name     type   purpose_category
300   19600213  1960  60001  FRANCE  ...      WE   GERBOISE BLEUE    TOWER   Safety & Effects
301   19600401  1960  60002  FRANCE  ...      WR  GERBOISEBLANCHE  SURFACE  Weaponry & Combat
302   19601227  1960  60003  FRANCE  ...      WE   GERBOISE ROUGE    TOWER   Safety & Effects

[3 rows x 17 columns]
(Pdb) france_1960
     date_long  year  id_no country  ... purpose             name     type   purpose_category
300   19600213  1960  60001  FRANCE  ...      WE   GERBOISE BLEUE    TOWER   Safety & Effects
301   19600401  1960  60002  FRANCE  ...      WR  GERBOISEBLANCHE  SURFACE  Weaponry & Combat
302   19601227  1960  60003  FRANCE  ...      WE   GERBOISE ROUGE    TOWER   Safety & Effects
```
</details>



## Preguntas

### ¿Cuál es la justificación histórica para los picos y valles del conteo de explosiones?

![](./frames/nuclear_explosions_over_time.png)

#### 60s

<details>
<summary>Crisis de los misiles de Cuba</summary>
En el año 1962 avione espías estado unidenses fotografiaron bases de pruebas nucleares soviéticas en Cuba, lo que disparo el número de detonaciones.
</details>


<details>
<summary>Tratado de prohibición parcial</summary>
Después de la crisis de misiles de cuba y el pico de detonaciones la presión pública general obligó a los países líderes de la carrera a prohibir las detonaciones atmosféricas entre otros acuerdos que resultaron en controles de producción y pruebas que obligaban a los países con progrmas nucleares a registrar con cierta transparencia.
</details>

#### 90s

El fin de la guerra fría y el tratado de prohibición completa de la ONU redujo en gran medida las detonaciones. Pero...


### ¿Por qué las detonaciones no cesaron en después del tratado de de prohibición?

![](./frames/explosions_since_1996.png)

1. En 1998 la tensión entre India, China y Pakistán aumentó lo que provocó que en India se realizaran pruebas nucleares lo que provocó la respuesta de Pakistán y China. (Nota: Aunque en los medios consultados [google] se describe la respuesta de Pakistán y China como explosiones disuasorias, el autor de este análisis no cree que la intención realmente fuera disuadir.)

2. La última prueba nuclear de Francia fue el 27 de enero de 1996. Después de esta desmantelaron y cerraron por completo sus sitios de prueba.


### ¿Qué propósito tenían las pruebas nucleares?

![](./frames/explosion_count_weaponry_&_combat_vs_total.png)

La mayoría de explosiones fueron causadas con la intención de atacar, demostrar capacidades nucleares o "disuadir".

![](./frames/explosion_count_safety_&_effects_vs_total.png)

![](./frames/explosion_count_civilian_&_scientific_vs_total.png)

Las otras dos categorías fueron pruebas con fines de estudio.
