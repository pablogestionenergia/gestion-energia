from engine import *

L = "es"
D = TODAY

def cta(txt="¿Tienes una operación entre manos? Pásanos los datos del cliente y nos ocupamos de la luz y el gas. Tu agencia cobra una comisión por cada alta."):
    return f'''<div class="cta-inline"><h2>¿Lo gestionamos por ti?</h2><p>{txt}</p>
<a class="btn btn-oro" href="@@contacto@@">Contactar con Gestión Energía</a></div>'''

GUIAS = [
dict(group="guia-titular", slug="cambio-de-titular-luz-venta-alquiler", tag="Cambio de titular",
 h1="Cambio de titular de la luz al vender o alquilar un piso",
 title="Cambio de titular de la luz al vender o alquilar un piso",
 desc="Qué es el cambio de titular de la luz, qué documentos se necesitan, cuánto cuesta y cómo evitar heredar deudas en una compraventa o un alquiler.",
 resumen="Pasos, documentos y cómo evitar que el nuevo cliente herede deudas del titular anterior.",
 body=f'''<p class="meta">Guía para inmobiliarias y administradores de fincas · Actualizada en noviembre de 2026</p>
<p>Cada vez que se vende o se alquila un piso que ya tiene luz, alguien tiene que poner el contrato a nombre de la persona que entra a vivir. Es el <strong>cambio de titular</strong>. Si nadie lo hace, el vendedor o el propietario sigue pagando facturas de un consumo que no es suyo, y el comprador o el inquilino no puede gestionar su propio suministro.</p>
<h2>Cambio de titular no es lo mismo que alta</h2>
<ul>
<li><strong>Cambio de titular:</strong> el piso tiene luz y el contrato pasa a otra persona. No se corta el suministro.</li>
<li><strong>Alta:</strong> el suministro está dado de baja y hay que volver a activarlo. Lo explicamos en la guía <a href="@@guia-alta@@">alta de luz en un piso sin suministro</a>.</li>
</ul>
<h2>Qué documentos se necesitan</h2>
<ul>
<li>Nombre completo y DNI o NIE del nuevo titular.</li>
<li>El <a href="@@guia-cups@@">código CUPS</a> del suministro (aparece en cualquier factura).</li>
<li>Una cuenta bancaria (IBAN) para domiciliar los recibos.</li>
<li>Teléfono y email de contacto del nuevo titular.</li>
<li>En algunos casos, el contrato de alquiler o la escritura, como prueba de que la persona ocupa la vivienda.</li>
</ul>
<p>Tienes la lista completa, lista para pedírsela al cliente, en la <a href="@@guia-datos@@">checklist de datos para tramitar luz y gas</a>.</p>
<h2>¿Cuánto cuesta?</h2>
<p>Un cambio de titular que mantiene la misma potencia suele ser gratuito. Lo que sí puede tener coste es lo que se hace a la vez: subir la potencia contratada, por ejemplo, conlleva unos derechos regulados que cobra la distribuidora. Por eso conviene revisar la potencia antes de tramitar, no después.</p>
<h2>Cómo evitar que el cliente herede deudas</h2>
<p>Si el titular anterior dejó facturas sin pagar, lo recomendable es pedir el cambio <strong>sin subrogación</strong>: el contrato nuevo empieza desde cero a nombre del nuevo titular, sin asumir las deudas del anterior. Con subrogación, en cambio, el nuevo titular continúa el contrato existente con sus condiciones.</p>
<div class="nota"><strong>Consejo para la agencia:</strong> deja anotadas las lecturas de los contadores el día de la entrega de llaves (una foto basta). Evita discusiones sobre quién pagó qué consumo.</div>
<h2>¿Y el gas?</h2>
<p>El gas tiene su propio contrato y su propio CUPS, así que hay que hacer un cambio de titular aparte. Lo práctico es tramitar luz y gas a la vez. Lo explicamos en la guía de <a href="@@guia-gas@@">cambio de titular del gas</a>.</p>
{cta()}'''),

dict(group="guia-alta", slug="alta-luz-piso-sin-suministro", tag="Alta de suministro",
 h1="Alta de luz en un piso sin suministro: cuándo hace falta boletín",
 title="Alta de luz en un piso sin suministro: boletín y costes",
 desc="Cómo dar de alta la luz en un piso con el suministro dado de baja: cuándo se pide el boletín eléctrico (CIE), qué derechos se pagan y cómo evitar retrasos en la entrega de llaves.",
 resumen="Cuándo se pide el boletín eléctrico (CIE), qué se paga y cómo no retrasar la entrega de llaves.",
 body=f'''<p class="meta">Guía para inmobiliarias y administradores de fincas · Actualizada en noviembre de 2026</p>
<p>Es una de las situaciones que más retrasa una entrega de llaves: el piso lleva tiempo vacío, el antiguo titular dio de baja la luz y el comprador o el inquilino quiere entrar a vivir ya. En ese caso no basta con un <a href="@@guia-titular@@">cambio de titular</a>: hay que pedir un <strong>alta</strong>.</p>
<h2>Paso 1: averigua desde cuándo está de baja</h2>
<p>El tiempo que el punto de suministro lleva sin contrato influye en lo que se paga. Según la normativa actual, si la baja tiene <strong>menos de tres años</strong> no se pagan los llamados derechos de extensión; si tiene más, sí. A eso se suman los derechos de acceso y de enganche, que son importes regulados y no los fija la comercializadora.</p>
<h2>Paso 2: comprueba si hace falta boletín eléctrico (CIE)</h2>
<p>El Certificado de Instalación Eléctrica (CIE), conocido como "boletín", lo emite un instalador autorizado y acredita que la instalación es segura. Lo normal es que lo pidan en estos casos:</p>
<ul>
<li>Primera alta de una vivienda de obra nueva.</li>
<li>Instalaciones antiguas, cuando el boletín tiene más de 20 años y la distribuidora pide actualizarlo.</li>
<li>Cuando se quiere contratar más potencia de la que figura como máxima en el boletín existente.</li>
</ul>
<p>Cada distribuidora puede revisar el caso concreto, así que lo mejor es confirmarlo antes de comprometer una fecha de entrega.</p>
<div class="nota"><strong>Consejo para la agencia:</strong> si el piso está vacío y sin luz, pregunta al propietario si conserva el boletín antes de publicar el anuncio. Encargar uno nuevo lleva días.</div>
<h2>Paso 3: solicita el alta con los datos del nuevo titular</h2>
<p>Hacen falta los mismos datos que para un cambio de titular (DNI o NIE, <a href="@@guia-cups@@">CUPS</a>, IBAN y contacto) más la potencia que se quiere contratar. Si no se sabe qué potencia elegir, mira la potencia que tenía el contrato anterior, consulta la guía <a href="@@guia-potencia@@">qué potencia de luz contratar en un piso</a> o pregúntanos.</p>
<h2>¿Cuánto tarda?</h2>
<p>Depende de la distribuidora y de si hace falta boletín o visita técnica. Por eso conviene empezar el trámite en cuanto se firma la operación, no el día de la mudanza.</p>
{cta()}'''),

dict(group="guia-cups", slug="que-es-el-cups", tag="Conceptos básicos",
 h1="Qué es el CUPS y dónde encontrarlo",
 title="Qué es el CUPS de la luz y el gas y dónde encontrarlo",
 desc="El CUPS es el código que identifica cada punto de suministro de luz o gas. Te explicamos para qué sirve y dónde encontrarlo en una vivienda que vendes o alquilas.",
 resumen="El código que identifica cada suministro y por qué lo vas a necesitar en cada operación.",
 body=f'''<p class="meta">Guía rápida · Actualizada en noviembre de 2026</p>
<p>El <strong>CUPS</strong> (Código Universal del Punto de Suministro) es la "matrícula" del suministro de una vivienda. Identifica el punto donde llega la luz o el gas, no a la persona: cuando cambia el titular o la comercializadora, el CUPS sigue siendo el mismo.</p>
<h2>Cómo es</h2>
<p>Empieza por <strong>ES</strong> y le siguen unos 20 caracteres entre números y letras. La luz y el gas de un mismo piso tienen <strong>CUPS distintos</strong>.</p>
<h2>Dónde encontrarlo</h2>
<ul>
<li>En cualquier factura de luz o de gas de la vivienda, normalmente en el apartado de datos del contrato o del suministro.</li>
<li>En el contrato de suministro.</li>
<li>Si no hay facturas a mano, la distribuidora de la zona puede facilitarlo a partir de la dirección.</li>
</ul>
<h2>Para qué lo vas a necesitar</h2>
<p>Para cualquier trámite: <a href="@@guia-titular@@">cambio de titular</a>, <a href="@@guia-alta@@">alta</a> o cambio de comercializadora. Con el CUPS no hay dudas sobre qué vivienda es, aunque la dirección esté escrita de otra forma.</p>
<div class="nota"><strong>Consejo para la agencia:</strong> pide al propietario una factura reciente de luz y otra de gas cuando captes el inmueble. Tendrás los dos CUPS desde el principio.</div>
{cta()}'''),

dict(group="guia-datos", slug="datos-para-tramitar-luz-y-gas", tag="Checklist",
 h1="Checklist: datos del cliente para tramitar la luz y el gas",
 title="Checklist de datos para tramitar la luz y el gas",
 desc="La lista de datos y documentos que hay que pedir al comprador o inquilino para tramitar el cambio de titular o el alta de luz y gas sin idas y vueltas.",
 resumen="La lista de lo que hay que pedir al comprador o inquilino, para hacerlo todo de una vez.",
 body=f'''<p class="meta">Para imprimir o copiar en tu CRM · Actualizada en noviembre de 2026</p>
<p>Casi todos los retrasos en los trámites de luz y gas vienen de un dato que falta. Si pides todo esto el día de la firma, el suministro puede quedar listo para la entrega de llaves.</p>
<h2>Del nuevo titular (comprador o inquilino)</h2>
<ul>
<li>Nombre y apellidos completos.</li>
<li>DNI, NIE o, en el caso de algunos extranjeros, pasaporte (ver la <a href="@@guia-expats@@">guía para inquilinos extranjeros</a>).</li>
<li>Teléfono móvil y email.</li>
<li>IBAN de la cuenta donde se domiciliarán los recibos.</li>
<li>Dirección para recibir las facturas, si no es la de la vivienda.</li>
</ul>
<h2>De la vivienda</h2>
<ul>
<li>Dirección completa (piso, puerta y código postal).</li>
<li><a href="@@guia-cups@@">CUPS</a> de la luz y CUPS del gas.</li>
<li>Si hay suministro activo o está dado de baja (y desde cuándo).</li>
<li>Boletín eléctrico (CIE), si el suministro está de baja y lo hay.</li>
<li>Foto de los contadores con la lectura el día de la entrega.</li>
</ul>
<h2>De la operación</h2>
<ul>
<li>Tipo: compraventa o alquiler.</li>
<li>Fecha prevista de entrega de llaves.</li>
<li>Si el cliente quiere mantener la comercializadora actual o prefiere que le busquemos otra tarifa.</li>
</ul>
<div class="nota"><strong>Con Gestión Energía:</strong> nos basta con el nombre y el teléfono del cliente y la dirección de la vivienda. El resto se lo pedimos nosotros.</div>
{cta()}'''),

dict(group="guia-expats", slug="suministros-inquilinos-extranjeros", tag="Expats",
 h1="Luz y gas para inquilinos extranjeros: lo que necesitan",
 title="Luz y gas para inquilinos extranjeros en España",
 desc="Qué necesita un inquilino extranjero para poner la luz y el gas a su nombre en España y cómo puede ayudarle la agencia: NIE o pasaporte, cuenta bancaria e idioma.",
 resumen="NIE o pasaporte, cuenta bancaria e idioma: cómo ayudar a un expat a tener los suministros a su nombre.",
 body=f'''<p class="meta">Guía para agencias que trabajan con expats · Actualizada en noviembre de 2026 · <a href="@@en:guia-expats@@" hreflang="en">Read in English</a></p>
<p>Los inquilinos extranjeros que vienen a trabajar o a vivir una temporada larga son un perfil muy interesante para una agencia: suelen quedarse años. Pero el primer contacto con las compañías de luz y gas, en otro idioma y con otros documentos, puede complicarse. Si la agencia se lo resuelve, gana un cliente agradecido.</p>
<h2>Documentos habituales</h2>
<ul>
<li><strong>Identificación:</strong> NIE si ya lo tiene; si todavía no, algunas comercializadoras aceptan el pasaporte.</li>
<li><strong>Cuenta bancaria (IBAN)</strong> para domiciliar los recibos.</li>
<li><strong>Datos de contacto:</strong> móvil y email.</li>
<li>El <a href="@@guia-cups@@">CUPS</a> de la vivienda y, a veces, el contrato de alquiler.</li>
</ul>
<h2>Los problemas más comunes</h2>
<ul>
<li><strong>El idioma:</strong> contratos, llamadas y facturas en castellano.</li>
<li><strong>Los plazos:</strong> el inquilino llega con fecha fija y necesita luz desde el primer día.</li>
<li><strong>La tarifa:</strong> no conoce el mercado español y puede acabar con una tarifa que no le conviene.</li>
</ul>
<h2>Qué puede hacer la agencia</h2>
<p>Lo más sencillo es dejar los suministros tramitados antes de la llegada y explicarle qué ha contratado. En Gestión Energía nos ocupamos de todo el trámite, y la agencia cobra su comisión por cada alta.</p>
{cta("¿Alquilas a expats? Pásanos su contacto y dejamos la luz y el gas a su nombre antes de que llegue.")}'''),

dict(group="guia-errores", slug="errores-suministros-entrega-de-llaves", tag="Buenas prácticas",
 h1="7 errores con la luz y el gas en la entrega de llaves",
 title="7 errores con la luz y el gas en la entrega de llaves",
 desc="Los fallos más habituales con los suministros en compraventas y alquileres, y cómo evitarlos desde la agencia para que el cliente entre a vivir con todo funcionando.",
 resumen="Los fallos que más quejas generan después de firmar, y cómo evitarlos desde la agencia.",
 body=f'''<p class="meta">Guía para inmobiliarias · Actualizada en noviembre de 2026</p>
<p>Después de meses de trabajo, una operación puede acabar con un cliente enfadado por algo tan simple como no tener luz el primer día. Estos son los errores que más vemos.</p>
<h2>1. Dar de baja la luz en lugar de cambiar el titular</h2>
<p>El vendedor o el inquilino saliente da de baja el contrato "para no pagar más" y el piso se queda sin suministro. Volver a darlo de alta cuesta tiempo y dinero. Lo correcto es un <a href="@@guia-titular@@">cambio de titular</a>.</p>
<h2>2. Esperar al día de la mudanza</h2>
<p>Los trámites tienen plazos. Empieza en cuanto se firma la operación.</p>
<h2>3. No anotar las lecturas de los contadores</h2>
<p>Sin una foto de la lectura del día de la entrega, cualquier discusión sobre consumos es difícil de resolver.</p>
<h2>4. Olvidarse del gas</h2>
<p>La luz y el gas son contratos distintos, con <a href="@@guia-cups@@">CUPS distintos</a>. Hay que tramitar los dos (ver la guía de <a href="@@guia-gas@@">cambio de titular del gas</a>).</p>
<h2>5. Heredar deudas del titular anterior</h2>
<p>Si había facturas pendientes, pide el cambio sin subrogación para que el contrato nuevo empiece desde cero.</p>
<h2>6. No comprobar el boletín en pisos vacíos</h2>
<p>Si el suministro está de baja, puede hacer falta un boletín eléctrico. Lo explicamos en la guía de <a href="@@guia-alta@@">alta de luz en un piso sin suministro</a>.</p>
<h2>7. Dejarlo en manos del cliente sin ayuda</h2>
<p>El cliente no conoce el proceso, y cuando algo falla, llama a la agencia. Delegarlo en un especialista ahorra llamadas y, además, puede generar un ingreso.</p>
{cta()}'''),

dict(group="guia-gas", slug="cambio-de-titular-gas-venta-alquiler", tag="Gas",
 h1="Cambio de titular del gas al vender o alquilar un piso",
 title="Cambio de titular del gas al vender o alquilar un piso",
 desc="Cómo poner el gas a nombre del comprador o inquilino: datos necesarios, inspección obligatoria cada 5 años y qué hacer si el gas está de baja.",
 resumen="Datos, inspección obligatoria y qué hacer si el gas está de baja, para no dejar el gas para el final.",
 body=f'''<p class="meta">Guía para inmobiliarias y administradores de fincas · Actualizada en noviembre de 2026</p>
<p>En casi todas las operaciones se piensa primero en la luz y el gas se queda para después. Pero el gas natural tiene su propio contrato, su propio <a href="@@guia-cups@@">CUPS</a> y sus propias reglas, y es el suministro que más sorpresas da: inspecciones caducadas, certificados que faltan o un piso que lleva tiempo con el gas cortado.</p>
<h2>Si el gas está activo: cambio de titular</h2>
<p>Cuando la vivienda tiene gas y el contrato sigue en vigor, basta con un <strong>cambio de titular</strong>: el suministro no se corta y el contrato pasa al comprador o al inquilino. Normalmente no tiene coste. Es el mismo trámite que en la luz (lo explicamos en la guía de <a href="@@guia-titular@@">cambio de titular de la luz</a>), pero hay que pedirlo aparte.</p>
<h2>Qué datos se necesitan</h2>
<ul>
<li>Nombre completo y DNI, NIE o pasaporte del nuevo titular.</li>
<li>El CUPS del gas, que es distinto del de la luz y aparece en cualquier factura de gas.</li>
<li>IBAN para domiciliar los recibos.</li>
<li>Teléfono y email del nuevo titular.</li>
<li>La lectura del contador de gas el día de la entrega (una foto basta).</li>
<li>En algunos casos, el contrato de alquiler o la escritura, como prueba de que la persona ocupa la vivienda.</li>
</ul>
<p>Lo tienes todo junto, para pedírselo al cliente de una vez, en la <a href="@@guia-datos@@">checklist de datos para tramitar luz y gas</a>.</p>
<h2>Cómo evitar heredar deudas</h2>
<p>Igual que con la luz, si el titular anterior dejó recibos pendientes conviene pedir el cambio <strong>sin subrogación</strong>, para que el contrato nuevo empiece desde cero. Si la comercializadora pone pegas, tener el contrato de alquiler o la escritura a mano ayuda a demostrar que el nuevo titular no tiene nada que ver con esa deuda.</p>
<h2>La inspección obligatoria cada 5 años</h2>
<p>Las instalaciones de gas natural de las viviendas tienen que pasar una <strong>inspección periódica obligatoria cada 5 años</strong>. La organiza la distribuidora de la zona (Nedgia, Nortegas, Redexis, Madrileña Red de Gas, etc.), avisa con antelación y el importe se cobra en la factura de gas, no en mano al técnico. Si la instalación no pasa la inspección, hay que corregir los defectos en el plazo que se indique o la distribuidora puede cortar el suministro.</p>
<p>No hay que confundirla con las "revisiones" o servicios de mantenimiento que venden algunas comercializadoras: esos son opcionales y de precio libre.</p>
<div class="nota"><strong>Consejo para la agencia:</strong> al captar el inmueble, pregunta al propietario cuándo fue la última inspección del gas y si quedó algún defecto pendiente. Es mucho más fácil resolverlo antes de la firma que con el inquilino ya dentro.</div>
<h2>Si el gas está de baja: alta del suministro</h2>
<p>Si el piso lleva tiempo vacío y el gas se dio de baja, no vale un cambio de titular: hay que pedir un <strong>alta</strong>. En general, cuando la instalación lleva más de un año sin suministro, la distribuidora la trata como una instalación nueva y pide un <strong>certificado de la instalación de gas</strong> firmado por un instalador habilitado, además de los derechos de alta regulados. Si la instalación necesita reformas para cumplir la normativa, el presupuesto lo hace el instalador y no tiene precio regulado.</p>
<p>Por eso, en un piso vacío conviene comprobar el estado del gas en cuanto se capta, no la semana de la entrega de llaves.</p>
<h2>¿Mercado libre o tarifa regulada?</h2>
<p>En el gas, los hogares pueden elegir entre una oferta del mercado libre y la <strong>TUR</strong> (tarifa de último recurso), una tarifa regulada que ofrecen las comercializadoras de referencia. El cambio de titular es un buen momento para revisar qué le conviene al nuevo titular según el uso que vaya a hacer del gas (solo agua caliente y cocina, o también calefacción).</p>
{cta()}'''),

dict(group="guia-potencia", slug="que-potencia-contratar-piso", tag="Potencia",
 h1="Qué potencia de luz contratar en un piso",
 title="Qué potencia de luz contratar en un piso y cuánto cuesta",
 desc="Cómo elegir la potencia de luz al cambiar el titular de un piso: punta y valle, cuánto cuesta subirla o bajarla y el límite de un cambio cada 12 meses.",
 resumen="Potencia punta y valle, cuánto cuesta subirla o bajarla y por qué conviene decidirlo en el cambio de titular.",
 body=f'''<p class="meta">Guía para inmobiliarias y administradores de fincas · Actualizada en noviembre de 2026</p>
<p>La potencia contratada es la cantidad de electricidad que la vivienda puede usar a la vez. Si se queda corta, salta la luz al poner el horno y la lavadora juntos; si sobra, el cliente paga cada mes por una potencia que no usa. Y como no se puede cambiar cuando se quiera, el mejor momento para revisarla es el <a href="@@guia-titular@@">cambio de titular</a> o el <a href="@@guia-alta@@">alta</a>.</p>
<h2>Dos potencias: punta y valle</h2>
<p>En los contratos domésticos (peaje 2.0TD, hasta 15 kW) se contratan dos potencias, que pueden ser iguales o distintas:</p>
<ul>
<li><strong>Punta-llano (P1):</strong> de lunes a viernes, de 8:00 a 24:00.</li>
<li><strong>Valle (P2):</strong> de lunes a viernes, de 0:00 a 8:00, y los fines de semana y festivos todo el día.</li>
</ul>
<p>Con contador inteligente se puede contratar la potencia en tramos de 0,1 kW, así que se puede ajustar bastante al uso real.</p>
<h2>Cómo saber cuánta potencia necesita el cliente</h2>
<ul>
<li><strong>Mira la potencia del contrato anterior</strong> y pregunta si saltaba la luz con frecuencia.</li>
<li><strong>Consulta la potencia máxima demandada:</strong> el contador inteligente la registra y se puede ver en el área de clientes de la distribuidora o en las facturas.</li>
<li><strong>Piensa en los aparatos que se usan a la vez:</strong> placa de inducción, horno, lavadora, secadora, aire acondicionado, aerotermia o un cargador de coche eléctrico son los que más potencia piden.</li>
</ul>
<p>Como orientación, una persona sola con electrodomésticos básicos suele tener suficiente con unos 3 kW, mientras que una familia que usa varios aparatos potentes a la vez puede necesitar 4,6 kW o más. Lo mejor es decidirlo con los datos de la vivienda y los hábitos del cliente.</p>
<div class="nota"><strong>Consejo para la agencia:</strong> cuando pidas los datos del cliente, pregúntale también si va a teletrabajar, si cocina con inducción o si tiene coche eléctrico. Con eso se puede ajustar la potencia en el mismo trámite.</div>
<h2>¿Cuánto cuesta cambiar la potencia?</h2>
<p>Los importes los cobra la distribuidora a través de la factura de la comercializadora y están regulados (a todos se les suma el IVA):</p>
<ul>
<li><strong>Bajar la potencia:</strong> solo se paga el derecho de enganche, unos 9 € por solicitud.</li>
<li><strong>Subir la potencia:</strong> derechos de acceso (unos 19,70 € por cada kW que se añade), derechos de extensión (unos 17,37 € por kW, solo por la parte que supere la potencia que ya tenía reconocida la instalación) y el enganche. Si la instalación es antigua, la distribuidora puede cobrar también unos 8 € de verificación.</li>
</ul>
<p>Por ejemplo, subir de 3,45 a 4,6 kW cuesta unos 52 € más IVA cuando se pagan los tres conceptos.</p>
<h2>El límite: un cambio cada 12 meses</h2>
<p>Según el reglamento de suministro eléctrico vigente (Real Decreto 88/2026), la distribuidora atiende los cambios de potencia cuando han pasado al menos 12 meses desde la última modificación, y puede rechazar uno voluntario hecho antes. Por eso conviene acertar a la primera y, si el titular anterior cambió la potencia hace poco, tenerlo en cuenta.</p>
<h2>Cuándo hace falta boletín</h2>
<p>El boletín eléctrico (CIE) indica la potencia máxima que admite la instalación. Si se quiere contratar más, hace falta un boletín nuevo emitido por un instalador autorizado. En contratos con más de 20 años, la distribuidora puede pedir además una verificación de la instalación antes de subir la potencia. Si solo se cambia el titular, sin tocar la potencia, no puede exigir un boletín nuevo por la antigüedad del contrato.</p>
<h2>¿Cuánto tarda?</h2>
<p>Con contador inteligente, el cambio suele hacerse a distancia y debe quedar hecho en un plazo de 72 horas; si hace falta trabajo en la instalación, el plazo es de hasta cinco días hábiles.</p>
{cta()}'''),
dict(group="guia-alquiler", slug="luz-gas-alquiler-propietario-o-inquilino", tag="Alquiler",
 h1="Luz y gas en un piso de alquiler: ¿a nombre del propietario o del inquilino?",
 title="Luz y gas en alquiler: ¿propietario o inquilino?",
 desc="A nombre de quién deben ir los contratos de luz y gas en un piso de alquiler, qué dice la normativa, qué pasa con las deudas y qué hacer cuando el inquilino se va.",
 resumen="Qué dice la normativa, quién responde de las deudas y cómo dejarlo claro en el contrato de alquiler.",
 body=f'''<p class="meta">Guía para inmobiliarias y administradores de fincas · Actualizada en noviembre de 2026</p>
<p>Es una de las preguntas que más se repiten al firmar un alquiler: ¿la luz y el gas se quedan a nombre del propietario o se pasan al inquilino? La respuesta corta es que lo recomendable es que el contrato esté a nombre de quien vive en la vivienda. Te explicamos por qué y cómo organizarlo desde la agencia.</p>
<h2>Qué dice la normativa</h2>
<ul>
<li><strong>Ley de Arrendamientos Urbanos (art. 20.4):</strong> los gastos por servicios que se individualizan mediante contadores, como la luz y el gas de la vivienda, son en todo caso a cargo del inquilino.</li>
<li><strong>Reglamento de suministro eléctrico (Real Decreto 88/2026, art. 28.2):</strong> el contrato de suministro es personal y su titular debe ser el usuario efectivo de la energía.</li>
</ul>
<p>Es decir: quien paga el consumo es el inquilino, y lo coherente es que el contrato también esté a su nombre. Para hacerlo basta con un <a href="@@guia-titular@@">cambio de titular</a> de la luz y otro del <a href="@@guia-gas@@">gas</a>, que no cortan el suministro.</p>
<h2>Contrato a nombre del inquilino</h2>
<ul>
<li>Las facturas le llegan directamente y las paga desde su cuenta.</li>
<li>Puede elegir comercializadora, tarifa y <a href="@@guia-potencia@@">potencia</a> sin tener que pedir permiso al propietario.</li>
<li>Si deja recibos sin pagar, la deuda es suya: la comercializadora se la reclama a él, no al propietario.</li>
</ul>
<h2>Contrato a nombre del propietario</h2>
<ul>
<li>El propietario mantiene el control del suministro, pero es el <strong>responsable de las deudas</strong>: si el inquilino no paga, la comercializadora le reclama a él.</li>
<li>Para cambiar de comercializadora o de tarifa, el inquilino necesita su autorización.</li>
<li>Hay que repercutir cada factura al inquilino, lo que suele generar discusiones si el contrato de alquiler no lo deja claro.</li>
</ul>
<div class="nota"><strong>Consejo para la agencia:</strong> incluye en el contrato de alquiler una cláusula que diga quién será el titular de la luz y el gas y en qué plazo se hará el cambio de titular. Y haz una foto de las lecturas de los contadores el día de la entrega de llaves.</div>
<h2>Qué datos hacen falta para ponerlo a nombre del inquilino</h2>
<p>Los mismos que en cualquier cambio de titular: nombre y DNI, NIE o pasaporte, el <a href="@@guia-cups@@">CUPS</a> de cada suministro, un IBAN y los datos de contacto. En algunos casos se pide además el contrato de alquiler como prueba de que ocupa la vivienda. Lo tienes todo en la <a href="@@guia-datos@@">checklist de datos</a>, y si el inquilino es extranjero, en la <a href="@@guia-expats@@">guía para inquilinos extranjeros</a>.</p>
<h2>Cuando el inquilino se va: cambio de titular, no baja</h2>
<p>Al terminar el alquiler, lo habitual es que el inquilino saliente quiera dar de baja los contratos. Si va a entrar otro inquilino, es mejor no hacerlo: la baja corta el suministro y volver a darlo de alta tiene costes regulados y plazos (lo explicamos en la guía de <a href="@@guia-alta@@">alta de luz en un piso sin suministro</a>). Lo práctico es dejar el contrato activo hasta que el nuevo inquilino haga el cambio de titular, o pasarlo temporalmente a nombre del propietario mientras el piso está vacío.</p>
<p>Antes de devolver la fianza, el propietario puede pedir al inquilino saliente la última factura pagada, para comprobar que no deja nada pendiente.</p>
{cta()}'''),

dict(group="guia-obranueva", slug="luz-gas-vivienda-obra-nueva", tag="Obra nueva",
 h1="Luz y gas en una vivienda de obra nueva: cómo es la primera alta",
 title="Luz y gas en una vivienda de obra nueva: primera alta",
 desc="Qué hace falta para dar de alta la luz y el gas en un piso a estrenar: boletín eléctrico, certificado de gas, CUPS, cédula de habitabilidad y plazos para no retrasar la entrega.",
 resumen="Boletín, certificado de gas, CUPS y cédula: qué pedir a la promotora para que el comprador entre con todo funcionando.",
 body=f'''<p class="meta">Guía para inmobiliarias que comercializan obra nueva · Actualizada en noviembre de 2026</p>
<p>En una vivienda de segunda mano casi siempre hay un contrato que pasar a otro nombre. En obra nueva no: la vivienda nunca ha tenido suministro, así que hay que pedir una <strong>primera alta</strong> de luz y, si la hay, de gas. Es un trámite con más pasos que un <a href="@@guia-titular@@">cambio de titular</a> y conviene empezarlo antes de la firma de la escritura.</p>
<h2>Luz de obra no es luz de la vivienda</h2>
<p>Durante la construcción, el edificio funciona con un suministro provisional de obra, que es un contrato eventual de menos de doce meses. Ese contrato es de la constructora y no sirve para entrar a vivir. Cada vivienda necesita su propio punto de suministro, con su propio <a href="@@guia-cups@@">CUPS</a>, y su propio contrato a nombre del comprador.</p>
<p>Normalmente es la promotora quien tramita con la distribuidora la conexión del edificio a la red (la acometida). Cuando la distribuidora asigna el CUPS de cada vivienda, el comprador ya puede contratar la luz.</p>
<h2>Qué documentos hacen falta para la luz</h2>
<ul>
<li><strong>Boletín eléctrico (CIE) de la vivienda:</strong> en obra nueva siempre hace falta. Lo emite la empresa instaladora y se registra en la comunidad autónoma. Indica, además, la potencia máxima que admite la instalación.</li>
<li><strong>CUPS</strong> de la vivienda.</li>
<li><strong>Datos del comprador:</strong> nombre, DNI o NIE, IBAN y contacto (ver la <a href="@@guia-datos@@">checklist de datos</a>).</li>
<li><strong>Cédula de habitabilidad o licencia de primera ocupación,</strong> según la comunidad autónoma (ver más abajo).</li>
</ul>
<h2>¿Hace falta cédula de habitabilidad?</h2>
<p>Depende de la comunidad autónoma. Según la OCU, la mantienen ocho: Cataluña, Navarra, Canarias, Extremadura, Baleares, La Rioja, Asturias y Murcia, y en ellas puede pedirse para dar de alta los suministros. En el resto se ha sustituido por la licencia municipal de primera ocupación o por una declaración responsable. Como los requisitos cambian y cada distribuidora puede pedir documentación distinta, lo seguro es confirmarlo con la promotora antes de dar una fecha de entrega.</p>
<h2>Qué se paga en la primera alta de luz</h2>
<p>Son derechos regulados que cobra la distribuidora a través de la factura de la comercializadora: derechos de acceso (unos 19,70 € por kW), de extensión (unos 17,37 € por kW) y de enganche, más IVA. En un edificio nuevo, parte de estos costes puede haberlos asumido ya la promotora al pagar la acometida, así que conviene preguntarle qué está abonado y qué no antes de informar al comprador.</p>
<h2>Y el gas</h2>
<p>Si la promoción tiene gas natural, el proceso es parecido:</p>
<ul>
<li>La vivienda necesita el <strong>certificado de la instalación de gas</strong>, emitido por un instalador autorizado.</li>
<li>El comprador contrata con una comercializadora, que pide a la distribuidora el alta y la <strong>puesta en servicio</strong>.</li>
<li>La distribuidora tiene un plazo máximo de 6 días hábiles para validar la solicitud y otros 6 días hábiles para las comprobaciones de la puesta en servicio.</li>
</ul>
<p>El gas tiene un CUPS distinto al de la luz y su propio contrato. Más adelante, la instalación tendrá que pasar la inspección periódica que explicamos en la guía de <a href="@@guia-gas@@">cambio de titular del gas</a>.</p>
<div class="nota"><strong>Consejo para la agencia:</strong> si comercializas una promoción, pide a la promotora, para cada vivienda, el CUPS de luz y gas, el boletín eléctrico y el certificado de gas, y la fecha prevista de conexión. Con eso puedes tramitar los suministros en cuanto se firme la compraventa.</div>
<h2>Qué potencia contratar</h2>
<p>El boletín marca la potencia máxima de la instalación, pero no hace falta contratarla entera. Las viviendas nuevas suelen tener placa de inducción, aerotermia o preinstalación para cargar el coche eléctrico, así que conviene ajustarla al uso real desde el principio, porque después solo se puede cambiar una vez cada 12 meses. Lo explicamos en la guía <a href="@@guia-potencia@@">qué potencia de luz contratar en un piso</a>.</p>
{cta()}'''),

dict(group="guia-herencia", slug="cambio-titular-luz-gas-fallecimiento-herencia", tag="Herencias",
 h1="Luz y gas de un piso heredado: cambio de titular por fallecimiento",
 title="Cambio de titular de luz y gas por fallecimiento",
 desc="Qué hacer con la luz y el gas de un piso heredado: documentos para el cambio de titular por fallecimiento, qué pasa con las deudas y cómo mantener el suministro hasta la venta.",
 resumen="Documentos, deudas del fallecido y cómo mantener la luz y el gas mientras se vende la vivienda.",
 body=f'''<p class="meta">Guía para inmobiliarias y administradores de fincas · Actualizada en noviembre de 2026</p>
<p>Muchas de las viviendas que llegan a una inmobiliaria son herencias. Y en casi todas pasa lo mismo: la luz y el gas siguen a nombre de la persona fallecida, los recibos se cargan en una cuenta que el banco ha bloqueado y nadie sabe muy bien quién tiene que hacer el trámite. Resolverlo al captar el inmueble evita sorpresas en las visitas y en la entrega de llaves.</p>
<h2>El contrato no se cancela solo</h2>
<p>Cuando el titular fallece, el contrato de suministro no se da de baja automáticamente: la luz y el gas siguen funcionando y se siguen emitiendo facturas a su nombre. El problema llega cuando el banco bloquea la cuenta del fallecido y los recibos se devuelven. Un recibo devuelto puede acabar en impago y, si no se resuelve, la comercializadora puede iniciar el procedimiento de corte.</p>
<p>Además, el contrato de suministro es personal y su titular debe ser quien usa la energía. Por eso lo correcto es hacer un <a href="@@guia-titular@@">cambio de titular</a> a nombre de un heredero o de la persona que vaya a ocuparse de la vivienda.</p>
<h2>Quién puede ponerlo a su nombre</h2>
<p>Lo habitual es que lo pida el cónyuge o la pareja que vive en la vivienda, o uno de los herederos. Si hay varios herederos, basta con que el contrato quede a nombre de uno de ellos, normalmente el que se encarga de la venta o de los gastos del piso. Cada comercializadora puede pedir una forma distinta de acreditar la relación con la vivienda.</p>
<h2>Qué documentos se suelen pedir</h2>
<ul>
<li>Nombre completo y DNI o NIE del nuevo titular.</li>
<li>Certificado de defunción del titular anterior.</li>
<li>Un documento que acredite el derecho a usar la vivienda: testamento, declaración de herederos, escritura o, en su caso, contrato de alquiler. No todas las comercializadoras lo piden, pero conviene tenerlo a mano.</li>
<li>El <a href="@@guia-cups@@">CUPS</a> de la luz y el del gas, y los datos del contrato actual (aparecen en cualquier factura).</li>
<li>Un IBAN del nuevo titular para domiciliar los recibos.</li>
<li>Teléfono y email de contacto.</li>
</ul>
<p>El resto de datos los tienes en la <a href="@@guia-datos@@">checklist de datos para tramitar luz y gas</a>.</p>
<h2>¿Cuánto cuesta?</h2>
<p>El cambio de titular, manteniendo la misma potencia, suele ser gratuito. Lo que puede tener coste es lo que se haga a la vez: cambiar la <a href="@@guia-potencia@@">potencia contratada</a> o, en instalaciones muy antiguas, la revisión que puede pedir la distribuidora.</p>
<h2>¿Y las deudas del fallecido?</h2>
<p>Poner el contrato a nombre de un heredero no le obliga, por sí solo, a pagar las facturas antiguas. Pero las deudas del fallecido, también las de luz y gas, forman parte de la herencia, y quien la acepta responde de ellas según cómo la acepte (pura y simplemente o a beneficio de inventario). Si hay recibos pendientes, lo prudente es:</p>
<ul>
<li>Pedir una factura o un certificado de deuda antes de hacer el trámite.</li>
<li>Solicitar un contrato nuevo <strong>sin subrogación</strong>, para que empiece desde cero, y resolver la deuda pendiente dentro del reparto de la herencia.</li>
</ul>
<div class="nota"><strong>Consejo para la agencia:</strong> cuando captes un piso heredado, pregunta a los herederos a nombre de quién están la luz y el gas y en qué cuenta se cargan los recibos. Si la respuesta es "a nombre de mi madre, en su cuenta", conviene hacer el cambio de titular antes de empezar las visitas.</div>
<h2>Si el piso se va a vender: no lo des de baja</h2>
<p>Ante una vivienda vacía, la tentación es dar de baja la luz y el gas para no pagar más. Normalmente no compensa: sin luz no se pueden enseñar bien el piso ni hacer reparaciones, y volver a dar de alta el suministro tiene costes regulados y plazos, y puede exigir boletín (lo explicamos en la guía de <a href="@@guia-alta@@">alta de luz en un piso sin suministro</a>). En el gas, si la instalación pasa mucho tiempo sin suministro, el alta puede requerir además un certificado de instalación.</p>
<p>Lo práctico es mantener los contratos activos a nombre de uno de los herederos mientras dure la venta y, el día de la firma, hacer el cambio de titular al comprador, con la foto de las lecturas de los contadores. Si la vivienda va a estar mucho tiempo vacía, se puede valorar bajar la potencia para pagar menos de término fijo.</p>
<h2>El bono social no se hereda</h2>
<p>Si la persona fallecida tenía bono social, este no se traspasa al nuevo titular. Quien se quede la vivienda para vivir en ella tendrá que solicitarlo a su nombre, si cumple los requisitos.</p>
<h2>No te olvides del gas</h2>
<p>El gas tiene su propio contrato y su propio CUPS, así que hay que hacer el cambio de titular aparte. Aprovecha para preguntar cuándo fue la última inspección periódica de la instalación: lo explicamos en la guía de <a href="@@guia-gas@@">cambio de titular del gas</a>.</p>
{cta("¿Llevas la venta de un piso heredado? Pásanos el contacto del heredero y nos ocupamos de poner la luz y el gas a su nombre, y después a nombre del comprador.")}'''),

dict(group="guia-comunidad", slug="luz-comunidad-de-propietarios-zonas-comunes", tag="Comunidades",
 h1="Luz de las zonas comunes de una comunidad de propietarios: titular, potencia e inspecciones",
 title="Luz de la comunidad de propietarios: titular y potencia",
 desc="A nombre de quién va la luz de portal, escalera, ascensor y garaje, qué documentos pide la comercializadora, qué peaje corresponde (2.0TD o 3.0TD) y cada cuánto hay inspección.",
 resumen="Quién firma, qué documentos se piden, 2.0TD o 3.0TD y la inspección periódica de las instalaciones comunes.",
 body=f'''<p class="meta">Guía para administradores de fincas · Actualizada en noviembre de 2026</p>
<p>Además de los suministros de cada vivienda, cada edificio tiene uno o varios contratos de luz para las zonas comunes: portal, escaleras, ascensor, garaje, grupo de presión o alumbrado exterior. Es un contrato que se revisa poco y en el que se acumulan errores: titulares que ya no corresponden, potencias de hace décadas o inspecciones olvidadas.</p>
<h2>A nombre de quién debe estar el contrato</h2>
<p>El titular debe ser la <strong>comunidad de propietarios</strong>, con su propio NIF (el de las comunidades de propietarios empieza por la letra H). Así el contrato no depende de quién sea presidente en cada momento: cuando cambia el presidente o el administrador, el titular sigue siendo el mismo.</p>
<p>En edificios antiguos es frecuente encontrar el contrato de zonas comunes a nombre de un antiguo presidente, de un vecino o incluso de la promotora. En ese caso conviene hacer un <a href="@@guia-titular@@">cambio de titular</a> a nombre de la comunidad.</p>
<h2>Quién firma y qué documentos se piden</h2>
<p>Firma en nombre de la comunidad su representante: el presidente o, si así se ha acordado, el administrador de fincas. Para un alta, un cambio de titular o un cambio de comercializadora se suele pedir:</p>
<ul>
<li>NIF de la comunidad de propietarios.</li>
<li>DNI de la persona que firma en representación de la comunidad.</li>
<li>Acta de la junta en la que se nombró al presidente o al administrador.</li>
<li>El <a href="@@guia-cups@@">CUPS</a> de cada suministro (cada contador de zonas comunes tiene el suyo).</li>
<li>La cuenta bancaria de la comunidad para domiciliar los recibos.</li>
</ul>
<div class="nota"><strong>Consejo para el despacho:</strong> cuando entres a gestionar una comunidad nueva, haz inventario de todos sus suministros (luz de escalera, ascensor, garaje, bombas, gas de la calefacción central si la hay) con su CUPS, su titular, su potencia y su comercializadora. Es la base para detectar contratos mal puestos o potencias que sobran.</div>
<h2>2.0TD o 3.0TD: depende de la potencia</h2>
<ul>
<li><strong>Hasta 15 kW: peaje 2.0TD.</strong> Es el mismo que el de una vivienda, con dos potencias (punta y valle) y tres periodos de energía. Suele ser el caso de edificios sin ascensor o con un ascensor y pocos equipos más.</li>
<li><strong>Más de 15 kW: peaje 3.0TD.</strong> Tiene seis periodos de potencia y seis de energía. En lugar de que salte el limitador, un maxímetro registra la potencia demandada y el exceso se factura con penalización. Es habitual en edificios con varios ascensores, garaje grande, bombas o depuradora.</li>
</ul>
<p>En ambos casos, la potencia contratada se paga todos los meses aunque no se use, así que una potencia sobredimensionada es un gasto fijo para todos los vecinos. Antes de bajarla, conviene revisar la potencia máxima demandada en el último año (la registra el contador inteligente) y qué equipos funcionan a la vez. Los costes regulados de subir o bajar la potencia y el límite de un cambio cada 12 meses son los mismos que explicamos en la guía <a href="@@guia-potencia@@">qué potencia de luz contratar</a>.</p>
<h2>El bono social no se aplica</h2>
<p>El bono social eléctrico es solo para personas físicas en su vivienda habitual, así que no se puede aplicar al contrato de las zonas comunes.</p>
<h2>La inspección periódica de las instalaciones comunes</h2>
<p>El Reglamento Electrotécnico para Baja Tensión (instrucción ITC-BT-05) obliga a pasar inspecciones periódicas a determinadas instalaciones. Las hace un Organismo de Control Autorizado (OCA), que contrata y paga la comunidad. Las más habituales en un edificio de viviendas son:</p>
<ul>
<li><strong>Instalaciones comunes de edificios de viviendas de más de 100 kW de potencia total instalada:</strong> cada 10 años.</li>
<li><strong>Garajes de más de 25 plazas:</strong> cada 5 años.</li>
<li><strong>Piscinas de más de 10 kW:</strong> cada 5 años.</li>
</ul>
<p>Si el resultado es condicionado o negativo, la comunidad tiene que corregir los defectos en el plazo que indique el acta. Cada comunidad autónoma controla el cumplimiento y puede tener sus propios procedimientos, así que conviene confirmarlo con un OCA o con el instalador de confianza de la finca.</p>
<h2>Si el edificio tiene calefacción central de gas</h2>
<p>La calefacción central suele tener un contrato de gas propio, a nombre de la comunidad, con un peaje que asigna la distribuidora según el consumo del año anterior. Las comunidades con calefacción central pueden, en determinadas condiciones, acogerse a la tarifa regulada de gas (TUR); como los requisitos han cambiado varias veces en los últimos años, conviene comprobarlos antes de renovar el contrato. La instalación también tiene sus propias inspecciones, como explicamos en la guía de <a href="@@guia-gas@@">cambio de titular del gas</a>.</p>
<h2>Y los pisos de la comunidad</h2>
<p>Cada vez que un propietario vende o alquila su piso, hay que hacer el cambio de titular de la luz y el gas de esa vivienda. Son trámites que suelen acabar en el despacho como consulta. Tienes los detalles en la guía sobre <a href="@@guia-alquiler@@">luz y gas en un piso de alquiler</a> y en la <a href="@@guia-datos@@">checklist de datos</a>.</p>
{cta("¿Administras fincas? Cuando un propietario de tus comunidades vende o alquila, pásanos el contacto y nos ocupamos de la luz y el gas. Tu despacho cobra una comisión por cada alta.")}'''),
]

for g in GUIAS:
    page(lang=L, group=g["group"], path=f'guias/{g["slug"]}/', nav="guias",
         title=g["title"] + " | Gestión Energía" if len(g["title"]) <= 42 else g["title"], desc=g["desc"],
         article=dict(headline=g["h1"], date=D),
         body=page_hero(L, g["h1"], g["resumen"], crumbs=[("Guías", "@@guias@@"), (g["tag"], None)])
              + f'<section class="section"><div class="wrap"><article class="prose">{g["body"]}</article></div></section>')

cards = "".join(f'<a class="guia-card" href="@@{g["group"]}@@"><span class="tag">{g["tag"]}</span><h3>{g["h1"]}</h3><p>{g["resumen"]}</p></a>' for g in GUIAS)
page(lang=L, group="guias", path="guias/",
 title="Guías de luz y gas para inmobiliarias | Gestión Energía",
 desc="Guías prácticas sobre cambio de titular, altas de luz, boletín eléctrico, CUPS y suministros para expats, pensadas para inmobiliarias y administradores de fincas.",
 body=page_hero(L, "Guías de luz y gas <span>para el sector inmobiliario</span>",
   "Respuestas claras a las dudas de suministro que aparecen en cada compraventa y cada alquiler.", crumbs=[("Guías", None)])
 + f'<section class="section"><div class="wrap"><div class="guias-grid" style="margin-top:0">{cards}</div></div></section>' + cta_block(L))
