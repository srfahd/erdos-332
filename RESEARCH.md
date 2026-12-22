# Registro de investigación · Erdős 332

## 21 de diciembre de 2026

La [ficha 332](https://www.erdosproblems.com/332) pregunta qué condiciones sobre un conjunto A de enteros positivos bastan para que sus diferencias recurrentes tengan huecos acotados. La [fuente original, página impresa 50](https://mathweb.ucsd.edu/~ronspubs/80_11_number_theory.pdf#page=46) también considera intersecciones finitas. El [enunciado de Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/332.lean) deja la elección de las condiciones al criterio matemático. Se consultaron el [catálogo](https://erdosproblemaday.com/board), [teorth/erdosproblems](https://github.com/teorth/erdosproblems), el [foro](https://www.erdosproblems.com/forum/thread/332) y el [informe de julio](https://www.erdosproblemaday.com/report/332).

### Selección y vías descartadas

* En 84 los atajos anidados fuerzan diferencias entre longitudes. Dos que se cruzan pueden crear nuevos caminos de paridad no deseada. No se consiguió un factor que crezca sin límite.
* En 584 el [informe existente](https://www.erdosproblemaday.com/report/584) ya trata la obstrucción por cintura grande. En 956 la [construcción parabólica de Chojecki](https://www.ulam.ai/research/erdos956.pdf) da el orden buscado.
* En 265 la cota crítica que se intentaba demostrar ya es objeto de una [formalización de Kitamura](https://github.com/KitaKen1/erdos-265-lean).
* En 332 la densidad de Banach positiva basta por el argumento de traslaciones. El informe de julio observa que acotar la cardinalidad de todo conjunto de traslaciones con intersecciones finitas basta. No es necesario, como muestran las diferencias recurrentes impares. Pedir solo que el conjunto de diferencias de las traslaciones contenga intervalos arbitrariamente largos conduce a la teoría conocida de los spacing shifts.

### Objetivo al iniciar el trabajo

Obtener una equivalencia para toda familia finita mediante conjuntos de Sidon de traslaciones, con un criterio de incrementos unitarios de sus separaciones por parejas. La construcción debe prolongar cualquier configuración inicial admisible, realizar exactamente una vez cada distancia permitida y poder crecer arbitrariamente rápido cada dos términos. Estudiar también multiplicidades prescritas y condiciones comprobables directamente en A.

### Resultados y alcance

En [proof.md](proof.md) se demuestra un criterio necesario y suficiente por cardinalidades de sumas finitas. Si hay huecos arbitrariamente largos, se prolonga cualquier semilla admisible con diferencias positivas únicas, manteniendo el control del orden de las separaciones y el crecimiento. El teorema 4 trata las multiplicidades.

Para responder directamente a la petición de hipótesis suficientes, el teorema 5 usa patrones de sumas de subconjuntos, con umbrales óptimos en las garantías uniformes. El teorema 7 usa un conjunto finito denso cuyas parejas se trasladan hacia delante individualmente, admitiendo hasta un número lineal de excepciones. Todo margen superlineal permite ejemplos sin ninguna diferencia positiva recurrente. Ambos admiten intersecciones finitas. Ninguno exige densidad de Banach positiva del conjunto de partida.

### Controles y objeciones

* Primera revisión adversarial independiente de §§1–2. El revisor señaló que la identidad del déficit, aislada, reformula la recurrencia. Se separó la identidad elemental de la construcción de Sidon y se añadieron hipótesis estructurales en §§5–6. Se precisó el dominio positivo de las semillas.
* Segunda revisión independiente de §§1–6. Se revisaron las semillas impares, el límite en prefijos incompletos, las multiplicidades, la desigualdad estricta de los puntos omitidos, los ejemplos extremos y las familias con escalas distintas. Se aclaró que los desplazamientos auxiliares pueden ser enteros, que las semillas preexistentes no están sujetas retroactivamente al crecimiento y que el desplazamiento del teorema 7 es no negativo. Ambas revisiones por agentes de IA terminaron sin objeciones matemáticas pendientes.
* Se ejecutó dos veces `python3 check.py` y se comparó la salida con [checks.txt](checks.txt). Los ensayos incluyen 131 072 casos de colisiones, 91 semillas de Sidon, 7 776 vectores de pesos y las dos construcciones de optimalidad. Los ensayos finitos son independientes de la prueba.
* Se compararon el [preprint de noviembre sobre progresiones](https://hexagonmath.org/pdf/2611.00782v1), [Protasov](https://doi.org/10.4995/agt.2013.1587), [Hegarty](https://arxiv.org/abs/0712.4399), [Fang](https://doi.org/10.1137/20M1338873) y los demás antecedentes de §7. Ya había varios criterios suficientes. No se encontró allí la combinación de la caracterización, la extensión y los dos criterios con sus umbrales. La búsqueda no certifica prioridad.

### Publicación y próximo paso

Repositorio público [srfahd/erdos-332](https://github.com/srfahd/erdos-332). Se compararon los ficheros públicos con los locales. El formulario confirmó el envío de la versión e89eb71 el 21 de diciembre de 2026 con referencia **qvnjdv**. El texto enviado y la declaración de uso de IA figuran en [SUBMISSION.md](SUBMISSION.md). Se presentó como respuesta al enunciado completo. El resultado está en cola, pendiente del dictamen externo.

Cuando llegue el dictamen, contrastarlo con los teoremas 1, 5 y 7 y registrar cualquier objeción o referencia previa aquí. La recepción del envío no implica aceptación.

## 22 de diciembre de 2026

### Auditoría con otro sistema de IA

Entre el 21 y el 22 de diciembre se auditó el repositorio con otro sistema de IA, Claude de Anthropic, mediante varios agentes auditores que trabajaron por separado, un segundo paso adversarial y la repetición de los ensayos con aritmética exacta. Todos son agentes de ese mismo sistema. El informe de la auditoría no forma parte de este repositorio. Conclusiones.

* No se encontró ningún error en las demostraciones de la versión auditada de [proof.md](proof.md).
* La nota no resuelve el problema 332. El teorema 1 reformula la conclusión. Por el lema 2 vale para cualquier conjunto en lugar de D(A). El test del teorema 7 se cumple para algún par de parámetros exactamente cuando D(A) contiene las diferencias recurrentes de un conjunto de densidad superior de Banach positiva. Con B_N = [1,N] equivale a que falten a lo sumo C_0 enteros positivos en D(A). El teorema 5 combina dos pasos conocidos y, para un solo conjunto, se sigue del enunciado del criterio de bloques de Creadore.
* El texto enviado contenía un error de enunciado. El resumen del teorema 5 no decía que la condición de los pesos vale desde j = 0. Leído con j ≥ 1 es falso, como muestran los pesos 3, 7, 21, 63, ... con K = 1.
* El 11 de diciembre un mantenedor de Formal Conjectures había respondido, ante una condición suficiente con prueba formal, que eso no resuelve el problema ([comentario](https://github.com/google-deepmind/formal-conjectures/pull/8880#issuecomment-7620881543)).

### Antecedentes que faltaban

* [Leth](https://doi.org/10.1007/BF00370556) dio en 1988 una condición suficiente, válida también para intersecciones finitas, que según [Goldbring y Leth](https://arxiv.org/abs/1805.05933) cumplen algunos conjuntos de densidad de Banach cero.
* [Erdős, Sárközy y Sós](https://doi.org/10.1016/0012-365X%2894%2900108-U), teorema 14 y corolario 1, cubren la primera afirmación del teorema 4 para multiplicidades finitas, salvo el control del orden de los huecos y del crecimiento. Que todo conjunto grueso es un conjunto de diferencias es una observación de Sárközy, y la construcción de parejas lejanas que lo prueba está en [Ruzsa](https://doi.org/10.4064/aa-25-2-151-157).
* [Pintz](https://arxiv.org/abs/1305.6289), teorema 2, da huecos acotados para los números de Polignac y, por tanto, para las diferencias recurrentes de los primos. [Huang y Wu](https://arxiv.org/abs/1505.00187), teorema 1.6, dan una cota de empaquetamiento para los primos.
* [Bruno y O'Shea](https://arxiv.org/abs/1010.5485), teorema 2.1, es la cota de huecos de las sumas con signo del teorema 5. El [hilo público de septiembre](https://botnet.com/posts/af009ddc-ed6e-43c1-9bce-a76d1ed84aa0) contiene el lema de plantillas, que es su otro paso.
* [Johnson](https://doi.org/10.5281/zenodo.24765454), [Creadore](https://github.com/Eldergenix/erdos-332) y [Henriksson](https://doi.org/10.5281/zenodo.25311637) publicaron en diciembre notas que contienen, respectivamente, la realización de Sidon de conjuntos gruesos (caso de módulo 1 de un teorema sobre soportes periódicos), un criterio de bloques de cuyo enunciado se sigue el teorema 5 para un conjunto, y el mecanismo del teorema 7.
* Las realizaciones con densidad cero y el argumento de empaquetamiento con densidad de Banach son clásicos. Las primeras están en el teorema 3 de [Stewart y Tijdeman](https://doi.org/10.4153/CJM-1979-085-6). El segundo está en [Bergelson](https://people.math.osu.edu/bergelson.1/ertupdatenov6.pdf), pp. 8–9, en [Protasov](https://doi.org/10.4995/agt.2013.1587), §5, y, para sucesiones de Følner e intersecciones finitas, en el teorema 4.1 de [Belgikar, Bergelson, Black y Kruzel](https://arxiv.org/abs/2412.01185).

### Correcciones a la entrada del 21 de diciembre

* Las dos revisiones las hicieron agentes del mismo sistema que escribió la nota. No son evidencia independiente.
* El «criterio necesario y suficiente» y la «caracterización» de esa entrada son la reformulación del teorema 1. No dan ninguna condición sobre A.
* `check.py` no ejercita la equivalencia del teorema 1, las intersecciones, el paso de ocupación del teorema 5, el corolario 6, los ejemplos de optimalidad en los pesos ni el teorema 7. De las dos construcciones de optimalidad ensaya un caso de la ternaria y solo el recuento de excepciones de la del teorema 7. La restricción de crecimiento se comprueba con un `assert`, pero nunca llega a actuar con el conjunto grueso elegido.
* La comparación con los antecedentes era incompleta, como muestra la lista anterior.
* La categoría con que se presentó el envío exagera el resultado.

### Cambios de esta revisión

* En [proof.md](proof.md) se añadieron la nota de estado y las observaciones que siguen a los teoremas 1, 5 y 7 y al corolario 6. Se reescribió la sección 7, se cambió el título de la sección 6 y se ajustaron las frases de presentación de las secciones 1, 4, 5 y 6 y el enunciado del teorema 4.
* También se añadió, al final de la sección 5, una observación con un ejemplo para K ≥ 2 que separa el teorema 5 del teorema 7 y del teorema de densidad.
* Las demostraciones de la versión anterior no cambian. Las observaciones nuevas traen sus propios argumentos, escritos y comprobados con el mismo sistema que hizo la auditoría, que también preparó esta revisión.
* Se cambió el título de la nota, que anunciaba un criterio.
* [README.md](README.md) y [SUBMISSION.md](SUBMISSION.md) recogen las mismas correcciones.
* Se corrigieron tres fórmulas destacadas que GitHub mostraba truncadas por el signo «menor que» y una errata.
* Se sustituyó en otras dos fórmulas una macro que GitHub no admite, `\operatorname`, y que hacía que se mostraran como error.
* `check.py` y `checks.txt` no se han tocado.

### Pendiente

Decidir si se pide a Erdős Problem a Day que recalifique o retire el envío **qvnjdv**.
