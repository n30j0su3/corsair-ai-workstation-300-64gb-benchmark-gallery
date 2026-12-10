(function(){
  'use strict';
  // ═══════════════════════════════════════════════════════════
  // FJSON GALLERY — UNIFIED NAVIGATION BAR
  // Contains: brand, page links, EN/ES toggle, Theme toggle
  // Also applies the shared bilingual shell (labels, footer
  // phrases, table headers and mobile card rows) to report SPAs.
  // ═══════════════════════════════════════════════════════════

  if(document.getElementById('fjson-transversal-nav')) return;

  // Detect relative depth
  var path = window.location.pathname;
  var isGHPages = window.location.hostname.indexOf('github.io') !== -1;
  var cleanPath = path.replace(/\/+$/,'').replace(/index\.html?$/,'');
  var segments = cleanPath.split('/').filter(Boolean);
  if(isGHPages && segments.length > 0) segments.shift();
  var depth = segments.length;
  var prefix = depth === 0 ? './' : '../'.repeat(depth);

  // Nav items
  var navItems = [
    { href: prefix + 'index.html',                                  icon: '🏠', labelEn: 'Gallery',       labelEs: 'Galería',      id: 'home' },
    { href: prefix + 'flash-next-expert-cache-20260912/index.html', icon: '◈', labelEn: 'Flash-Next',    labelEs: 'Flash-Next',   id: 'flash-next' },
    { href: prefix + 'qwen4-inkling-wave-20261205/index.html',      icon: '◐', labelEn: 'Qwen4+Inkling', labelEs: 'Qwen4+Inkling', id: 'qwen4-inkling' },
    { href: prefix + 'qwen4-35b-a3b-real-work-20261209/index.html', icon: '◑', labelEn: 'Qwen4 Real Work', labelEs: 'Qwen4 Trabajo Real', id: 'qwen4-real-work' },
    { href: prefix + 'qwen4-native-context-20261210/index.html', icon: '◒', labelEn: 'Native Context', labelEs: 'Contexto nativo', shortLabel: 'Ctx', id: 'qwen4-native-context' },
    { href: prefix + 'best-real-bench/index.html',                  icon: '🚀', labelEn: 'Best-Real',     labelEs: 'Best-Real',    id: 'best-real' },
    { href: prefix + 'context-ladder-20260710/index.html',          icon: '🧭', labelEn: '120K Ladder',   labelEs: 'Ladder 120K',  id: 'context-ladder' },
    { href: prefix + 'dflash-bench/index.html',                     icon: '⚡', labelEn: 'DFlash',        labelEs: 'DFlash',       id: 'dflash' },
    { href: prefix + 'visual-3d-bench/index.html',                  icon: '🎮', labelEn: 'Visual 3D',     labelEs: 'Visual 3D',    id: 'visual-3d' },
  ];

  // Detect active page
  var activeId = 'home';
  navItems.forEach(function(item){
    if(item.id === 'home') return;
    var itemDir = item.href.replace(prefix,'').replace('index.html','');
    if(path.indexOf(itemDir) !== -1) activeId = item.id;
  });
  if(depth === 0) activeId = 'home';

  var isMainPage = depth === 0;
  var existingLangBar = document.querySelector('.control-bar');

  // ── Build unified nav ──
  var navHTML = '<nav id="fjson-transversal-nav" class="fjson-tnav">' +
    '<div class="fjson-tnav-inner">' +
      '<div class="fjson-tnav-brand">' +
        '<a href="' + prefix + 'index.html">' +
          '<span class="fjson-tnav-logo">FJ</span> <span class="fjson-tnav-title">FREAKINGJSON · MINIV</span>' +
        '</a>' +
      '</div>' +
      '<button type="button" class="fjson-tnav-menu-btn" id="fjson-nav-menu-btn" aria-expanded="false" aria-controls="fjson-tnav-menu">' +
        '<span class="fjson-tnav-burger" aria-hidden="true">☰</span>' +
        '<span class="fjson-tnav-menu-label" data-label-en="Pages" data-label-es="Páginas">Páginas</span>' +
      '</button>' +
      '<div class="fjson-tnav-links" id="fjson-tnav-menu">';

  navItems.forEach(function(item){
    var isActive = item.id === activeId;
    navHTML += '<a href="' + item.href + '" class="fjson-tnav-link' + (isActive ? ' fjson-tnav-active' : '') + '"' + (isActive ? ' aria-current="page"' : '') + ' data-label-en="' + item.labelEn + '" data-label-es="' + item.labelEs + '"' + (item.shortLabel ? ' data-short-label="' + item.shortLabel + '"' : '') + '>' +
      '<span class="fjson-tnav-icon">' + item.icon + '</span>' +
      '<span class="fjson-tnav-label" data-label-en="' + item.labelEn + '" data-label-es="' + item.labelEs + '">' + item.labelEs + '</span>' +
      '</a>';
  });

  navHTML += '</div>' +
    '<div class="fjson-tnav-controls">' +
      '<div class="fjson-tnav-lang">' +
        '<button type="button" class="fjson-tnav-btn" id="fjson-nav-en" aria-pressed="true">EN</button>' +
        '<button type="button" class="fjson-tnav-btn" id="fjson-nav-es" aria-pressed="false">ES</button>' +
      '</div>' +
      '<button type="button" class="fjson-tnav-btn fjson-tnav-theme" id="fjson-nav-theme" aria-pressed="false" data-label-en="Toggle theme" data-label-es="Cambiar tema" aria-label="Cambiar tema"><span class="fjson-tnav-theme-icon">🌙</span></button>' +
    '</div>';

  navHTML += '</div></nav>';

  // ── Styles ──
  var styleHTML = '<style id="fjson-tnav-style">' +
    '.fjson-tnav-menu-btn{display:none}' +
    '.fjson-table-hint{display:none}' +
    '#fjson-transversal-nav.fjson-tnav{' +
      'position:sticky;top:0;z-index:9999;' +
      'background:rgba(1,4,3,.94);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);' +
      'border-bottom:1px solid rgba(6,182,212,.22);' +
      'box-shadow:0 4px 30px rgba(0,0,0,.4);' +
      'font-family:"JetBrains Mono","SF Mono",ui-monospace,monospace;' +
    '}' +
    '.fjson-tnav-inner{' +
      'display:flex;align-items:center;justify-content:space-between;gap:10px;' +
      'max-width:1180px;margin:0 auto;padding:7px 16px;min-height:46px;' +
    '}' +
    '.fjson-tnav-brand a{' +
      'display:flex;align-items:center;gap:7px;text-decoration:none;' +
      'font-size:.65rem;font-weight:700;letter-spacing:1.5px;color:#06b6d4;white-space:nowrap;' +
    '}' +
    '.fjson-tnav-logo{font-size:1.15em;color:#40E0D0;}' +
    '.fjson-tnav-title{color:#c8d0e0;}' +
    '.fjson-tnav-brand a:hover .fjson-tnav-title{color:#06b6d4;}' +
    '.fjson-tnav-links{' +
      'display:flex;align-items:center;gap:3px;flex-wrap:wrap;' +
    '}' +
    '.fjson-tnav-link{' +
      'display:flex;align-items:center;gap:4px;' +
      'padding:5px 9px;border-radius:999px;text-decoration:none;' +
      'font-size:.58rem;font-weight:600;letter-spacing:.5px;' +
      'color:#b0b8c8;background:transparent;' +
      'border:1px solid transparent;transition:all .2s ease;white-space:nowrap;' +
    '}' +
    '.fjson-tnav-link:hover{' +
      'color:#06b6d4;background:rgba(6,182,212,.08);border-color:rgba(6,182,212,.2);' +
    '}' +
    '.fjson-tnav-link.fjson-tnav-active{' +
      'color:#06b6d4;background:rgba(6,182,212,.14);border-color:rgba(6,182,212,.3);' +
    '}' +
    '.fjson-tnav-icon{font-size:.95em;}' +
    '.fjson-tnav-controls{display:flex;align-items:center;gap:6px;}' +
    '.fjson-tnav-lang{display:flex;gap:2px;}' +
    '.fjson-tnav-btn{' +
      'background:rgba(6,182,212,.06);border:1px solid rgba(6,182,212,.2);color:#b0b8c8;' +
      'border-radius:999px;padding:5px 9px;font-family:inherit;font-size:.58rem;font-weight:600;' +
      'letter-spacing:.5px;cursor:pointer;transition:all .2s ease;min-width:34px;' +
    '}' +
    '.fjson-tnav-btn:hover{color:#06b6d4;border-color:rgba(6,182,212,.4);}' +
    '.fjson-tnav-btn.active{color:#06b6d4;background:rgba(6,182,212,.18);border-color:rgba(6,182,212,.4);}' +
    '.fjson-tnav-theme{font-size:.75rem;padding:5px 7px;}' +
    'body.fjson-light{background:#f6fbff !important;color:#102033;}' +
    'body.fjson-light *{border-color:rgba(6,116,144,.15) !important;}' +
    'body.fjson-light .fjson-tnav{background:rgba(255,255,255,.92) !important;border-color:rgba(6,116,144,.15) !important;}' +
    'body.fjson-light .fjson-tnav-btn{color:#475569;background:rgba(6,116,144,.08);border-color:rgba(6,116,144,.15);}' +
    'body.fjson-light .fjson-tnav-btn.active{color:#06b6d4;background:rgba(6,116,144,.12);}' +
    'body.fjson-light .fjson-tnav-link{color:#475569;}' +
    'body.fjson-light .fjson-tnav-title{color:#102033;}' +
    '@media(max-width:1023px){' +
      'body.fjson-tnav-page{padding-top:0;}' +
      '#fjson-transversal-nav{width:100vw;margin-inline:calc((100% - 100vw)/2);}' +
      '#fjson-transversal-nav,#fjson-transversal-nav *{box-sizing:border-box;}' +
      '.fjson-tnav-inner{padding:6px 10px;gap:6px;min-height:56px;flex-wrap:nowrap;}' +
      '.fjson-tnav-title{display:none;}' +
      '.fjson-tnav-brand a{min-width:44px;min-height:44px;justify-content:center;font-size:.8rem;}' +
      '.fjson-tnav-menu-btn{display:inline-flex;align-items:center;justify-content:center;gap:5px;min-width:44px;min-height:44px;flex-shrink:0;margin-left:auto;padding:0 9px;border-radius:999px;background:rgba(6,182,212,.08);border:1px solid rgba(6,182,212,.28);color:#c8d0e0;font:600 12px/1 ui-monospace,SFMono-Regular,monospace;letter-spacing:.04em;cursor:pointer;}' +
      '.fjson-tnav-menu-btn:hover,.fjson-tnav-menu-btn[aria-expanded="true"]{color:#06b6d4;border-color:rgba(6,182,212,.5);background:rgba(6,182,212,.16);}' +
      '.fjson-tnav-burger{font-size:.95rem;line-height:1;}' +
      '.fjson-tnav-links{display:none;position:absolute;top:100%;left:0;right:0;flex-direction:column;align-items:stretch;flex-wrap:nowrap;gap:2px;padding:8px 10px 12px;background:rgba(1,4,3,.98);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);border-bottom:1px solid rgba(6,182,212,.22);box-shadow:0 16px 30px rgba(0,0,0,.45);max-height:calc(100vh - var(--fjson-tnav-h,56px));overflow-y:auto;}' +
      '.fjson-tnav-links.fjson-open{display:flex;}' +
      '.fjson-tnav-link{width:100%;min-height:48px;justify-content:flex-start;gap:10px;padding:10px 12px;border-radius:8px;font-size:.78rem;letter-spacing:.02em;}' +
      '.fjson-tnav-label{display:inline;}' +
      '.fjson-tnav-icon{width:1.35em;text-align:center;font-size:1rem;}' +
      '.fjson-tnav-controls{gap:4px;}' +
      '.fjson-tnav-lang{gap:0;}' +
      '.fjson-tnav-btn{font-size:.62rem;padding:0;min-width:44px;min-height:44px;}' +
      '.fjson-tnav-theme{font-size:.9rem;padding:0;}' +
      'body.fjson-light .fjson-tnav-links{background:rgba(255,255,255,.98);border-color:rgba(6,116,144,.15);}' +
      'body.fjson-light .fjson-tnav-menu-btn{color:#475569;background:rgba(6,116,144,.08);border-color:rgba(6,116,144,.15);}' +
      'body.fjson-light caption{color:#475569;background:#f6fbff;}' +
      'body.fjson-light .fjson-table-hint{color:#475569;}' +
      'html{scroll-padding-top:calc(var(--fjson-tnav-h,56px) + 10px);}' +
      'body.fjson-tnav-page [id]{scroll-margin-top:calc(var(--fjson-tnav-h,56px) + 10px);}' +
      'body.fjson-tnav-page :is(header a,.top a,.pill,.button,.skip,.skip-link){display:inline-flex;align-items:center;}' +
      'body.fjson-tnav-page :is(header a,.top a,.pill,.button,.skip,.skip-link,summary,button:not(.fjson-tnav-btn)){min-height:44px;}' +
      '.fjson-table-scroll{overflow-x:auto;overscroll-behavior-x:contain;-webkit-overflow-scrolling:touch;scrollbar-width:thin;}' +
      '.fjson-table-scroll:focus-visible{outline:2px solid #06b6d4;outline-offset:2px;}' +
      '.fjson-table-hint:not([hidden]){display:flex;justify-content:flex-end;gap:6px;margin:2px 0 5px;font:700 10px/1.3 ui-monospace,SFMono-Regular,monospace;letter-spacing:.08em;text-transform:uppercase;color:#7dd3fc;}' +
      '.fjson-table-hint[hidden]{display:none!important;}' +
      'html[lang="en"] .fjson-hint-es{display:none;}' +
      'html:not([lang="en"]) .fjson-hint-en{display:none;}' +
      'body.fjson-tnav-page table caption{position:sticky;left:0;text-align:left;white-space:normal;max-width:calc(100vw - 32px);}' +
      'body.fjson-tnav-page pre{white-space:pre-wrap!important;overflow-wrap:anywhere;word-break:break-word;max-width:100%;}' +
      'body.fjson-tnav-page pre code{white-space:inherit;}' +
      'body.fjson-tnav-page img,body.fjson-tnav-page svg,body.fjson-tnav-page canvas,body.fjson-tnav-page video{max-width:100%!important;height:auto!important;}' +
      'body.fjson-tnav-page figure{max-width:100%;}' +
      'body.fjson-tnav-page h1,body.fjson-tnav-page h2,body.fjson-tnav-page h3{overflow-wrap:break-word;word-break:normal;hyphens:auto;}' +
    '}' +
    '@media(max-width:620px){' +
      'table.fjson-card-table{min-width:0!important;width:100%!important;display:block;}' +
      'table.fjson-card-table thead{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;}' +
      'body.fjson-tnav-page table.fjson-card-table>caption{display:block;width:100%;max-width:none;}' +
      'table.fjson-card-table tbody{display:block;width:100%!important;}' +
      'table.fjson-card-table tr{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px 12px;border:1px solid rgba(6,182,212,.16)!important;border-radius:8px;margin:0 0 10px;padding:10px 12px;background:rgba(255,255,255,.02);}' +
      'table.fjson-card-table td,table.fjson-card-table tbody th{display:block;width:auto!important;min-width:0;border:0!important;padding:0!important;white-space:normal!important;text-align:left;overflow-wrap:anywhere;font-size:13px;line-height:1.4;}' +
      'table.fjson-card-table td::before{display:block;content:attr(data-label);margin-bottom:2px;color:#91a0a7;font:700 11px/1.35 ui-monospace,SFMono-Regular,monospace;letter-spacing:.08em;text-transform:uppercase;}' +
      'table.fjson-card-table td:first-child,table.fjson-card-table tbody th:first-child{grid-column:1/-1;border-bottom:1px solid rgba(6,182,212,.14)!important;padding-bottom:7px!important;font-size:14px;font-weight:600;}' +
      'table.fjson-card-table td[colspan]{grid-column:1/-1;}' +
      'table.fjson-kv-table{display:table!important;width:100%!important;min-width:0!important;table-layout:auto;}' +
      'table.fjson-kv-table thead{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;}' +
      'table.fjson-kv-table tbody{display:table-row-group!important;width:auto!important;}' +
      'table.fjson-kv-table tr{display:table-row!important;}' +
      'table.fjson-kv-table td,table.fjson-kv-table tbody th{display:table-cell!important;width:auto!important;padding:7px 8px!important;border:0!important;border-bottom:1px solid rgba(255,255,255,.07)!important;white-space:normal!important;overflow-wrap:anywhere;font-size:12.5px;line-height:1.45;vertical-align:top;}' +
      'table.fjson-kv-table thead th:first-child,table.fjson-kv-table td:first-child,table.fjson-kv-table tbody th{width:38%!important;font-size:11px!important;font-weight:700;letter-spacing:.05em;text-transform:uppercase;color:#91a0a7;}' +
      'table.fjson-kv-table thead th:last-child{width:62%!important;}' +
      'table.fjson-kv-table td:nth-child(2){font-size:13px!important;}' +
    '}' +
    '</style>';

  var head = document.head || document.getElementsByTagName('head')[0];
  var body = document.body || document.getElementsByTagName('body')[0];
  if(body) body.classList.add('fjson-tnav-page');
  if(head && !document.querySelector('link[rel~="icon"]')){
    // Pinned pages cannot be edited; a data: icon stops the favicon 404 without
    // requesting a file the report never shipped.
    head.insertAdjacentHTML('beforeend', '<link rel="icon" href="data:,">');
  }
  head.insertAdjacentHTML('beforeend', styleHTML);
  body.insertAdjacentHTML('afterbegin', navHTML);

  // ═══════════════════════════════════════════════════════════
  // LANGUAGE + THEME STATE (works across all pages)
  // ═══════════════════════════════════════════════════════════
  var LANG_KEY = 'fjson-gallery-lang';
  var ALT_LANG_KEY = 'fjson-gallery-v2-lang';
  var THEME_KEY = 'fjson-gallery-theme';
  var storedLang = localStorage.getItem(LANG_KEY) || localStorage.getItem(ALT_LANG_KEY);
  var currentLang = storedLang === 'es' || storedLang === 'en' ? storedLang : 'es';
  var currentTheme = localStorage.getItem(THEME_KEY) || 'dark';

  var TABLE_EN = {
    'Campo':'Field', 'Valor':'Value', 'Modelo / lane':'Model / lane', 'Detalle':'Detail',
    'Parámetro':'Parameter', 'Alias':'Alias', 'Modelo':'Model', 'Contexto':'Context', 'Rol':'Role',
    'Medida':'Measure', 'Reloj':'Clock', 'Disparo':'Trigger', 'Crecimiento de swap':'Swap growth',
    'Memoria disponible':'Available memory', 'Exención del operador':'Operator exemption',
    'Guarda':'Guard', 'Corrida':'Run', 'Fase':'Phase', 'Adjudicación':'Adjudication',
    'Pasaje':'Passage', 'Duración':'Duration', 'Primera respuesta':'First response',
    'Solicitudes / turnos':'Requests / turns', 'Compactaciones':'Compactions',
    'Contexto máximo':'Max context', 'Prefill · mediana':'Prefill · median',
    'Decode · mediana (mínima)':'Decode · median (minimum)', 'Swap del host · delta':'Host swap · delta',
    'Swap de la unidad · pico':'Unit swap · peak', 'Memoria disp. mínima':'Min. available memory',
    'PSI · full avg10 máx':'PSI · full avg10 max', 'Sesión':'Session', 'Herramienta':'Tool',
    'Llamadas':'Calls', 'Errores':'Errors', 'Campo del JSON':'JSON field', 'Medido':'Measured',
    'Límite':'Limit', 'Resultado':'Result', 'Lane':'Lane', 'Tiempo':'Time',
    'Tokens generados':'Generated tokens', 'Decode ponderado':'Weighted decode', 'Brazo':'Arm',
    'Observación':'Observation', 'Tarea':'Task', 'Ocultos':'Hidden', 'Públicos':'Public',
    'Rondas':'Rounds', 'Nota':'Note', 'Estrellas':'Stars', 'Reasoning':'Reasoning',
    'Tabla Engram':'Engram table', 'Runtime':'Runtime'
  };
  var CAPTION_EN = {
    'Misma batería, mismo host, runtimes distintos':'Same battery, same host, different runtimes',
    'Hallazgos del barrido':'Sweep findings',
    'Resultados por lane y tarea':'Results by lane and task',
    'Estrellas HUD encendidas en GPU (__stats = flags)':'HUD stars lit on the GPU (__stats = flags)',
    'Lanes disponibles el 2026-11-24':'Available lanes on 2026-11-24',
    'Guardas por fase, adjudicación corrida a corrida':'Guards by phase, adjudication run by run',
    'Tres pasajes del mismo documento · 2026-11-24 · el primero es el cuerpo y los otros dos son sus anexos':'Three passages from the same document · 2026-11-24 · the first is the body and the other two are its annexes',
    'Herramientas llamadas durante la autoría':'Tools called during authoring',
    'Host y unidad, del arranque al cierre de la autoría':'Host and unit, from boot to the end of authoring'
  };
  var PHRASE_PAIRS = [
    ['← Índice de la galería','← Gallery index'],
    ['FreakingJSON · MiniV · evidencia pública','FreakingJSON · MiniV · public evidence'],
    ['No cloud inference · no synthetic ranking · missing gates remain pending.','No cloud inference · no synthetic ranking · missing gates remain pending.'],
    ['Volver a la galería','Back to the gallery'],
    ['FreakingJSON · Evidencia local, claims gobernados','FreakingJSON · Local evidence, governed claims'],
    ['✦ EL CONOCIMIENTO REAL TRASCIENDE AL PÚBLICO ✦','✦ TRUE KNOWLEDGE TRANSCENDS TO THE PUBLIC ✦'],
    ['Documento escrito por qwen38-flash-next-fast mediante pi-dev','Document written by qwen38-flash-next-fast via pi-dev'],
    ['Cargando evidencia medida…','Loading measured evidence…'],
    ['Esta página renderiza su evidencia desde data.json; activa JavaScript para verla.','This page renders its evidence from data.json; enable JavaScript to view it.'],
    ['Expandir todo','Expand all'],
    ['Contraer todo','Collapse all'],
    ['MEDIDO 2026-09-12','MEASURED 2026-09-12']
  ];
  var PHRASES = { en: {}, es: {} };
  var PAGE_CODE = Object.create(null);
  var PAGE_EN = Object.create(null);
  PHRASE_PAIRS.forEach(function(pair){
    PHRASES.en[pair[0]] = pair[1];
    PHRASES.es[pair[1]] = pair[0];
  });
  function setNavLabels(lang) {
    document.querySelectorAll('.fjson-tnav-link').forEach(function(link){
      var label = lang === 'en' ? link.getAttribute('data-label-en') : link.getAttribute('data-label-es');
      if (label) link.setAttribute('aria-label', label);
      var span = link.querySelector('.fjson-tnav-label');
      var shown = window.innerWidth >= 1024 && link.getAttribute('data-short-label') ? link.getAttribute('data-short-label') : label;
      if (label) link.setAttribute('title', label);
      if (span && shown && span.textContent !== shown) span.textContent = shown;
    });
    var menuLabel = document.querySelector('.fjson-tnav-menu-label');
    if(menuLabel){
      var mLabel = lang === 'en' ? menuLabel.getAttribute('data-label-en') : menuLabel.getAttribute('data-label-es');
      if(mLabel) menuLabel.textContent = mLabel;
    }
    var themeBtn = document.getElementById('fjson-nav-theme');
    if(themeBtn){
      var tLabel = lang === 'en' ? themeBtn.getAttribute('data-label-en') : themeBtn.getAttribute('data-label-es');
      if(tLabel) themeBtn.setAttribute('aria-label', tLabel);
    }
    var enBtn = document.getElementById('fjson-nav-en');
    var esBtn = document.getElementById('fjson-nav-es');
    if(enBtn) enBtn.setAttribute('aria-label', 'English');
    if(esBtn) esBtn.setAttribute('aria-label', 'Español');
  }

  function applyDataI18n(lang) {
    document.querySelectorAll('[data-en]').forEach(function(el){
      if(el.dataset.esI18n === undefined) el.dataset.esI18n = el.innerHTML;
      el.innerHTML = lang === 'en' ? el.getAttribute('data-en') : el.dataset.esI18n;
    });
    document.querySelectorAll('[data-en-placeholder]').forEach(function(el){
      if(el.dataset.esPlaceholder === undefined) el.dataset.esPlaceholder = el.getAttribute('placeholder') || '';
      el.setAttribute('placeholder', lang === 'en' ? el.getAttribute('data-en-placeholder') : el.dataset.esPlaceholder);
    });
  }

  function translatePhrases(lang) {
    var map = PHRASES[lang];
    var walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    var node;
    while((node = walker.nextNode())){
      var parent = node.parentElement;
      if(!parent || ['SCRIPT','STYLE','NOSCRIPT'].indexOf(parent.tagName) !== -1) continue;
      var raw = node.nodeValue;
      var text = raw.trim();
      if(!text) continue;
      var leading = raw.match(/^\s*/)[0];
      var trailing = raw.match(/\s*$/)[0];
      if(lang === 'es' && node.__fjsonEsText !== undefined){
        node.nodeValue = leading + node.__fjsonEsText + trailing;
        delete node.__fjsonEsText;
        continue;
      }
      if(!map[text]) continue;
      if(['CODE','PRE'].indexOf(parent.tagName) !== -1 && !PAGE_CODE[text]) continue;
      if(PAGE_EN[text] !== undefined) node.__fjsonEsText = text;
      node.nodeValue = leading + map[text] + trailing;
    }
  }

  // Per-page dictionaries: registered at runtime, never written into the page.
  var pageKey = segments.length ? segments[segments.length - 1] + '/index.html' : 'index.html';
  var PAGE_DICTIONARIES = {
    'flash-next-execution-20261124/index.html': 'shared/l10n/flash-next-execution-20261124.en.js'
  };

  window.fjsonRegisterPhrases = function(pairs){
    if(!pairs || !pairs.length) return;
    pairs.forEach(function(pair){
      if(!pair || pair.length < 2) return;
      var es = pair[0], en = pair[1];
      if(typeof es !== 'string' || typeof en !== 'string' || !es || !en || es === en) return;
      PHRASES.en[es] = en;
      PAGE_EN[es] = en;
      // Page dictionaries may also translate whole pre/code blocks (comment lines only).
      if(es.indexOf('\n') !== -1 || es.indexOf('#') !== -1){ PAGE_CODE[es] = true; PAGE_CODE[en] = true; }
    });
    translatePhrases(currentLang);
  };

  function loadPageDictionary(){
    var file = PAGE_DICTIONARIES[pageKey];
    if(!file || document.querySelector('script[data-fjson-l10n="' + pageKey + '"]')) return;
    var script = document.createElement('script');
    script.src = prefix + file;
    script.defer = true;
    script.setAttribute('data-fjson-l10n', pageKey);
    (document.head || document.documentElement).appendChild(script);
  }

  function tableRows(table) {
    return Array.prototype.reduce.call(table.tBodies, function(n, tb){ return n + tb.rows.length; }, 0);
  }

  function tableColumns(table, headCells) {
    var columns = headCells.length;
    Array.prototype.forEach.call(table.tBodies, function(tb){
      Array.prototype.forEach.call(tb.rows, function(row){
        if(row.cells.length > columns) columns = row.cells.length;
      });
    });
    return columns;
  }

  function tableHostFor(table) {
    var parent = table.parentElement;
    return parent ? parent.closest('.tablewrap,.table-scroll,.scroll,.fjson-table-scroll') : null;
  }

  function ensureTableHost(table) {
    var host = tableHostFor(table);
    if(!host){
      host = document.createElement('div');
      host.className = 'fjson-table-scroll';
      table.parentNode.insertBefore(host, table);
      host.appendChild(table);
    }
    host.classList.add('fjson-table-scroll');
    if(!host.hasAttribute('tabindex')) host.setAttribute('tabindex', '0');
    if(!host.hasAttribute('role')) host.setAttribute('role', 'region');
    if(!host.hasAttribute('aria-label')){
      var cap = table.querySelector('caption');
      host.setAttribute('aria-label', cap ? cap.textContent.trim() + ' — tabla desplazable' : 'Tabla desplazable / Scrollable table');
    }
    var prev = host.previousElementSibling;
    if(!prev || !prev.classList || !prev.classList.contains('fjson-table-hint')){
      var hint = document.createElement('div');
      hint.className = 'fjson-table-hint';
      hint.hidden = true;
      hint.innerHTML = '<span class="fjson-hint-es">Desliza →</span><span class="fjson-hint-en">Swipe →</span>';
      host.parentNode.insertBefore(hint, host);
    }
    return host;
  }

  function updateScrollHints() {
    document.querySelectorAll('.fjson-table-scroll').forEach(function(host){
      var hint = host.previousElementSibling;
      if(!hint || !hint.classList || !hint.classList.contains('fjson-table-hint')) return;
      var hasOverflow = host.scrollWidth - host.clientWidth > 2;
      hint.hidden = !hasOverflow;
      host.classList.toggle('fjson-has-overflow', hasOverflow);
    });
  }

  function decorateTables(lang) {
    document.querySelectorAll('table').forEach(function(table){
      if(table.closest('[data-no-cards]')) return;
      if(!table.querySelector('th')) return;
      var bodyRows = tableRows(table);
      var headCells = Array.prototype.slice.call(table.querySelectorAll('thead th'));
      var columns = tableColumns(table, headCells);
      // Small multi-column tables become cards on phones; two-column key/value
      // tables stay compact (labelled cards repeated the same label per row);
      // large tables keep their horizontal-scroll host.
      var useCards = bodyRows > 0 && bodyRows <= 16 && columns >= 3;
      var useKV = !useCards && columns === 2;
      table.classList.toggle('fjson-card-table', useCards);
      table.classList.toggle('fjson-kv-table', useKV);
      table.classList.toggle('fjson-wide-table', !useCards && !useKV && columns > 2);
      if(!headCells.length && table.tBodies.length){
        Array.prototype.forEach.call(table.tBodies[0].rows, function(row){
          var rowLabel = '';
          Array.prototype.forEach.call(row.cells, function(cell){
            if(cell.tagName === 'TH'){ rowLabel = cell.textContent.trim(); return; }
            var es = cell.getAttribute('data-label-es') || rowLabel || 'Value';
            cell.setAttribute('data-label-es', es);
            cell.setAttribute('data-label', lang === 'en' ? (TABLE_EN[es] || es) : es);
          });
        });
      } else {
        headCells.forEach(function(th, index){
          var es = th.getAttribute('data-es-text') || th.textContent.trim();
          th.setAttribute('data-es-text', es);
          var en = TABLE_EN[es] || es;
          if(lang === 'en' && en !== es){
            if(th.dataset.enApplied !== '1'){ th.dataset.esHtml = th.innerHTML; th.textContent = en; th.dataset.enApplied = '1'; }
          } else if(th.dataset.enApplied === '1'){
            th.innerHTML = th.dataset.esHtml; delete th.dataset.enApplied;
          }
          Array.prototype.forEach.call(table.tBodies, function(tb){
            Array.prototype.forEach.call(tb.rows, function(row){
              var cell = row.cells[index];
              if(!cell || (cell.tagName !== 'TD' && cell.tagName !== 'TH')) return;
              cell.setAttribute('data-label-es', es);
              cell.setAttribute('data-label', lang === 'en' ? en : es);
            });
          });
        });
      }
      var caption = table.querySelector('caption');
      if(caption){
        var cEs = caption.getAttribute('data-es-text') || caption.textContent.trim();
        caption.setAttribute('data-es-text', cEs);
        if(lang === 'en' && CAPTION_EN[cEs]){
          if(caption.dataset.enApplied !== '1'){ caption.dataset.esHtml = caption.innerHTML; caption.textContent = CAPTION_EN[cEs]; caption.dataset.enApplied = '1'; }
        } else if(caption.dataset.enApplied === '1'){
          caption.innerHTML = caption.dataset.esHtml; delete caption.dataset.enApplied;
        }
      }
      if(columns > 1 && (!useCards || window.matchMedia('(max-width:1023px)').matches)) ensureTableHost(table);
    });
    updateScrollHints();
  }

  function applyNavLang(lang) {
    currentLang = lang === 'es' ? 'es' : 'en';
    localStorage.setItem(LANG_KEY, currentLang);
    localStorage.setItem(ALT_LANG_KEY, currentLang);
    var enBtn = document.getElementById('fjson-nav-en');
    var esBtn = document.getElementById('fjson-nav-es');
    if(enBtn) enBtn.classList.toggle('active', currentLang === 'en');
    if(esBtn) esBtn.classList.toggle('active', currentLang === 'es');
    if(enBtn) enBtn.setAttribute('aria-pressed', String(currentLang === 'en'));
    if(esBtn) esBtn.setAttribute('aria-pressed', String(currentLang === 'es'));
    setNavLabels(currentLang);
    applyDataI18n(currentLang);
    translatePhrases(currentLang);
    decorateTables(currentLang);
    if(typeof window.setLanguage === 'function') window.setLanguage(currentLang);
    document.querySelectorAll('[data-l10n]').forEach(function(el){
      var val = currentLang === 'es' ? el.dataset.es : el.dataset.en;
      if(val !== undefined) el.innerHTML = val;
    });
    document.documentElement.lang = currentLang;
    document.dispatchEvent(new CustomEvent('fjson:langchange', { detail: { lang: currentLang } }));
  }

  function applyNavTheme(theme) {
    localStorage.setItem(THEME_KEY, theme);
    var isLight = theme === 'light';
    body.classList.toggle('fjson-light', isLight);
    body.dataset.theme = isLight ? 'light' : 'dark';
    var themeBtn = document.getElementById('fjson-nav-theme');
    if(themeBtn) {
      var icon = themeBtn.querySelector('.fjson-tnav-theme-icon');
      if(icon) icon.textContent = isLight ? '☀️' : '🌙';
      themeBtn.setAttribute('aria-pressed', String(isLight));
    }
    if(typeof window.applyTheme === 'function') window.applyTheme(theme);
  }

  function syncNavHeight() {
    var nav = document.getElementById('fjson-transversal-nav');
    if(nav) document.documentElement.style.setProperty('--fjson-tnav-h', nav.offsetHeight + 'px');
  }

  var enBtn = document.getElementById('fjson-nav-en');
  var esBtn = document.getElementById('fjson-nav-es');
  var themeBtn = document.getElementById('fjson-nav-theme');
  var menuBtn = document.getElementById('fjson-nav-menu-btn');
  var menuPanel = document.getElementById('fjson-tnav-menu');
  function setMenuOpen(open) {
    if(!menuBtn || !menuPanel) return;
    menuBtn.setAttribute('aria-expanded', String(!!open));
    menuPanel.classList.toggle('fjson-open', !!open);
    syncNavHeight();
  }
  if(enBtn) enBtn.addEventListener('click', function(){ applyNavLang('en'); });
  if(esBtn) esBtn.addEventListener('click', function(){ applyNavLang('es'); });
  if(themeBtn) themeBtn.addEventListener('click', function(){
    var isLight = body.classList.contains('fjson-light');
    applyNavTheme(isLight ? 'dark' : 'light');
  });
  if(menuBtn) menuBtn.addEventListener('click', function(){
    setMenuOpen(menuBtn.getAttribute('aria-expanded') !== 'true');
  });
  if(menuPanel) menuPanel.addEventListener('click', function(event){
    if(event.target.closest('a')) setMenuOpen(false);
  });
  document.addEventListener('keydown', function(event){
    if(event.key === 'Escape' && menuBtn && menuBtn.getAttribute('aria-expanded') === 'true'){
      setMenuOpen(false);
      menuBtn.focus();
    }
  });
  document.addEventListener('click', function(event){
    if(!menuBtn || menuBtn.getAttribute('aria-expanded') !== 'true') return;
    var nav = document.getElementById('fjson-transversal-nav');
    if(nav && nav.contains(event.target)) return;
    setMenuOpen(false);
    menuBtn.focus();
  });
  var mobileQuery = window.matchMedia ? window.matchMedia('(max-width:1023px)') : null;
  if(mobileQuery){
    var onMobileChange = function(event){ if(!event.matches) setMenuOpen(false); };
    if(mobileQuery.addEventListener) mobileQuery.addEventListener('change', onMobileChange);
    else if(mobileQuery.addListener) mobileQuery.addListener(onMobileChange);
  }

  var resizeTimer = null;
  window.addEventListener('resize', function(){
    setNavLabels(currentLang);
    syncNavHeight();
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(function(){ decorateTables(currentLang); }, 120);
  });
  window.addEventListener('load', function(){
    syncNavHeight();
    updateScrollHints();
    if(document.fonts && document.fonts.ready) document.fonts.ready.then(updateScrollHints);
  });

  var tableTimer = null;
  var tableObserver = new MutationObserver(function(mutations){
    var added = mutations.some(function(m){ return m.addedNodes && m.addedNodes.length; });
    if(!added) return;
    clearTimeout(tableTimer);
    tableTimer = setTimeout(function(){ translatePhrases(currentLang); decorateTables(currentLang); }, 80);
  });

  if(existingLangBar && isMainPage) existingLangBar.remove();

  applyNavLang(currentLang);
  loadPageDictionary();
  applyNavTheme(currentTheme);
  syncNavHeight();
  tableObserver.observe(document.body, { childList: true, subtree: true });
})();
