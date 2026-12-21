# Registro de investigación · Erdős 332

## 21 de diciembre de 2026

La [ficha 332](https://www.erdosproblems.com/332) pregunta qué condiciones sobre un conjunto A de enteros positivos bastan para que sus diferencias recurrentes tengan huecos acotados. La [fuente original, página impresa 50](https://mathweb.ucsd.edu/~ronspubs/80_11_number_theory.pdf#page=46) también considera intersecciones finitas. El [enunciado de Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/332.lean) deja la elección de las condiciones al criterio matemático. Se consultaron el [catálogo](https://erdosproblemaday.com/board), [teorth/erdosproblems](https://github.com/teorth/erdosproblems), el [foro](https://www.erdosproblems.com/forum/thread/332) y el [informe de julio](https://www.erdosproblemaday.com/report/332).

### Selección y vías descartadas

* En 84 los atajos anidados fuerzan diferencias entre longitudes. Dos que se cruzan pueden crear nuevos caminos de paridad no deseada. No se consiguió un factor que crezca sin límite.
* En 584 el [informe existente](https://www.erdosproblemaday.com/report/584) ya trata la obstrucción por cintura grande. En 956 la [construcción parabólica de Chojecki](https://www.ulam.ai/research/erdos956.pdf) da el orden buscado.
* En 265 la cota crítica que se intentaba demostrar ya es objeto de una [formalización de Kitamura](https://github.com/KitaKen1/erdos-265-lean).
* En 332 la densidad de Banach positiva basta por el argumento de traslaciones. El informe de julio observa que acotar la cardinalidad de todo conjunto de traslaciones con intersecciones finitas basta. No es necesario, como muestran las diferencias recurrentes impares. Pedir solo que el conjunto de diferencias de las traslaciones contenga intervalos arbitrariamente largos conduce a la teoría conocida de los spacing shifts.

### Objetivo actual

Obtener una equivalencia para toda familia finita mediante conjuntos de Sidon de traslaciones, con un criterio de incrementos unitarios de sus separaciones por parejas. La construcción debe prolongar cualquier configuración inicial admisible, realizar exactamente una vez cada distancia permitida y poder crecer arbitrariamente rápido cada dos términos. Estudiar también multiplicidades prescritas y condiciones comprobables directamente en A.

Siguiente paso: escribir la prueba completa, buscar contraejemplos por ordenador, obtener revisión adversarial independiente y comprobar los antecedentes de los teoremas de representación.
