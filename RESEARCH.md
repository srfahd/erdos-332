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
