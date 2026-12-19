#!/usr/bin/env node
/*
 * Genera el documento de arquitectura en Word a partir de un JSON de contenido.
 *
 * Uso: node gen_doc.js architecture/add/5-documents/source/document.json architecture/add/5-documents/
 *
 * Si el segundo argumento es una carpeta (o se omite: "architecture/add/5-documents/"), el archivo
 * se llama Architecture-Document-v<version>.docx, con la version de la ultima
 * fila de "control". Asi cada version queda en su propio archivo y las
 * anteriores se conservan. Tambien acepta una ruta .docx explicita.
 *
 * El estilo vive en doc_style.js (comun con el registro de diseno ADD); aqui
 * solo la estructura del documento. El contenido vive en el JSON. Las rutas de
 * imagenes del JSON son relativas a la carpeta del JSON. No se modifica por
 * proyecto.
 */
const fs = require('fs');
const path = require('path');
const S = require('./doc_style');

const specPath = process.argv[2];
if (!specPath) { console.error('Uso: node gen_doc.js architecture/add/5-documents/source/document.json architecture/add/5-documents/'); process.exit(1); }
const spec = S.readerText(JSON.parse(fs.readFileSync(S.inProject(specPath), 'utf8')));
const outPath = S.resolveOut(process.argv[3], spec.control, 'Architecture-Document');
const baseDir = path.dirname(path.resolve(specPath));

function body(k) {
  const { p, paras, parasKeep, bullets, blank, mono, hb, image, cleanTable, scenarioTable, arr, H2, H3, H4, CONTENT_W } = k;
  const c = [];

  c.push(hb(H2, 'Introducción'), ...paras(spec.introduccion));

  const ctx = spec.contexto || {};
  c.push(hb(H2, '1. Contexto de la Solución'));
  // Leyenda de la escala de respaldo del proyecto (regla del plugin, 2.20.2), si el texto usa niveles.
  if (spec.escala_respaldo) c.push(p(`Nivel de respaldo: ${spec.escala_respaldo}`));
  c.push(hb(H3, '1.1 Situación Actual'), ...paras(ctx.situacion));
  c.push(hb(H3, '1.2 Objetivo'), ...paras(ctx.objetivo));
  if (ctx.diagrama) c.push(hb(H3, '1.3 Vista de Contexto C4'), image(ctx.diagrama));

  const dr = spec.drivers || {};
  c.push(hb(H2, '2. Drivers Arquitectónicos'));
  c.push(hb(H3, '2.1 Funcionalidades Principales'));
  // Regla del plugin (2.20.0): el texto va antes del diagrama, para que llene la página en vez de
  // dejarla a medias cuando la figura no cabe y salta a la siguiente.
  c.push(...bullets(dr.funcionalidades));
  if (dr.diagrama_casos_uso) c.push(image(dr.diagrama_casos_uso, 'Diagrama de casos de uso'));
  c.push(hb(H3, '2.2 Restricciones'), ...bullets(dr.restricciones));
  c.push(hb(H3, '2.3 Supuestos'), ...bullets(dr.supuestos));
  c.push(hb(H3, '2.4 Atributos de Calidad'));
  const esc = arr(dr.escenarios);
  if (esc.length) {
    c.push(p('El árbol de utilidad resume los atributos de calidad, sus refinamientos y los escenarios que los concretan, con su prioridad para el negocio y su dificultad técnica (A = alta, M = media, B = baja).'));
    c.push(cleanTable([['Atributo', 'Refinamiento', 'Escenario', 'Prioridad (N, D)'],
      ...esc.map((q) => [q.atributo, q.refinamiento || '', `${q.id} — ${q.nombre}`, `(${q.negocio || '—'}, ${q.dificultad || '—'})`])],
      [1900, 2300, 3660, 1500]));
    // Prioridad provisional (regla del plugin, 2.20.2): la nota de los requisitos que lo dice, tal cual.
    arr(dr.escenarios_nota).forEach((t) => c.push(p(t)));
    c.push(blank(240));
    esc.forEach((q, i) => { c.push(scenarioTable(q), blank(i === esc.length - 1 ? 200 : 240)); });
  }
  if (arr(dr.preocupaciones).length) c.push(hb(H3, '2.5 Preocupaciones Arquitectónicas'), ...bullets(dr.preocupaciones));

  const de = spec.decisiones || {};
  c.push(hb(H2, '3. Decisiones de Arquitectura'));
  if (de.estilo) {
    c.push(hb(H3, `3.1 Estilo Arquitectónico: ${de.estilo.nombre}`), ...(de.estilo.diagrama ? parasKeep : paras)(de.estilo.texto));
    if (de.estilo.diagrama) c.push(image(de.estilo.diagrama));
  }
  c.push(hb(H3, '3.2 Patrones'));
  arr(de.patrones).forEach((pt, i) => c.push(hb(H4, `3.2.${i + 1} ${pt.nombre}`), ...paras(pt.texto)));
  let sub = 3;
  if (de.base_datos) c.push(hb(H3, `3.${sub++} Base de Datos`), ...paras(de.base_datos));
  if (de.cloud) {
    c.push(hb(H3, `3.${sub++} Servicios Cloud Seleccionados`), ...paras(de.cloud.texto));
    if (de.cloud.servicios) c.push(cleanTable([['Servicio', 'Uso'], ...de.cloud.servicios], [3000, CONTENT_W - 3000]), blank());
  }
  if (arr(spec.tacticas).length) {
    c.push(hb(H3, `3.${sub++} Tácticas por Atributo`), p('Tácticas de calidad aplicadas en el diseño, agrupadas por el atributo que atienden.'));
    c.push(cleanTable([['Atributo', 'Táctica', 'Escenarios', 'ADR'], ...spec.tacticas], [2200, 3200, 2000, CONTENT_W - 7400]), blank());
  }
  // Lista de ADR (regla del plugin, 2.20.0): los ADR completos están en la carpeta adr/ del repositorio (2.20.1).
  if (arr(spec.lista_adr).length) {
    c.push(hb(H3, `3.${sub++} Registros de Decisión (ADR)`), p('Decisiones que se tomaron comparando alternativas viables. Cada una está completa, con su contexto, sus alternativas y sus consecuencias, en la carpeta adr/ del repositorio del proyecto.'),
      cleanTable([['ADR', 'Tema', 'Decisión', 'Drivers'], ...spec.lista_adr], [1100, 3000, 3200, CONTENT_W - 7300]));
    // Números que faltan en la lista (regla del plugin, 2.20.2): lo arma build_json.py.
    c.push(spec.lista_adr_nota ? p(spec.lista_adr_nota) : blank());
  }

  const vi = spec.vistas || {};
  c.push(hb(H2, '4. Definición de Arquitectura'));
  c.push(hb(H3, '4.1 Vista Funcional'));
  if (vi.contenedores) c.push(hb(H4, '4.1.1 Diagrama de contenedores'), ...parasKeep(vi.contenedores.texto), image(vi.contenedores.diagrama));
  if (vi.componentes) c.push(hb(H4, '4.1.2 Diagrama de componentes'), ...parasKeep(vi.componentes.texto), image(vi.componentes.diagrama));
  let vsub = 2;
  if (vi.informacion) c.push(hb(H3, `4.${vsub++} Vista de Información (Base de Datos)`), ...parasKeep(vi.informacion.texto), image(vi.informacion.diagrama));
  if (vi.despliegue) c.push(hb(H3, `4.${vsub++} Vista de Despliegue`), ...parasKeep(vi.despliegue.texto), image(vi.despliegue.diagrama));
  if (vi.desarrollo) {
    c.push(hb(H3, `4.${vsub++} Vista de Desarrollo (Paquetes)`), ...paras(vi.desarrollo.texto));
    String(vi.desarrollo.arbol || '').split('\n').forEach((l) => c.push(mono(l)));
    c.push(blank());
  }

  // Herramientas y tecnologías (regla del plugin, 2.20.0): solo lo decidido, con su fuente.
  let sec = 5;
  const tools = arr(spec.herramientas);
  if (tools.length) {
    c.push(hb(H2, `${sec++}. Herramientas y Tecnologías`), p('Tecnologías y herramientas que se decidieron en el proceso de diseño, con la decisión de donde salen. Las que aún no se deciden remiten a los pendientes.'));
    const withSource = tools.some((r) => arr(r).length > 2);
    c.push(withSource
      ? cleanTable([['Categoría', 'Herramientas', 'Fuente'], ...tools.map((r) => [r[0], r[1], r[2] || '—'])], [1800, CONTENT_W - 4000, 2200])
      : cleanTable([['Categoría', 'Herramientas'], ...tools], [1800, CONTENT_W - 1800]), blank());
  }

  if (arr(spec.trazabilidad).length) {
    c.push(hb(H2, `${sec++}. Trazabilidad de los Drivers`));
    c.push(p('Relación de cada driver con las decisiones, los elementos y las vistas que lo atienden.'));
    c.push(cleanTable([['Driver', 'Decisiones', 'Elementos', 'Vistas'], ...spec.trazabilidad], [2300, 3300, 2100, CONTENT_W - 7700]), blank());
  }
  const va = spec.validacion;
  if (va) {
    const n = sec++;
    c.push(hb(H2, `${n}. Validación de la Arquitectura`));
    c.push(...paras(va.metodo || 'La arquitectura se evaluó contra los escenarios de calidad con un análisis inspirado en ATAM: para cada escenario se revisaron el enfoque que lo atiende, los puntos de sensibilidad, los compromisos y la prueba con que se validará.'));
    let vs = 1;
    if (arr(va.escenarios).length) {
      c.push(hb(H3, `${n}.${vs++} Análisis por Escenario`));
      c.push(cleanTable([['Escenario', 'Enfoque', 'Sensibilidad y compromisos', 'Prueba'],
        ...va.escenarios.map((e) => [e.id, e.enfoque, e.sensibilidad, e.prueba])], [1300, 2700, 2800, 2560]), blank());
    }
    if (arr(va.riesgos).length) {
      c.push(hb(H3, `${n}.${vs++} Riesgos`));
      c.push(cleanTable([['ID', 'Riesgo', 'Impacto', 'Mitigación', 'Estado'],
        ...va.riesgos.map((r) => [r.id, r.riesgo, r.impacto, r.mitigacion, r.estado])], [800, 3100, 1300, 2700, 1460]), blank());
    }
    if (arr(va.temas).length) c.push(hb(H3, `${n}.${vs++} Temas de Riesgo`), ...bullets(va.temas));
  }

  // Riesgos y pendientes (regla del plugin, 2.20.0): los riesgos abiertos de risks.md y los pendientes del tablero.
  const pe = spec.pendientes;
  const rk = arr(spec.riesgos);
  const hasPend = pe && arr(pe.drivers).length;
  if (rk.length || hasPend) {
    const n = sec++;
    let rs = 1;
    c.push(hb(H2, rk.length ? `${n}. Riesgos y Pendientes del Diseño` : `${n}. Pendientes del Diseño`));
    if (rk.length) {
      c.push(hb(H3, `${n}.${rs++} Riesgos`), p('Lo que puede salir mal con el diseño actual, con su probabilidad, su impacto y la respuesta acordada. Salen del registro de riesgos del proceso de diseño.'),
        cleanTable([['ID', 'Riesgo', 'Probabilidad', 'Impacto', 'Respuesta'],
        ...rk.map((r) => [r.id, r.fuente ? `${r.riesgo} (${r.fuente})` : r.riesgo, r.probabilidad, r.impacto, r.respuesta])],
        [900, 3060, 1700, 1700, CONTENT_W - 7360]), blank());
    }
    if (hasPend) {
      if (rk.length) c.push(hb(H3, `${n}.${rs++} Pendientes`));
      c.push(...paras(pe.texto || 'Drivers que el diseño todavía no aborda por completo, según el tablero del proceso de diseño a la fecha de esta versión.'));
      c.push(cleanTable([['Driver', 'Estado', 'Qué falta'], ...pe.drivers.map((d) => [d.id, d.estado, d.falta])], [2600, 2000, CONTENT_W - 4600]), blank());
    }
  }
  // Anexo (regla del plugin, 2.18): el modelo de datos con los nombres del código, en inglés.
  if (spec.anexo_modelo_codigo) {
    c.push(hb(H2, 'Anexo A. Modelo de datos para el código'));
    c.push(p('El mismo modelo de datos de la vista de información, con los nombres que llevan las entidades, los atributos y las enumeraciones en el código. Se genera desde el mismo spec, así que siempre coincide con la vista en español.'));
    c.push(image(spec.anexo_modelo_codigo, 'Modelo de datos para el código'));
  }
  return c;
}

S.generate({
  baseDir, cover: spec.portada, control: spec.control, outPath,
  controlDefault: ['1.0', '', '', 'Versión inicial del documento de arquitectura.'],
  buildBody: body, figures: spec.figuras || {},
}).catch((e) => { console.error(e); process.exit(1); });
