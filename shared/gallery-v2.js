(() => {
  'use strict';
  const LANG_KEYS = ['fjson-gallery-v2-lang', 'fjson-gallery-lang'];
  const storedLang = LANG_KEYS.map(key => localStorage.getItem(key)).find(value => value === 'es' || value === 'en');
  const state = { data: null, recipes: null, view: 'overview', rank: 'quality', query: '', family: 'all', status: 'all', lang: storedLang || 'es' };
  let recipeReturnFocus = null;
  const metricKeyByRank = { quality: 'quality', decode: 'decode_tps', prefill: 'prefill_tps', context: 'context_tokens' };
  const $ = (selector, root = document) => root.querySelector(selector);
  const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];
  const locale = () => state.lang === 'es' ? 'es-CO' : 'en-US';
  const copy = {
    es: {
      tabs: ['Resumen','Rankings','Evidencia','Entregables'],
      result: n => `${n} modelos visibles`,
      pending: 'Pendiente',
      recipe: 'Receta',
      openRecipe: 'Ver receta llama.cpp',
      openModel: 'Ver detalle y receta del modelo',
      recipeMissing: 'Receta no publicada todavía.',
      recipeRequirements: 'Antes de copiar: usa el runtime indicado en la fuente, coloca los archivos GGUF y auxiliares indicados en el directorio de trabajo y añade llama-server al PATH. Adapta la memoria y los threads a tu equipo; las cifras publicadas pertenecen a la receta y al hardware medidos.',
      upstreamLabel: 'Referencia upstream (no equivalente)',
      source: 'Fuente',
      empty: 'No hay modelos para estos filtros.',
      openEvidence: 'Abrir evidencia ↗',
      familyAll: 'Todas',
      statusAll: 'Todos',
      status: { certified: 'certificado', candidate: 'candidato', benchmarking: 'benchmarking', utility: 'utilidad', failed: 'fallido' },
      cols: { rank: '#', model: 'Modelo', modelRole: 'Modelo / rol', quality: 'Calidad', decode: 'Decode', prefill: 'Prefill', context: 'Contexto', status: 'Estado' },
      explainers: {
        quality: 'Calidad = score determinista y tareas aprobadas; mayor es mejor.',
        decode: 'Decode = velocidad de generación en tokens por segundo; mayor es mejor.',
        prefill: 'Prefill = velocidad de lectura del prompt en tokens por segundo; mayor es mejor.',
        context: 'Contexto = ventana configurada en tokens; K usa bloques de 1024. No es duración en segundos.'
      },
      error: 'No fue posible cargar los datos de la Gallery.'
    },
    en: {
      tabs: ['Overview','Rankings','Evidence','Artifacts'],
      result: n => `${n} models visible`,
      pending: 'Pending',
      recipe: 'Recipe',
      openRecipe: 'View llama.cpp recipe',
      openModel: 'View model details and recipe',
      recipeMissing: 'Recipe not published yet.',
      recipeRequirements: 'Before copying: use the runtime named in the source, place the listed GGUF and auxiliary files in the working directory, and add llama-server to PATH. Adapt memory and threads to your hardware; published figures belong to the measured recipe and hardware.',
      upstreamLabel: 'Upstream reference (not equivalent)',
      source: 'Source',
      empty: 'No models match these filters.',
      openEvidence: 'Open evidence ↗',
      familyAll: 'All',
      statusAll: 'All',
      status: { certified: 'certified', candidate: 'candidate', benchmarking: 'benchmarking', utility: 'utility', failed: 'failed' },
      cols: { rank: '#', model: 'Model', modelRole: 'Model / role', quality: 'Quality', decode: 'Decode', prefill: 'Prefill', context: 'Context', status: 'Status' },
      explainers: {
        quality: 'Quality = deterministic score and passed tasks; higher is better.',
        decode: 'Decode = generation speed in tokens per second; higher is better.',
        prefill: 'Prefill = prompt ingestion speed in tokens per second; higher is better.',
        context: 'Context = configured window in tokens; K uses 1024-token blocks. It is not elapsed seconds.'
      },
      error: 'The Gallery data could not be loaded.'
    }
  };
  const intentsEs = [
    ['01','Agente por defecto','architect-35b-q6','Arquitectura, UI y trabajo mixto con gates productivos.'],
    ['02','Contexto largo','architect-35b-q6','Único default respaldado por ladder profundo publicado.'],
    ['03','Español estricto','thinkingcap-27b-q4','Carril especializado; úsalo por adherencia, no por velocidad.'],
    ['04','Nueva generación','qwen38-27b-q4','Contrato actual 6/6 reconciliado; seleccionable, no default.'],
    ['05','Auxiliar CPU-only','gemma4-e4b-q4-mtp','Canary CPU-only 4/4; publicación del alias pendiente de apply gate.']
  ];
  const intentsEn = [
    ['01','Default agentic','architect-35b-q6','Architecture, UI and mixed work with production gates.'],
    ['02','Long context','architect-35b-q6','The only default backed by a published deep ladder.'],
    ['03','Strict Spanish','thinkingcap-27b-q4','Specialist lane; choose it for adherence, not speed.'],
    ['04','New generation','qwen38-27b-q4','Current contract reconciled 6/6; selectable, not default.'],
    ['05','CPU-only auxiliary','gemma4-e4b-q4-mtp','CPU-only canary 4/4; alias publication pending the apply gate.']
  ];
  const dataEs = {
    'qwen4-native-context-20261210': { title: 'Qwen4 Fast y contexto nativo: alcance y cierre', summary: 'Fast aceptada por trabajo real; memoria y calidad se separan. Fallos originales conservados, recuperación local acotada y límites de integración de Pithagoras.' },
    'qwen4-inkling-wave-20261205': { title: 'Qwen4-35B-A3B + Inkling-2-Mini DSpark', summary: 'Dos lanes bajo demanda medidas con la misma batería de 13 casos: Qwen4 13/13 con una aguja de 121.249 tokens; Inkling-2-Mini con DSpark 13/13 y decode de 29,5 a 37,3 tok/s. Architect sigue como default residente.' },
    'flash-next-execution-20261124': { title: 'Cómo ejecutamos Flash-Next y 27B aquí (redactado por el modelo)', summary: 'Resumen ejecutivo escrito por Flash-Next a través de un agente de código: receta, residencia sostenida, lecturas de guardas, sus propias métricas de autoría y los comandos reales de lanzamiento.' },
    'flash-next-ec64-sustained-20261124': { title: 'Residencia sostenida Flash-Next EC64', summary: 'Una residencia continua de 10.185 s a 64K con el modelo por defecto residente; 39/39 peticiones correctas entre 56k y 60k tokens; revisión de margen del host.' },
    'qwen38-intake-20260815': { title: 'Ingreso de Qwen3.8 27B', summary: 'Herramientas Q4/Q6, velocidad MTP, gates controlados de actualización de runtime y forense acotada.' },
    'production-certification-20260729': { title: 'Certificación de producción', summary: '24/24 tareas en vivo; enrutamiento de producción por rol.' },
    'portfolio-optimization-v1': { title: 'Optimización del 27B denso', summary: 'Integridad a 64K, YaRN, ubatch adaptativo y evidencia visual.' },
    'context-ladder-20260710': { title: 'Escalera de contexto', summary: 'Escalera de recuperación con contabilidad de tokens en 21 alias.' },
    'best-real-bench': { title: 'Agentes best-real', summary: 'Validación con tareas reales para las mejores lanes locales.' },
    'visual-3d-bench': { title: 'Visual 3D', summary: '64 entregables HTML ejecutables: 49 artefactos primarios y 15 secundarios.' },
    'dflash-bench': { title: 'Piloto DFlash', summary: 'Resultado negativo medido; no promovido.' },
    'architect-full-editorial-20260815': { title: 'Editorial completo de Architect', summary: 'Exportación gobernada D1/D2/D3 con QA en tres viewports.' },
    'miniv-historical-closure-20260821': { title: 'Cierre histórico (ago)', summary: 'Cierre seguro R0–R5: control Architect 3/3, contrato Qwen 6/6, tareas válidas Gemma 4/4, integridad 54/54; R6 sigue con gate separado.' },
    'miniv-consolidation-20260820': { title: 'Consolidación Qwen (ago)', summary: 'Cinco lanes Qwen vigentes con recibos directos acotados; Q4-fast/Q4/Q6 pasaron 3/3 cada una y siguen sin ser default.' },
    'flash-next-expert-cache-20260912': { title: 'Caché de expertos Flash-Next', summary: 'Lane Qwen3.8 Flash-Next UD-IQ3_XXS con 48 slots de caché MoE: 32K/32=32,27 tok/s, 64K/32=34,84, 128K/32=35,76, 128K/48 entre 36,33 y 37,92; 24,2× decode frente al baseline de 1,57; contenido exacto 3/3 en cada escalón.' }
  };
  const localized = item => (state.lang === 'es' && dataEs[item.id]) ? { ...item, ...dataEs[item.id] } : item;
  const fmt = (value, digits = 1) => value === null || value === undefined ? copy[state.lang].pending : Number(value).toLocaleString(locale(), { maximumFractionDigits: digits });
  const formatRate = value => value === null || value === undefined ? `<span class="model-role">${copy[state.lang].pending}</span>` : `<span class="metric-value">${fmt(value)} <small>tok/s</small></span>`;
  const formatQuality = model => model.metrics.quality === null || model.metrics.quality === undefined
    ? `<span class="model-role">${copy[state.lang].pending}</span>`
    : `<span class="metric-value">${fmt(model.metrics.quality * 100, 0)}%</span><span class="metric-detail">${model.metrics.passes || ''}</span>`;
  const formatContext = value => {
    if (value === null || value === undefined) return `<span class="model-role">${copy[state.lang].pending}</span>`;
    const k = value / 1024;
    return `<span class="metric-value">${Number.isInteger(k) ? k : fmt(k)}K</span><span class="metric-detail">tokens</span>`;
  };
  const modelMap = () => new Map(state.data.models.map(model => [model.id, model]));

  function statusLabel(status) {
    const label = copy[state.lang].status[status] || status;
    return `<span class="status status-${status}">${label}</span>`;
  }

  function updateUrl() {
    const params = new URLSearchParams(location.search);
    params.set('view', state.view);
    params.set('rank', state.rank);
    if (state.query) params.set('q', state.query); else params.delete('q');
    if (state.family !== 'all') params.set('family', state.family); else params.delete('family');
    if (state.status !== 'all') params.set('status', state.status); else params.delete('status');
    history.replaceState({}, '', `${location.pathname}?${params.toString()}${location.hash}`);
  }

  function metric(model, key, suffix = '') {
    const value = model.metrics[key];
    return value === null || value === undefined ? `<span class="model-role">${copy[state.lang].pending}</span>` : `<span class="metric-value">${fmt(value)}${suffix}</span>`;
  }

  function showView(view, push = true) {
    const safe = ['overview','rankings','evidence','artifacts'].includes(view) ? view : 'overview';
    state.view = safe;
    document.body.dataset.view = safe;
    $$('.view-tab').forEach(button => button.setAttribute('aria-selected', String(button.dataset.view === safe)));
    $$('.view-panel').forEach(panel => { panel.hidden = panel.dataset.view !== safe; });
    if (push) updateUrl();
    window.scrollTo({ top: 0, behavior: 'auto' });
  }

  function renderOverview() {
    const s = state.data.summary;
    const c = copy[state.lang];
    $('#updated-date').textContent = state.data.updated;
    $('#metric-models').textContent = s.models;
    $('#metric-verified').textContent = s.verified_models;
    $('#metric-runs').textContent = s.bench_runs;
    $('#metric-artifacts').textContent = s.visual_artifacts;
    const intents = state.lang === 'es' ? intentsEs : intentsEn;
    $('#intent-grid').innerHTML = intents.map(([n,title,model,body]) => `<article class="intent-card"><span class="number">${n}</span><h3>${title}</h3><p>${body}</p><code class="model-name" data-recipe-id="${model}" tabindex="0" role="button" aria-haspopup="dialog" aria-label="${c.openModel}: ${model}">${model}</code></article>`).join('');
    const map = modelMap();
    $('#overview-ranking').innerHTML = state.data.rankings.quality.slice(0, 5).map((id, index) => {
      const m = map.get(id); return `<tr><td data-label="${c.cols.rank}">${index + 1}</td><td data-label="${c.cols.model}"><span class="model-name" data-recipe-id="${m.id}" tabindex="0" role="button" aria-haspopup="dialog" aria-label="${c.openModel}: ${m.id}">${m.id}</span><span class="model-role">${m.role}</span></td><td data-label="${c.cols.quality}">${metric(m,'quality')}</td><td data-label="${c.cols.decode}">${metric(m,'decode_tps','')}</td><td data-label="${c.cols.status}">${statusLabel(m.status)}</td></tr>`;
    }).join('');
    $('#hardware-line').textContent = `${state.data.hardware.memory} · ${state.data.hardware.gpu} · ${state.data.hardware.backend}`;
  }

  function rankedModels() {
    const order = state.data.rankings[state.rank] || [];
    const position = new Map(order.map((id, index) => [id, index]));
    const key = metricKeyByRank[state.rank];
    const direction = -1;
    return state.data.models.filter(model => {
      const haystack = `${model.id} ${model.family} ${model.quant} ${model.role}`.toLowerCase();
      return (!state.query || haystack.includes(state.query)) && (state.family === 'all' || model.family === state.family) && (state.status === 'all' || model.status === state.status);
    }).sort((a,b) => {
      const aValue = a.metrics[key]; const bValue = b.metrics[key];
      const aMissing = aValue === null || aValue === undefined;
      const bMissing = bValue === null || bValue === undefined;
      if (aMissing !== bMissing) return aMissing ? 1 : -1;
      if (!aMissing && aValue !== bValue) return direction * (aValue - bValue);
      return (position.get(a.id) ?? 9999) - (position.get(b.id) ?? 9999);
    });
  }

  function renderRankings() {
    document.body.dataset.rank = state.rank;
    $$('button[data-rank]').forEach(button => button.setAttribute('aria-pressed', String(button.dataset.rank === state.rank)));
    const models = rankedModels();
    const c = copy[state.lang];
    $('#result-count').textContent = c.result(models.length);
    $('#rank-explainer').textContent = c.explainers[state.rank];
    $('#ranking-table-body').innerHTML = models.map((m,index) => `<tr><td data-label="${c.cols.rank}">${index + 1}</td><td data-label="${c.cols.modelRole}"><span class="model-name" data-recipe-id="${m.id}" tabindex="0" role="button" aria-haspopup="dialog" aria-label="${c.openModel}: ${m.id}">${m.id}</span><span class="model-role">${m.family} · ${m.quant} · ${m.role_i18n?.[state.lang] || m.role}</span></td><td data-label="${c.cols.quality}">${formatQuality(m)}</td><td data-label="${c.cols.decode}">${formatRate(m.metrics.decode_tps)}</td><td data-label="${c.cols.prefill}">${formatRate(m.metrics.prefill_tps)}</td><td data-label="${c.cols.context}">${formatContext(m.metrics.context_tokens)}</td><td data-label="${c.cols.status}">${statusLabel(m.status)}</td></tr>`).join('') || `<tr><td colspan="7">${c.empty}</td></tr>`;
  }

  function renderEvidence() {
    $('#evidence-list').innerHTML = [...state.data.evidence].sort((a,b) => b.date.localeCompare(a.date)).map(item => {
      const t = localized(item);
      return `<a class="evidence-item" href="${t.href}"><span class="evidence-date">${t.date}</span><span class="evidence-kind">${t.kind}</span><span class="evidence-copy"><strong>${t.title}</strong><span>${t.summary}</span></span><span class="evidence-arrow" aria-hidden="true">↗</span></a>`;
    }).join('');
  }

  function renderArtifacts() {
    $('#artifact-grid').innerHTML = state.data.artifacts.map(item => {
      const t = localized(item);
      return `<a class="artifact-card" href="${t.href}"><div><span class="artifact-type">${t.kind.toUpperCase()} · ${t.date}</span><h3>${t.title}</h3><p>${t.summary}</p></div><span class="open">${copy[state.lang].openEvidence}</span></a>`;
    }).join('');
  }

  function fillFilters() {
    const families = [...new Set(state.data.models.map(model => model.family))].sort();
    const c = copy[state.lang];
    const familySelect = $('#family-filter');
    const currentFamily = state.family;
    familySelect.innerHTML = `<option value="all">${c.familyAll}</option>` + families.map(family => `<option value="${family}">${family}</option>`).join('');
    familySelect.value = families.includes(currentFamily) ? currentFamily : 'all';
    state.family = familySelect.value;
    const statusSelect = $('#status-filter');
    const statusKeys = ['all','certified','candidate','benchmarking','utility','failed'];
    const currentStatus = state.status;
    statusSelect.innerHTML = statusKeys.map(key => `<option value="${key}">${key === 'all' ? c.statusAll : c.status[key]}</option>`).join('');
    statusSelect.value = statusKeys.includes(currentStatus) ? currentStatus : 'all';
    state.status = statusSelect.value;
  }

  function applyStaticI18n() {
    const lang = state.lang;
    $$('[data-en]').forEach(el => {
      if (el.dataset.es === undefined) el.dataset.es = el.innerHTML;
      el.innerHTML = lang === 'en' ? el.dataset.en : el.dataset.es;
    });
    $$('[data-en-placeholder]').forEach(el => {
      if (el.dataset.esPlaceholder === undefined) el.dataset.esPlaceholder = el.placeholder;
      el.placeholder = lang === 'en' ? el.dataset.enPlaceholder : el.dataset.esPlaceholder;
    });
    $$('[data-en-aria-label]').forEach(el => {
      if (el.dataset.esAriaLabel === undefined) el.dataset.esAriaLabel = el.getAttribute('aria-label') || '';
      el.setAttribute('aria-label', lang === 'en' ? el.dataset.enAriaLabel : el.dataset.esAriaLabel);
    });
    const meta = $('meta[data-en-content]');
    if (meta) {
      if (meta.dataset.esContent === undefined) meta.dataset.esContent = meta.content;
      meta.content = lang === 'en' ? meta.dataset.enContent : meta.dataset.esContent;
    }
  }

  function applyLanguage() {
    const lang = state.lang;
    document.documentElement.lang = lang;
    applyStaticI18n();
    const c = copy[lang];
    $$('.view-tab').forEach((button,index) => { button.textContent = c.tabs[index]; });
    const toggle = $('#lang-toggle');
    toggle.textContent = lang === 'es' ? 'EN' : 'ES';
    toggle.setAttribute('aria-label', lang === 'es' ? 'Cambiar idioma' : 'Change language');
    renderOverview();
    fillFilters();
    renderRankings();
    renderEvidence();
    renderArtifacts();
    updateUrl();
  }

  function setLanguage(lang) {
    if (lang !== 'es' && lang !== 'en') return;
    state.lang = lang;
    LANG_KEYS.forEach(key => localStorage.setItem(key, lang));
    applyLanguage();
  }
  window.setLanguage = setLanguage;
  document.addEventListener('fjson:langchange', event => setLanguage(event.detail && event.detail.lang));

  const compactHeroQuery = window.matchMedia('(max-width:768px)');
  let compactHero = null;
  function syncHeroDisclosure() {
    const next = compactHeroQuery.matches;
    if (next === compactHero) return;
    compactHero = next;
    $$('.hero-more, .verdict-more').forEach(node => { node.open = !next; });
  }
  syncHeroDisclosure();
  if (compactHeroQuery.addEventListener) compactHeroQuery.addEventListener('change', syncHeroDisclosure);

  function openRecipeDialog(id, trigger) {
    const dialog = $('#recipe-dialog');
    if (!dialog) return;
    recipeReturnFocus = trigger || (document.activeElement && document.activeElement.closest('[data-recipe-id]')) || document.activeElement;
    const aliases = state.recipes && state.recipes.aliases ? state.recipes.aliases : {};
    const resolvedId = aliases[id] || id;
    const detailModel = modelMap().get(id) || modelMap().get(resolvedId);
    $('#recipe-role-block').hidden = !detailModel;
    $('#recipe-dialog-role').textContent = detailModel ? `${detailModel.family} · ${detailModel.quant} · ${detailModel.role_i18n?.[state.lang] || detailModel.role}` : '';
    const rawRecipe = state.recipes && state.recipes.recipes ? state.recipes.recipes[resolvedId] : null;
    const recipe = rawRecipe ? { ...rawRecipe } : null;
    const localized = rawRecipe && (rawRecipe.i18n || {})[state.lang];
    if (localized) {
      ['title', 'source', 'notes', 'requirements', 'fork_note', 'runtime'].forEach(key => {
        if (typeof localized[key] === 'string') recipe[key] = localized[key];
      });
    }
    const sourceLink = $('#recipe-dialog-source-link');
    sourceLink.hidden = !(recipe && /^https:\/\//.test(recipe.source_url || ''));
    if (!sourceLink.hidden) sourceLink.href = recipe.source_url;
    else sourceLink.removeAttribute('href');
    const assets = recipe && Array.isArray(recipe.assets) ? recipe.assets : [];
    $('#recipe-assets-block').hidden = assets.length === 0;
    $('#recipe-assets-block').open = false;
    $('#recipe-dialog-assets').textContent = assets.map(asset => `${asset.basename}\nSHA-256: ${asset.sha256}\n${asset.source_url || ''}`).join('\n\n');
    $('#recipe-dialog-requirements').hidden = !recipe;
    $('#recipe-dialog-requirements').textContent = recipe ? (recipe.requirements || copy[state.lang].recipeRequirements) : '';
    if (!recipe) {
      const map = modelMap();
      const model = map.get(id);
      $('#recipe-dialog-title').textContent = model ? model.id : id;
      $('#recipe-dialog-source').textContent = copy[state.lang].recipeMissing;
      $('#recipe-dialog-file').textContent = model ? model.quant || '—' : '—';
      $('#recipe-dialog-command').textContent = '';
      $('#recipe-dialog-upstream').textContent = '';
      $('#recipe-dialog-notes').textContent = '';
      $('#recipe-dialog-mmproj-cell').hidden = true;
      $('#recipe-dialog-draft-cell').hidden = true;
      $('#recipe-upstream-block').hidden = true;
      $('#recipe-fork-note-block').hidden = true;
    } else {
      $('#recipe-dialog-title').textContent = recipe.title || id;
      $('#recipe-dialog-source').textContent = `${copy[state.lang].source}: ${recipe.source || '—'}${recipe.runtime ? ' · Runtime: ' + recipe.runtime : ''}`;
      $('#recipe-dialog-file').textContent = recipe.model_file || '—';
      $('#recipe-dialog-command').textContent = recipe.command || '—';
      $('#recipe-dialog-notes').textContent = recipe.notes || '—';
      const hasMmproj = !!recipe.mmproj;
      $('#recipe-dialog-mmproj-cell').hidden = !hasMmproj;
      $('#recipe-dialog-mmproj').textContent = hasMmproj ? recipe.mmproj : '';
      const hasDraft = !!recipe.draft_model;
      $('#recipe-dialog-draft-cell').hidden = !hasDraft;
      $('#recipe-dialog-draft').textContent = hasDraft ? recipe.draft_model : '';
      const hasUpstream = !!recipe.upstream_equivalent;
      $('#recipe-upstream-block').hidden = !hasUpstream;
      $('#recipe-dialog-upstream').textContent = hasUpstream ? recipe.upstream_equivalent : '';
      const hasFork = !!recipe.fork_note;
      $('#recipe-fork-note-block').hidden = !hasFork;
      $('#recipe-dialog-fork-note').textContent = hasFork ? recipe.fork_note : '';
    }
    if (typeof dialog.showModal === 'function') dialog.showModal();
    else dialog.setAttribute('open', '');
  }

  function closeRecipeDialog() {
    const dialog = $('#recipe-dialog');
    if (!dialog) return;
    if (dialog.open) dialog.close('cancel');
  }

  function bindRecipeTriggers() {
    document.addEventListener('click', event => {
      const target = event.target.closest('[data-recipe-id]');
      if (!target) return;
      event.preventDefault();
      openRecipeDialog(target.dataset.recipeId, target);
    });
    document.addEventListener('keydown', event => {
      if (event.key !== 'Enter' && event.key !== ' ') return;
      const target = event.target.closest('[data-recipe-id]');
      if (!target) return;
      event.preventDefault();
      openRecipeDialog(target.dataset.recipeId, target);
    });
    const dialog = $('#recipe-dialog');
    if (dialog) {
      dialog.addEventListener('close', () => {
        if (recipeReturnFocus && recipeReturnFocus.isConnected) recipeReturnFocus.focus({ preventScroll: true });
        recipeReturnFocus = null;
      });
    }
    $$('.recipe-copy').forEach(button => {
      button.addEventListener('click', async () => {
        const codeEl = document.getElementById(button.dataset.target);
        if (!codeEl) return;
        const text = codeEl.textContent || '';
        let copied = false;
        if (navigator.clipboard && window.isSecureContext) {
          try {
            await navigator.clipboard.writeText(text);
            copied = true;
          } catch (err) {}
        }
        if (!copied) {
          const ta = document.createElement('textarea');
          ta.value = text;
          ta.setAttribute('readonly', '');
          ta.style.position = 'fixed';
          ta.style.top = '0';
          ta.style.left = '0';
          ta.style.opacity = '0';
          // A modal makes the rest of the document inert. Keep the selection
          // inside its top layer so copy cannot report success with stale bytes.
          (button.closest('dialog') || document.body).appendChild(ta);
          ta.focus();
          ta.select();
          try { copied = document.execCommand('copy'); } catch (err) {}
          ta.remove();
          button.focus({ preventScroll: true });
        }
        const original = button.dataset.originalLabel || button.textContent;
        button.dataset.originalLabel = original;
        button.textContent = copied ? '✓' : '×';
        button.classList.toggle('copied', copied);
        setTimeout(() => { button.textContent = original; button.classList.remove('copied'); }, 1400);
      });
    });
  }

  function bind() {
    $$('.view-tab').forEach(button => button.addEventListener('click', () => showView(button.dataset.view)));
    $$('[data-go]').forEach(button => button.addEventListener('click', () => showView(button.dataset.go)));
    $('#model-search').addEventListener('input', event => { state.query = event.target.value.trim().toLowerCase(); renderRankings(); updateUrl(); });
    $('#family-filter').addEventListener('change', event => { state.family = event.target.value; renderRankings(); updateUrl(); });
    $('#status-filter').addEventListener('change', event => { state.status = event.target.value; renderRankings(); updateUrl(); });
    $$('button[data-rank]').forEach(button => button.addEventListener('click', () => { state.rank = button.dataset.rank; renderRankings(); updateUrl(); }));
    $('#lang-toggle').addEventListener('click', () => setLanguage(state.lang === 'es' ? 'en' : 'es'));
    $('#theme-toggle').addEventListener('click', () => { const next = document.body.dataset.theme === 'light' ? 'dark' : 'light'; document.body.dataset.theme = next; localStorage.setItem('fjson-gallery-v2-theme', next); });
    bindRecipeTriggers();
  }

  async function boot() {
    document.body.classList.add('is-loading');
    const [dataResp, recipesResp] = await Promise.all([
      fetch('data/gallery-v2.json'),
      fetch('data/model-recipes-v1.json')
    ]);
    if (!dataResp.ok) throw new Error(`Gallery data failed: ${dataResp.status}`);
    state.data = await dataResp.json();
    if (recipesResp.ok) {
      try { state.recipes = await recipesResp.json(); } catch (err) { state.recipes = null; }
    }
    const params = new URLSearchParams(location.search);
    const requestedRank = params.get('rank');
    if (['quality','decode','prefill','context'].includes(requestedRank)) state.rank = requestedRank;
    state.query = (params.get('q') || '').toLowerCase();
    state.family = params.get('family') || 'all';
    state.status = params.get('status') || 'all';
    fillFilters(); renderOverview(); renderRankings(); renderEvidence(); renderArtifacts(); bind(); applyLanguage();
    $('#model-search').value = state.query;
    $('#family-filter').value = state.family;
    $('#status-filter').value = state.status;
    document.body.dataset.theme = localStorage.getItem('fjson-gallery-v2-theme') || 'dark';
    showView(params.get('view') || 'overview', false);
    document.body.classList.remove('is-loading');
  }

  boot().catch(error => { document.body.classList.remove('is-loading'); console.error(error); $('#main').insertAdjacentHTML('afterbegin', `<p role="alert">${copy[state.lang].error}</p>`); });
})();
