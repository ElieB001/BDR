<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>LA BAIE DES ROMANCES — Complexe Hôtelier à Jacquevilles</title>
  <meta name="description" content="LA BAIE DES ROMANCES — Complexe hôtelier à Jacqueville, Côte d’Ivoire. Chambres, suites, tarifs et demandes de réservation en ligne." />

  <style>
    :root{
      --bg: #0b1220;
      --glass: rgba(8, 14, 26, .55);
      --card: rgba(255,255,255,.06);
      --line: rgba(255,255,255,.14);
      --text: rgba(255,255,255,.92);
      --muted: rgba(255,255,255,.72);
      --accent: #ffd37a;
      --accent2:#7dd3fc;
      --shadow: 0 20px 60px rgba(0,0,0,.45);
      --radius: 18px;
      --radius2: 26px;
      --max: 1100px;
    }
    *{box-sizing:border-box}
    html,body{height:100%}
    body{
      margin:0;
      font-family: ui-sans-serif, system-ui, -apple-system, Segoe UI, Roboto, Arial, "Apple Color Emoji","Segoe UI Emoji";
      color:var(--text);
      background: var(--bg);
      overflow-x:hidden;
    }

    /* ====== Background image (drone) ====== */
    .bg{
      position:fixed; inset:0;
      background:
        linear-gradient(180deg, rgba(3,8,18,.70) 0%, rgba(3,8,18,.75) 35%, rgba(3,8,18,.92) 100%),
        url("./assets/hotel-drone.jpg");
      background-size:cover;
      background-position:center;
      transform: translateZ(0);
      z-index:-2;
    }
    .noise{
      position:fixed; inset:0;
      background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='140' height='140'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='140' height='140' filter='url(%23n)' opacity='.12'/%3E%3C/svg%3E");
      mix-blend-mode:overlay;
      z-index:-1;
      pointer-events:none;
    }

    /* ====== Layout ====== */
    .wrap{max-width:var(--max); margin:0 auto; padding: 22px 18px 72px;}
    .glass{
      background: var(--glass);
      border:1px solid var(--line);
      border-radius: var(--radius2);
      box-shadow: var(--shadow);
      backdrop-filter: blur(14px);
      -webkit-backdrop-filter: blur(14px);
    }

    /* ====== Navbar ====== */
    .nav{
      position:sticky; top:14px; z-index:50;
      display:flex; align-items:center; justify-content:space-between;
      gap:14px; padding: 14px 16px;
    }
    .brand{
      display:flex; align-items:center; gap:10px;
      text-decoration:none; color:var(--text);
    }
    .logo.png{
      width:38px; height:38px; border-radius:12px;
      background: radial-gradient(circle at 30% 25%, var(--accent) 0%, rgba(255,211,122,.25) 30%, rgba(125,211,252,.15) 70%, rgba(255,255,255,.06) 100%);
      border:1px solid var(--line);
    }
    .brand b{letter-spacing:.6px}
    .menu{
      display:flex; flex-wrap:wrap; gap:10px; align-items:center; justify-content:flex-end;
    }
    .menu a{
      color:var(--muted); text-decoration:none; font-size:14px;
      padding:8px 10px; border-radius:12px;
      border:1px solid transparent;
    }
    .menu a:hover{
      color:var(--text);
      border-color: var(--line);
      background: rgba(255,255,255,.05);
    }
    .cta{
      background: linear-gradient(135deg, rgba(255,211,122,.95), rgba(125,211,252,.80));
      color:#08101f !important;
      border:none !important;
      font-weight:700;
    }

    /* ====== Hero ====== */
    .hero{
      margin-top: 16px;
      padding: 40px 20px 26px;
      display:grid;
      grid-template-columns: 1.15fr .85fr;
      gap:18px;
      align-items:stretch;
    }
    .pill{
      display:inline-flex; gap:10px; align-items:center;
      padding:8px 12px; border-radius:999px;
      background: rgba(255,255,255,.06);
      border:1px solid var(--line);
      color:var(--muted);
      font-size:13px;
      width:max-content;
    }
    .pill span{color:var(--accent)}
    h1{
      margin: 14px 0 10px;
      font-size: clamp(30px, 4vw, 46px);
      line-height:1.05;
      letter-spacing:.4px;
    }
    .sub{
      margin:0;
      color:var(--muted);
      font-size:16px;
      line-height:1.55;
      max-width: 52ch;
    }
    .heroActions{display:flex; flex-wrap:wrap; gap:12px; margin-top:18px;}
    .btn{
      display:inline-flex; align-items:center; justify-content:center; gap:10px;
      padding:12px 14px;
      border-radius: 14px;
      border:1px solid var(--line);
      color:var(--text);
      text-decoration:none;
      background: rgba(255,255,255,.05);
      font-weight:650;
      cursor:pointer;
      transition: transform .12s ease, background .12s ease;
      user-select:none;
    }
    .btn:hover{transform: translateY(-1px); background: rgba(255,255,255,.08);}
    .btn.primary{
      background: linear-gradient(135deg, rgba(255,211,122,.95), rgba(125,211,252,.80));
      color:#08101f; border:none;
    }

    .heroCard{
      padding: 18px;
      display:grid;
      gap:12px;
      align-content:start;
    }
    .stats{
      display:grid;
      grid-template-columns: repeat(2, minmax(0,1fr));
      gap:10px;
      margin-top:6px;
    }
    .stat{
      padding:12px;
      border-radius: var(--radius);
      border:1px solid var(--line);
      background: rgba(255,255,255,.04);
    }
    .stat b{display:block; font-size:18px}
    .stat span{color:var(--muted); font-size:13px}

    /* ====== Sections ====== */
    section{margin-top:18px}
    .section{
      padding: 20px;
    }
    .section h2{
      margin:0 0 8px;
      font-size: 22px;
      letter-spacing:.3px;
    }
    .section p{margin:0; color:var(--muted); line-height:1.6}
    .grid{
      display:grid;
      grid-template-columns: repeat(3, minmax(0,1fr));
      gap:14px;
      margin-top:14px;
    }
    .card{
      padding:16px;
      border-radius: var(--radius2);
      border:1px solid var(--line);
      background: rgba(255,255,255,.04);
      box-shadow: 0 14px 40px rgba(0,0,0,.25);
      display:flex;
      flex-direction:column;
      gap:10px;
      min-height: 220px;
    }
    .tag{
      width:max-content;
      font-size:12px;
      padding:6px 10px;
      border-radius:999px;
      border:1px solid var(--line);
      background: rgba(255,255,255,.05);
      color:var(--muted);
    }
    .price{
      font-size:22px;
      font-weight:800;
      letter-spacing:.2px;
    }
    .small{font-size:13px; color:var(--muted); line-height:1.4}
    .cardActions{margin-top:auto; display:flex; gap:10px; flex-wrap:wrap;}
    .outline{background: transparent}
    .split{
      display:grid;
      grid-template-columns: 1fr 1fr;
      gap:14px;
      margin-top:14px;
    }
    .list{margin:10px 0 0; padding-left:18px; color:var(--muted); line-height:1.7}
    .gallery{
      display:grid;
      grid-template-columns: 1.2fr .8fr;
      gap:14px;
      margin-top:14px;
    }
    .ph{
      border-radius: var(--radius2);
      border:1px solid var(--line);
      background: rgba(255,255,255,.04);
      min-height: 220px;
      position:relative;
      overflow:hidden;
    }
    .ph::after{
      content:"Remplace cette image (assets/...)";
      position:absolute; left:12px; bottom:12px;
      font-size:12px; color:rgba(255,255,255,.65);
      background: rgba(0,0,0,.35);
      padding:8px 10px;
      border:1px solid rgba(255,255,255,.18);
      border-radius: 999px;
    }
    .map{
      width:100%;
      height:320px;
      border:0;
      border-radius: var(--radius2);
    }

    /* ====== Modal booking ====== */
    .modalOverlay{
      position:fixed; inset:0;
      background: rgba(0,0,0,.55);
      display:none;
      align-items:center;
      justify-content:center;
      padding:16px;
      z-index:999;
    }
    .modal{
      width:min(760px, 100%);
      border-radius: 26px;
      border:1px solid var(--line);
      background: rgba(10, 16, 30, .92);
      box-shadow: var(--shadow);
      backdrop-filter: blur(14px);
      padding: 18px;
    }
    .modalHead{
      display:flex; align-items:flex-start; justify-content:space-between; gap:12px;
      margin-bottom:10px;
    }
    .modalHead h3{margin:0; font-size:18px}
    .x{
      border:1px solid var(--line);
      background: rgba(255,255,255,.06);
      color:var(--text);
      border-radius: 14px;
      padding:10px 12px;
      cursor:pointer;
    }
    form{display:grid; gap:10px; margin-top:10px}
    .row{display:grid; grid-template-columns: 1fr 1fr; gap:10px}
    label{font-size:13px; color:var(--muted)}
    input, select, textarea{
      width:100%;
      padding:12px 12px;
      border-radius: 14px;
      border:1px solid rgba(255,255,255,.18);
      background: rgba(255,255,255,.06);
      color:var(--text);
      outline:none;
    }
    textarea{min-height: 90px; resize: vertical}
    .note{font-size:12px; color:rgba(255,255,255,.65); line-height:1.5}
    .success{
      display:none;
      margin-top:10px;
      padding:12px;
      border-radius: 16px;
      border:1px solid rgba(125,211,252,.35);
      background: rgba(125,211,252,.12);
      color: rgba(255,255,255,.9);
    }

    footer{
      margin-top: 18px;
      padding: 18px;
      color: rgba(255,255,255,.62);
      font-size: 13px;
      text-align:center;
    }

    /* ====== Responsive ====== */
    @media (max-width: 860px){
      .hero{grid-template-columns: 1fr; padding: 26px 16px}
      .grid{grid-template-columns: 1fr}
      .split{grid-template-columns:1fr}
      .gallery{grid-template-columns:1fr}
      .row{grid-template-columns:1fr}
      .menu{display:none}
    }
  </style>
</head>

<body>
  <div class="bg" aria-hidden="true"></div>
  <div class="noise" aria-hidden="true"></div>

  <div class="wrap">
    <header class="nav glass">
      <a class="brand" href="#top">
        <div class="logo.png" aria-hidden="true"></div>
        <div>
          <b>LA BAIE DES ROMANCES</b><br>
          <span style="color:var(--muted); font-size:12px;">Jacqueville • Côte d’Ivoire</span>
        </div>
      </a>

      <nav class="menu" aria-label="Menu">
        <a href="#apercu">Aperçu</a>
        <a href="#chambres">Chambres & Tarifs</a>
        <a href="#services">Services</a>
        <a href="#galerie">Galerie</a>
        <a href="#localisation">Localisation</a>
        <a href="#contact" class="cta">Réserver</a>
      </nav>

      <a class="btn cta" href="#chambres">Voir les tarifs</a>
    </header>

    <main id="top" class="hero glass">
      <div>
        <div class="pill"><span>✦</span> Complexe hôtelier • Vue lagune • Expérience premium</div>
        <h1>Une vue globale sur votre séjour, dès la première seconde.</h1>
        <p class="sub">
          Bienvenue à <b>LA BAIE DES ROMANCES</b> — un hôtel pensé pour le calme, la beauté et la simplicité.
          Découvrez nos chambres, nos tarifs et envoyez une demande de réservation en quelques clics.
        </p>

        <div class="heroActions">
          <a class="btn primary" href="#chambres">Choisir une chambre</a>
          <button class="btn" type="button" onclick="openBooking()">Demander une réservation</button>
          <a class="btn outline" href="#apercu">Découvrir l’hôtel</a>
        </div>

        <ul class="list">
          <li>Tarifs clairs • Demande de réservation en ligne</li>
          <li>Idéal : couples, familles, séminaires, week-ends</li>
          <li>Service client : confirmation par téléphone / email</li>
        </ul>
      </div>

      <aside class="heroCard glass">
        <h2 style="margin:0; font-size:18px;">Infos rapides</h2>
        <p style="margin:0; color:var(--muted); line-height:1.6">

        </p>
        <div class="stats">
          <div class="stat">
            <b>24/7</b>
            <span>Accueil & assistance</span>
          </div>
          <div class="stat">
            <b>Wi-Fi</b>
            <span>Connexion sur site</span>
          </div>
          <div class="stat">
            <b>Restaurant</b>
            <span>Options locales</span>
          </div>
          <div class="stat">
            <b>Jacqueville</b>
            <span>Cadre détente</span>
          </div>
        </div>
      </aside>
    </main>

    <section id="apercu" class="section glass">
      <h2>Aperçu de l’hôtel</h2>
      <p>
        Notre complexe vous propose un équilibre entre confort moderne et ambiance “bord de mer”.
        L’objectif du site : vous donner une vision claire (lieu, chambres, tarifs) et vous permettre de
        réserver facilement.
      </p>

      <div class="split">
        <div class="card">
          <div class="tag">Ce que les clients veulent savoir</div>
          <b>1) Où est l’hôtel ?</b>
          <div class="small">Jacqueville, Côte d’Ivoire. Ajoutez ensuite l’adresse exacte et un lien Google Maps.</div>
          <b>2) Combien ça coûte ?</b>
          <div class="small">Tarifs visibles ci-dessous, par type de chambre.</div>
          <b>3) Comment réserver ?</b>
          <div class="small">Bouton “Réserver” → formulaire envoyé à l’hôtel (Netlify Forms).</div>
        </div>

        <div class="card">
          <div class="tag">Ton “style Sofitel” en simple</div>
          <div class="small">
            Grande image immersive + contenu en “verre” (glassmorphism),
            sections courtes, CTA visibles, et cartes pour les chambres.
          </div>
          <div class="small">
            Tu peux ensuite ajouter : offres spéciales, avis clients, photos réelles, événements.
          </div>
        </div>
      </div>
    </section>

    <section id="chambres" class="section glass">
      <h2>Chambres & Tarifs</h2>
      <p>Exemples de tarifs en FCFA. Ajustez les prix et descriptions selon vos offres.</p>

      <div class="grid" id="roomsGrid"></div>

      <p class="note" style="margin-top:12px;">
        *Les demandes envoyées via ce site sont des <b>demandes de réservation</b> (confirmation par l’hôtel).
      </p>
    </section>

    <section id="services" class="section glass">
      <h2>Services</h2>
      <p>Ajoutez vos vrais services. Voici une base.</p>
      <div class="grid">
        <div class="card"><b>Restaurant</b><div class="small">Cuisine locale & internationale (selon disponibilité).</div></div>
        <div class="ph" style="min-height:320px; background: rgba(255,255,255,.04) url('./assets/galerie-1.jpg') center/cover no-repeat;"></div>
        <div class="card"><b>Piscine / Détente</b><div class="small">Espace relaxation pour un séjour agréable.</div></div>
        <div class="card"><b>Événements</b><div class="small">Anniversaires, mariages, séminaires (sur demande).</div></div>
      </div>
    </section>

    <section id="galerie" class="section glass">
      <h2>Galerie</h2>
      <p>Placeholders : remplacez par vos vraies photos (chambres, restaurant, piscine, vue lagune…).</p>
      <div class="gallery">
        <div class="ph" style="min-height:320px; background: rgba(255,255,255,.04) url('./assets/galerie-1.jpg') center/cover no-repeat;"></div>
        <div class="ph" style="background: rgba(255,255,255,.04) url('./assets/galerie-2.jpg') center/cover no-repeat;"></div>
      </div>
    </section>

    <section id="localisation" class="section glass">
      <h2>Localisation</h2>
      <p>Remplacez l’iframe par votre lien Google Maps (adresse exacte).</p>
      <div style="margin-top:14px;">
        <!-- Remplacez src ci-dessous par votre embed Google Maps -->
        <iframe class="map"
          src="https://www.google.com/maps/place/Baie+Des+Romances/@5.2139911,-4.2864688,356m/data=!3m1!1e3!4m14!1m7!3m6!1s0xfc1ce27c4fad5b1:0x144a77f4873bee8f!2sBaie+Des+Romances!8m2!3d5.2139375!4d-4.2854375!16s%2Fg%2F11c563bxkp!3m5!1s0xfc1ce27c4fad5b1:0x144a77f4873bee8f!8m2!3d5.2139375!4d-4.2854375!16s%2Fg%2F11c563bxkp?entry=ttu&g_ep=EgoyMDI2MDIxNy4wIKXMDSoASAFQAw%3D%3D"
          loading="lazy"
          referrerpolicy="no-referrer-when-downgrade"></iframe>
      </div>
    </section>

    <section id="contact" class="section glass">
      <h2>Contact</h2>
      <p>
  Téléphone (réservations) : <b>+225 07 07 23 10 48</b><br>
  Localisation : <b>Sassako-Bégnigni, Jacqueville (Côte d’Ivoire)</b>
</p>
      <div class="heroActions" style="margin-top:14px;">
        <button class="btn primary" type="button" onclick="openBooking()">Demander une réservation</button>
        <a class="btn outline" href="#top">Retour en haut</a>
      </div>
    </section>

    <footer class="glass">
      © <span id="year"></span> LA BAIE DES ROMANCES — Jacqueville, Côte d’Ivoire • Site vitrine & demandes de réservation
    </footer>
  </div>

  <!-- ====== Booking modal (Netlify Forms) ====== -->
  <div class="modalOverlay" id="modal">
    <div class="modal">
      <div class="modalHead">
        <div>
          <h3>Demande de réservation</h3>
          <div class="note">Vous recevrez la demande dans Netlify → “Forms”. :contentReference[oaicite:1]{index=1}</div>
        </div>
        <button class="x" type="button" onclick="closeBooking()">Fermer ✕</button>
      </div>

      <!-- Netlify Forms: data-netlify="true" + name + hidden form-name -->
      <form name="reservation" method="POST" data-netlify="true" netlify-honeypot="bot-field" id="bookingForm">
        <input type="hidden" name="form-name" value="reservation" />
        <p style="display:none;">
          <label>Ne pas remplir: <input name="bot-field" /></label>
        </p>

        <div class="row">
          <div>
            <label>Nom complet</label>
            <input required name="nom" placeholder="Ex : Kouassi Aya" />
          </div>
          <div>
            <label>Téléphone</label>
            <input required name="telephone" placeholder="Ex : +225 07 00 00 00 00" />
          </div>
        </div>

        <div class="row">
          <div>
            <label>Email</label>
            <input required type="email" name="email" placeholder="Ex : aya@mail.com" />
          </div>
          <div>
            <label>Type de chambre</label>
            <select required name="chambre" id="roomSelect"></select>
          </div>
        </div>

        <div class="row">
          <div>
            <label>Date d’arrivée</label>
            <input required type="date" name="arrivee" />
          </div>
          <div>
            <label>Date de départ</label>
            <input required type="date" name="depart" />
          </div>
        </div>

        <div class="row">
          <div>
            <label>Nombre d’adultes</label>
            <input required type="number" min="1" max="10" name="adultes" value="2" />
          </div>
          <div>
            <label>Nombre d’enfants (option)</label>
            <input type="number" min="0" max="10" name="enfants" value="0" />
          </div>
        </div>

        <div>
          <label>Message (option)</label>
          <textarea name="message" placeholder="Ex : arrivée tardive, lit bébé, vue souhaitée…"></textarea>
        </div>

        <button class="btn primary" type="submit">Envoyer la demande</button>
        <div class="success" id="success">
          ✅ Demande envoyée ! (Sur Netlify, vous la verrez dans “Forms”.)
        </div>
      </form>
    </div>
  </div>

  <script>
   const rooms = [
  {
    name: "Chambre Standard",
    price: 20000,
    note: "Chambre climatisée • 1–2 personnes",
    perks: ["Climatisation", "Wi-Fi", "Confort essentiel"],
    tag: "Essentiel"
  },
  {
    name: "Chambre Confort",
    price: 30000,
    note: "Plus d’espace • 1–3 personnes",
    perks: ["Climatisation", "Espace détente", "Cadre bord de mer"],
    tag: "Confort"
  },
  {
    name: "Chambre Premium",
    price: 40000,
    note: "Meilleure expérience • Idéale couples",
    perks: ["Climatisation", "Option vue (selon dispo)", "Accès piscine"],
    tag: "Premium"
  }
];
    const formatXOF = (n) => new Intl.NumberFormat("fr-FR").format(n) + " FCFA";

    function renderRooms(){
      const grid = document.getElementById("roomsGrid");
      grid.innerHTML = rooms.map((r, i) => `
        <article class="card">
          <div class="tag">${r.tag}</div>
          <b style="font-size:18px">${r.name}</b>
          <div class="price">${formatXOF(r.price)} <span class="small">/ nuit</span></div>
          <div class="small">${r.note}</div>
          <ul class="list" style="margin-top:6px">
            ${r.perks.map(p => `<li>${p}</li>`).join("")}
          </ul>
          <div class="cardActions">
            <button class="btn primary" type="button" onclick="openBooking(${i})">Réserver</button>
            <button class="btn outline" type="button" onclick="scrollToContact()">Questions</button>
          </div>
        </article>
      `).join("");

      const select = document.getElementById("roomSelect");
      select.innerHTML = rooms.map((r, i) => `
        <option value="${r.name} — ${formatXOF(r.price)}/nuit">${r.name} — ${formatXOF(r.price)}/nuit</option>
      `).join("");
    }

    function openBooking(roomIndex){
      document.getElementById("modal").style.display = "flex";
      document.body.style.overflow = "hidden";
      if (Number.isInteger(roomIndex)){
        document.getElementById("roomSelect").selectedIndex = roomIndex;
      }
    }
    function closeBooking(){
      document.getElementById("modal").style.display = "none";
      document.body.style.overflow = "";
    }
    function scrollToContact(){
      closeBooking();
      document.querySelector("#contact").scrollIntoView({behavior:"smooth"});
    }

    // Petite UX: message local après submit (Netlify va gérer côté serveur)
    document.addEventListener("submit", (e) => {
      const form = e.target;
      if (form && form.id === "bookingForm"){
        // Laisse Netlify recevoir la requête, mais affiche aussi un message.
        setTimeout(()=>{ document.getElementById("success").style.display="block"; }, 250);
      }
    });

    // Footer year
    document.getElementById("year").textContent = new Date().getFullYear();

    // Close modal on background click
    document.getElementById("modal").addEventListener("click", (e) => {
      if (e.target.id === "modal") closeBooking();
    });

    renderRooms();
  </script>
</body>
</html>