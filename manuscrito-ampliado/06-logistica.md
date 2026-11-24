# Capítulo 6. IA en logística y cadena de suministro

Las disrupciones de los últimos años (pandemia, conflictos, cuellos de botella en el transporte marítimo, volatilidad de la energía) han convertido la resiliencia de la cadena de suministro en una prioridad de dirección. La IA aporta previsión, visibilidad y capacidad de reacción. En 2026, las plataformas de planificación ya incorporan agentes que detectan problemas y proponen o ejecutan respuestas.

## Objetivos de aprendizaje

- Explicar cómo la IA mejora la previsión de la demanda y la gestión de inventarios.
- Describir las aplicaciones de la IA en almacenes y transporte.
- Analizar el papel de los gemelos digitales y los agentes en la planificación.
- Evaluar cómo la IA contribuye a la gestión de riesgos y a la sostenibilidad de la cadena de suministro.

## 6.1 Previsión de la demanda

Prever bien la demanda es el punto de partida de toda la cadena. Los métodos estadísticos clásicos (medias móviles, suavizado exponencial) siguen siendo útiles para productos estables. Los modelos de aprendizaje automático aportan valor cuando la demanda depende de muchos factores: promociones, precios, clima, eventos locales o comportamiento en canales digitales.

Tres advertencias prácticas:

- Las **roturas de stock** ocultan la demanda real: si no había producto, no se vendió, pero sí se demandó.
- Una previsión debe expresarse como un **rango**, no como un número único.
- La previsión mejora cuando se integra en un proceso de planificación de ventas y operaciones (S&OP) en el que comercial, operaciones y finanzas acuerdan un único plan.

## 6.2 Gestión de inventarios

La IA permite ajustar el stock de seguridad de cada producto y ubicación según la variabilidad de su demanda y de sus plazos de entrega, en lugar de aplicar reglas generales. También identifica productos de baja rotación y propone acciones (promociones, traslados entre almacenes, liquidación). Las plataformas de planificación integrada, como o9 Solutions, Kinaxis o Blue Yonder, conectan estas decisiones de inventario con la planificación de compras, producción y finanzas.

## 6.3 Almacenes inteligentes

- **Robots móviles** que transportan mercancía y estanterías hasta los operarios.
- **Optimización de ubicaciones** según la rotación de cada referencia, para reducir recorridos de preparación de pedidos.
- **Visión artificial** para identificar productos, verificar pedidos y controlar la calidad.
- **Gemelos digitales** del almacén para simular cambios de distribución o de flujos antes de hacerlos. Plataformas como NVIDIA Omniverse se usan para construir estas simulaciones industriales.

## 6.4 Transporte y última milla

Los algoritmos de optimización de rutas consideran tráfico, ventanas horarias, capacidad de los vehículos y costes, y recalculan en tiempo real. En la última milla, el reto es combinar rapidez, coste y sostenibilidad (consolidación de entregas, puntos de recogida). Las plataformas de visibilidad del transporte, como project44, siguen los envíos en tiempo real y usan agentes para gestionar las excepciones: retrasos, cambios de ruta o incidencias en aduanas.

## 6.5 Proveedores y visibilidad

La IA ayuda a evaluar proveedores (calidad, puntualidad, coste, riesgo financiero, criterios ambientales y sociales) y a vigilar señales externas: noticias, alertas meteorológicas, conflictos o sanciones. La visibilidad «de extremo a extremo» sigue siendo difícil porque depende de que los proveedores compartan datos. Los estándares de intercambio de datos y la confianza entre socios importan tanto como la tecnología.

## 6.6 Gestión de riesgos y resiliencia

| Riesgo | Señal que puede detectar la IA | Respuesta posible |
| --- | --- | --- |
| Retraso de un proveedor | Cambios en los plazos de entrega, noticias sobre la empresa | Activar un proveedor alternativo, adelantar pedidos |
| Disrupción logística | Congestión portuaria, meteorología, conflictos | Cambiar de ruta o de modo de transporte |
| Pico de demanda | Tendencias en búsquedas o redes sociales | Redistribuir stock entre ubicaciones |
| Riesgo geopolítico | Sanciones, aranceles | Diversificar el origen de las compras |

Los agentes de planificación de 2026 pueden detectar estas señales, simular el impacto y proponer respuestas. La decisión sobre respuestas de alto impacto debe seguir siendo humana.

## 6.7 Sostenibilidad

La IA contribuye a reducir emisiones optimizando rutas y cargas, y reduce desperdicios ajustando la producción a la demanda, especialmente en productos perecederos. También facilita el cálculo de la huella de carbono de la cadena de suministro, que las grandes empresas europeas deben informar según la normativa de sostenibilidad. Hay que contabilizar también el consumo energético de la propia IA.

## Caso real: ORION, la optimización de rutas de UPS

UPS reparte millones de paquetes al día en Estados Unidos con unos 55.000 conductores, cada uno con una media de 160 paradas diarias. El número de rutas posibles para un solo conductor es astronómico, y cada kilómetro de más, multiplicado por toda la flota, se convierte en millones de dólares y de litros de combustible.

En respuesta, la empresa desarrolló ORION (*On-Road Integrated Optimization and Navigation*), un sistema que calcula la secuencia de entregas de cada conductor combinando datos de los paquetes, mapas detallados, horarios comprometidos con los clientes y restricciones operativas. Según la documentación del proyecto publicada por INFORMS, la principal asociación profesional de investigación operativa, ORION tardó más de diez años en desarrollarse y unos tres años de pruebas de campo antes de decidir su despliegue completo (INFORMS, s. f.).

Los resultados declarados fueron notables:

- A finales de 2015, más de 35.000 de los 55.000 conductores de Estados Unidos lo usaban, y el despliegue completo estaba previsto para 2016.
- El proyecto costó unos 250 millones de dólares y había ahorrado ya más de 320 millones. Se esperaba un ahorro de entre 300 y 400 millones al año con el despliegue completo.
- Se estimaba un ahorro de unos 10 millones de galones de combustible (unos 38 millones de litros) y 100.000 toneladas de CO₂ al año.

Lo más instructivo del caso no es el algoritmo, sino la implantación. Según la misma documentación, los primeros algoritmos no eran fáciles de aplicar en la práctica y hubo que replantearlos. Una ruta matemáticamente óptima no sirve si el conductor no puede o no quiere seguirla. Por eso el despliegue fue gradual, con pruebas de campo en las que participaban cada vez más conductores, antes de extenderlo a toda la flota.

ORION es anterior a la IA generativa y se basa en investigación operativa y optimización matemática, no en modelos de lenguaje. Precisamente por eso es útil: recuerda que muchas de las mayores ganancias de la IA en logística siguen viniendo de técnicas clásicas bien implantadas.

**Preguntas:**

1. ¿Por qué tardó tanto en desplegarse un sistema que ya funcionaba en las pruebas?
2. ¿Qué papel tuvieron los conductores en el éxito del proyecto?
3. ¿Qué podría aportar hoy un agente de IA generativa a un sistema como ORION?

## Caso práctico: la distribuidora de alimentación

*Caso ilustrativo elaborado con fines docentes.*

Una distribuidora de alimentación fresca abastece a 200 tiendas desde dos almacenes. Tira el 6 % de la fruta y la verdura por caducidad y, a la vez, sufre roturas de stock los fines de semana. Su previsión se hace en una hoja de cálculo con la media de las últimas cuatro semanas.

**Preguntas:**

1. ¿Qué variables añadirías a la previsión de la demanda?
2. ¿Cómo afectan las roturas de stock a la calidad de los datos históricos?
3. Diseña un piloto de 8 semanas con su métrica de éxito.

## Ideas clave

- La previsión de la demanda es la base de la cadena; debe expresarse en rangos e integrarse en el S&OP.
- La IA ajusta el inventario a la variabilidad real de cada producto.
- Los gemelos digitales permiten simular antes de cambiar.
- Los agentes detectan disrupciones y proponen respuestas; las decisiones de alto impacto siguen siendo humanas.
- La IA puede reducir desperdicio y emisiones, pero tiene su propia huella.

## Actividades

1. Calcula el stock de seguridad de un producto con los datos de demanda que te facilite el profesor.
2. Investiga una disrupción reciente de la cadena de suministro y explica qué señales tempranas podría haber detectado un sistema de IA.
3. Compara dos plataformas de planificación de la cadena de suministro a partir de su web oficial.
4. Debate: ¿aumenta la IA la resiliencia o crea nuevas dependencias tecnológicas?

## Referencias

INFORMS. (s. f.). *UPS On-Road Integrated Optimization and Navigation (ORION) project*. Recuperado el 24 de noviembre de 2026 de https://www.informs.org/Impact/O.R.-Analytics-Success-Stories/UPS
