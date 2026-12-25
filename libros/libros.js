(function(){
  var root=document.documentElement;
  var moon='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M21 12.8A9 9 0 1111.2 3a7 7 0 009.8 9.8z"/></svg>';
  var sun='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4 12H2M22 12h-2M5 5l1.5 1.5M17.5 17.5L19 19M19 5l-1.5 1.5M6.5 17.5L5 19"/></svg>';

  function currentTheme(){
    var t=root.getAttribute('data-theme');
    if(t) return t;
    return window.matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light';
  }
  function paintThemeBtn(){
    var btn=document.getElementById('theme');
    if(btn) btn.innerHTML=currentTheme()==='dark'?sun:moon;
  }
  var savedTheme=localStorage.getItem('rw-theme');
  if(savedTheme) root.setAttribute('data-theme',savedTheme);
  paintThemeBtn();
  var themeBtn=document.getElementById('theme');
  if(themeBtn){
    themeBtn.addEventListener('click',function(){
      var next=currentTheme()==='dark'?'light':'dark';
      root.setAttribute('data-theme',next);
      localStorage.setItem('rw-theme',next);
      paintThemeBtn();
    });
  }

  function queryLang(){
    var q=new URLSearchParams(location.search).get('lang');
    return (q==='en'||q==='es')?q:null;
  }
  function storedLang(){
    var s=localStorage.getItem('rw-lang');
    return (s==='en'||s==='es')?s:null;
  }
  function resolveLang(){
    var q=queryLang();
    if(q) localStorage.setItem('rw-lang', q);
    return q || storedLang() || 'es';
  }
  function persistLang(lang){
    localStorage.setItem('rw-lang',lang);
    var url=new URL(location.href);
    url.searchParams.set('lang',lang);
    history.replaceState(null,'',url.pathname+url.search+url.hash);
  }
  function withLang(href,lang){
    try{
      var url=new URL(href,location.origin);
      if(url.origin!==location.origin) return href;
      url.searchParams.set('lang',lang);
      return url.pathname+url.search+url.hash;
    }catch(e){ return href; }
  }

  var ui={
    es:{
      skip:'Saltar al contenido',
      nav_home:'inicio',
      nav_books:'libros',
      catalog_eyebrow:'serie de viaje',
      catalog_title:'Libros de colorear de viaje',
      catalog_sub:'Paisajes reales dibujados a partir de fotografías de viaje. Cada libro reúne las fotos originales a color de sus láminas, para colorear con la referencia a la vista.',
      catalog_meta:'R. Fermín · paisajes reales',
      available:'Disponible',
      open_gallery:'Ver las fotos →',
      soon:'Próximamente',
      gallery_title:'fotos originales',
      gallery_lead:'Toca una lámina para ver la foto a color, pensada para usarse junto al libro impreso.',
      covers_es:'Edición en español',
      covers_en:'Edición en inglés',
      isbn:'ISBN',
      plates_count:'láminas',
      kdp_pending:'Los enlaces de Amazon KDP se publicarán aquí cuando estén disponibles.',
      kdp_es:'Comprar en Amazon (ES)',
      kdp_en:'Buy on Amazon (EN)',
      enlarge:'Ampliar foto',
      full_photo:'Ver completa',
      close:'Cerrar',
      prev:'← Anterior',
      next:'Siguiente →',
      see_all:'Ver las fotos del libro',
      see_catalog:'Catálogo de libros',
      photo_note:'Foto original a color de esta lámina.',
      foot_home:'Inicio',
      foot_made:'Hecho en Venezuela'
    },
    en:{
      skip:'Skip to content',
      nav_home:'home',
      nav_books:'books',
      catalog_eyebrow:'travel series',
      catalog_title:'Travel coloring books',
      catalog_sub:'Real landscapes drawn from travel photographs. Each book gathers the original color photos of its plates, so you can color with the reference in view.',
      catalog_meta:'R. Fermín · real landscapes',
      available:'Available',
      open_gallery:'See the photos →',
      soon:'Coming soon',
      gallery_title:'original photos',
      gallery_lead:'Tap a plate to open the color photo, meant to be used beside the printed book.',
      covers_es:'Spanish edition',
      covers_en:'English edition',
      isbn:'ISBN',
      plates_count:'plates',
      kdp_pending:'Amazon KDP links will appear here once they are available.',
      kdp_es:'Buy on Amazon (ES)',
      kdp_en:'Buy on Amazon (EN)',
      enlarge:'Enlarge photo',
      full_photo:'View full photo',
      close:'Close',
      prev:'← Previous',
      next:'Next →',
      see_all:'See all photos in this book',
      see_catalog:'Book catalog',
      photo_note:'Original color photograph for this plate.',
      foot_home:'Home',
      foot_made:'Made in Venezuela'
    }
  };

  function t(lang,key){
    return (ui[lang]&&ui[lang][key]) || ui.es[key] || '';
  }

  function applyUi(lang){
    document.querySelectorAll('[data-i18n]').forEach(function(el){
      var k=el.getAttribute('data-i18n');
      var val=t(lang,k);
      if(val) el.textContent=val;
    });
    document.querySelectorAll('[data-i18n-aria]').forEach(function(el){
      var k=el.getAttribute('data-i18n-aria');
      var val=t(lang,k);
      if(val) el.setAttribute('aria-label',val);
    });
    document.querySelectorAll('[data-lang-href]').forEach(function(el){
      el.setAttribute('href', withLang(el.getAttribute('data-lang-href'), lang));
    });
    root.setAttribute('lang', lang==='en'?'en':'es');
    document.querySelectorAll('.langpick button').forEach(function(btn){
      btn.setAttribute('aria-pressed', btn.getAttribute('data-set-lang')===lang?'true':'false');
    });
  }

  function applyBook(lang, book){
    if(!book) return;
    var title=lang==='en'?book.title_en:book.title_es;
    var subtitle=lang==='en'?book.subtitle_en:book.subtitle_es;
    var desc=lang==='en'?(book.description_en||book.subtitle_en):(book.description_es||book.subtitle_es);
    document.querySelectorAll('[data-book="title"]').forEach(function(el){ el.textContent=title; });
    document.querySelectorAll('[data-book="subtitle"]').forEach(function(el){ el.textContent=subtitle; });
    document.querySelectorAll('[data-book="description"]').forEach(function(el){ el.textContent=desc; });
    if(title) document.title=title+' — R. Fermín';

    var kdp=document.getElementById('kdp');
    if(kdp){
      var es=book.kdp_es||'';
      var en=book.kdp_en||'';
      if(!es && !en){
        kdp.hidden=false;
        kdp.innerHTML='<span data-i18n="kdp_pending">'+t(lang,'kdp_pending')+'</span>';
      }else{
        var bits=[];
        if(es) bits.push('<a href="'+es+'" target="_blank" rel="noopener">'+t(lang,'kdp_es')+'</a>');
        if(en) bits.push('<a href="'+en+'" target="_blank" rel="noopener">'+t(lang,'kdp_en')+'</a>');
        kdp.hidden=false;
        kdp.innerHTML=bits.join(' · ');
      }
    }

    var plates=book.plates||[];
    var shortTitle=(lang==='en'?book.title_en:book.title_es).split(':')[0];
    document.querySelectorAll('[data-see-all]').forEach(function(el){
      el.textContent=lang==='en'
        ? ('See all '+plates.length+' '+shortTitle+' photos')
        : ('Ver las '+plates.length+' fotos de '+shortTitle);
    });
    plates.forEach(function(p){
      var titleP=lang==='en'?p.title_en:p.title_es;
      var noteP=lang==='en'?(p.note_en||p.desc_en||t(lang,'photo_note')):(p.note_es||p.desc_es||t(lang,'photo_note'));
      document.querySelectorAll('[data-plate="'+p.slug+'"] [data-plate-title]').forEach(function(el){ el.textContent=titleP; });
      document.querySelectorAll('[data-plate-page="'+p.slug+'"] [data-plate-title]').forEach(function(el){ el.textContent=titleP; });
      document.querySelectorAll('[data-plate-page="'+p.slug+'"] [data-plate-note]').forEach(function(el){ el.textContent=noteP; });
      var img=document.querySelector('[data-plate-page="'+p.slug+'"] img.photo');
      if(img) img.alt=titleP;
    });

    var page=document.body.getAttribute('data-plate-page');
    if(page){
      var current=plates.filter(function(p){return p.slug===page;})[0];
      if(current){
        var ptitle=lang==='en'?current.title_en:current.title_es;
        document.title=current.slug+' · '+ptitle+' — '+(lang==='en'?book.title_en:book.title_es);
        var noteEl=document.querySelector('[data-plate-note]');
        if(noteEl){
          noteEl.textContent=lang==='en'
            ?(current.note_en||current.desc_en||t(lang,'photo_note'))
            :(current.note_es||current.desc_es||t(lang,'photo_note'));
        }
      }
    }
  }

  function applyCatalog(lang, catalog){
    if(!catalog) return;
    var series=catalog.series||{};
    var title=lang==='en'?series.title_en:series.title_es;
    var intro=lang==='en'?series.intro_en:series.intro_es;
    document.querySelectorAll('[data-series="title"]').forEach(function(el){ if(title) el.textContent=title; });
    document.querySelectorAll('[data-series="intro"]').forEach(function(el){ if(intro) el.textContent=intro; });
    (catalog.books||[]).forEach(function(b){
      var card=document.querySelector('[data-book-card="'+b.slug+'"]');
      if(!card) return;
      var bt=card.querySelector('[data-book-title]');
      var bb=card.querySelector('[data-book-blurb]');
      if(bt) bt.textContent=lang==='en'?b.title_en:b.title_es;
      if(bb) bb.textContent=lang==='en'?b.blurb_en:b.blurb_es;
    });
    (catalog.upcoming||[]).forEach(function(b){
      var card=document.querySelector('[data-upcoming="'+b.slug+'"]');
      if(!card) return;
      var bt=card.querySelector('[data-book-title]');
      var bn=card.querySelector('[data-book-note]');
      if(bt) bt.textContent=lang==='en'?b.title_en:b.title_es;
      if(bn) bn.textContent=lang==='en'?b.note_en:b.note_es;
    });
    if(title) document.title=title+' — R. Fermín';
  }

  var state={lang:resolveLang(), book:null, catalog:null};

  function setLang(lang, persist){
    state.lang=lang;
    if(persist) persistLang(lang);
    applyUi(lang);
    applyCatalog(lang, state.catalog);
    applyBook(lang, state.book);
  }

  document.querySelectorAll('.langpick button').forEach(function(btn){
    btn.addEventListener('click',function(){
      setLang(btn.getAttribute('data-set-lang'), true);
    });
  });

  var year=document.getElementById('year');
  if(year) year.textContent=new Date().getFullYear();

  var bookUrl=document.body.getAttribute('data-book-src');
  var catalogUrl=document.body.getAttribute('data-catalog-src');
  var pending=0;
  function done(){
    pending--;
    if(pending<=0) setLang(state.lang, !!queryLang());
  }
  if(catalogUrl){
    pending++;
    fetch(catalogUrl).then(function(r){return r.json();}).then(function(data){ state.catalog=data; }).catch(function(){}).then(done);
  }
  if(bookUrl){
    pending++;
    fetch(bookUrl).then(function(r){return r.json();}).then(function(data){ state.book=data; }).catch(function(){}).then(done);
  }
  if(!catalogUrl && !bookUrl) setLang(state.lang, !!queryLang());
  else setLang(state.lang, !!queryLang());

  var lightbox=document.getElementById('lightbox');
  var photo=document.querySelector('img.photo');
  var enlarge=document.getElementById('enlarge');
  function openBox(){
    if(!lightbox||!photo) return;
    lightbox.classList.add('open');
    lightbox.setAttribute('aria-hidden','false');
    document.body.style.overflow='hidden';
    var big=lightbox.querySelector('img');
    if(big){
      lightbox.scrollLeft=Math.max(0,(big.scrollWidth-lightbox.clientWidth)/2);
      lightbox.scrollTop=0;
    }
  }
  function closeBox(){
    if(!lightbox) return;
    lightbox.classList.remove('open');
    lightbox.setAttribute('aria-hidden','true');
    document.body.style.overflow='';
  }
  if(photo) photo.addEventListener('click', openBox);
  if(enlarge) enlarge.addEventListener('click', openBox);
  if(lightbox){
    lightbox.addEventListener('click', function(e){
      if(e.target===lightbox || e.target.id==='lightbox-close' || e.target.closest('#lightbox-close')) closeBox();
    });
    document.addEventListener('keydown', function(e){ if(e.key==='Escape') closeBox(); });
  }
})();
