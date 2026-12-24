## Notes on the remaining differences (NL.10 fidelity pass)

How to read the scores. The comparison is pixel for pixel from the top of the page, so one missing block shifts
everything below it and the rest of the page then counts as different even when it matches. "Before" was
measured on the rebuild as it stood before NL.10 (commit e231f71) with the same, fixed screenshot tool.

Tool fixes made during NL.10 (tools/check_pages.py): lazy images below the fold are loaded before the
full-page screenshot (they used to come out blank, which inflated the event-page scores), images the local test
server drops are retried, the test server is multi-threaded, and the report shows before and after.

### Home (index, page-2)
- Fixed: hero and gallery photos are top-aligned as in the Qode carousel (it used `background-position: center 0`).
- Left, deliberate (CHANGES.md "/"): the portfolio grid. Live shows three cards of 423 px clipped at the right
  edge and a broken Boda Religiosa image slot; the rebuild has a clean grid with the photo restored, so the grid
  and everything under it shift by about 15 px at 1280/1920 and by one card height on phones.
- Left, capture: the slider caught a different slide or the slide title mid fade-out (page-2 at 768, the home
  at 1280); the live language bar (Español / English) at the page end is dropped (CHANGES.md site-wide).

### Contact (contacto)
- Fixed: footer (see below); the e-mail address no longer breaks mid-word (live lets it run on one line).
- Left, deliberate: the broken Google Maps band (about 300 px) is dropped, so the footer sits 300 px higher;
  at 768 this now reads as a large difference because the four-column footer lines up where the live map was.

### Gallery (galeria-lugares-con-encanto)
- Fixed: slide photos top-aligned (1280: 26.9% to 0.7%, 1920: 33.7% to 0.4%).
- Left, capture: at 375 the live capture caught another slide (the cart photo); at 375 and 768 the live comment
  form under the slider is dropped (CHANGES.md).

### Events (portfolio_page-*)
- Fixed: text 15 px Open Sans with only the paragraphs that carry inline justify justified (was 16 px, all
  justified), title Crete Round 28 px #5d5d5d, "Categoría" 14/22 px, columns 66/33 with 20 px inner paddings
  at every width (768: 380 px photos), navigation row 40/50 px padding, no extra bottom padding.
- Left: nothing visible; the dropped header search icon and the highlighted current menu item (CHANGES.md).

### Posts (lugares_con_encanto, historia_de_la_hacienda, musica_maestro, entretenimiento, la-casita-de-munecas)
- Fixed: two columns 75/25 down to 601 px (768 keeps the 130 px sidebar), Stockholm title sizes per width
  (40 px; 30 px with a 25.5 px span at 768; 26/18.2 px at 600; 22 px h2 with an 11 px span at 480 and below,
  the small uppercase letter-spaced title on phones), white box padding 30/40/50 px (30 px at 600, 25 px at
  480) plus the theme's 1 px transparent border, 120 px top space on tablets and phones, paragraph margins
  15 px, square 150 px gallery thumbnails (the live Jetpack crops) with Raleway 15/23 captions, sidebar
  headings 12/18 px padding, tags 32 px boxes, link grey #a6a6a6.
- Left, deliberate: the comment form under each post is dropped, so on phones and tablets the sidebar and footer
  come up by the form's height (all differences on these pages sit after the post box). The last gallery photo
  of entretenimiento is broken on the live page and shows in the rebuild.

### Category pages (category-*)
- Fixed: same layout and title rules as the posts, list variant padding 45/50 px, paragraphs without margins,
  title band photo offset as the live fixed-background title on desktop.
- Left, deliberate: each post's like and comment counter row (about 65 px) and the Buscar widget are dropped
  (CHANGES.md), so every post below the first shifts up by that much; the first post matches.

### Sugerencias
- Fixed: five columns above 1400 px (was four), card padding 25/25/35 px with the 1 px border, date 21 px line
  and 30/20/15 px gap, title 15 px (12.75 px at 768 and below) #393939, one column at 768 as captured, title band
  offset (1920: 30.6% to 3.1%, 768: 66.8% to 5.0%).

### Site-wide
- Footer: four columns down to 601 px (container 768 / 600 px) with the theme's column paddings, logo scales with
  its column (120 px at 768, 345 px on phones), 40 px social circles under 768 px, stacked columns at 600 px and
  below with 25 px gaps. Google+ icon, Facebook page plugin and the language bar stay dropped (CHANGES.md).
- Mobile menu icon left-aligned in its button as on the live header. Header search icon stays dropped.
- On desktop the live footer is fixed behind the page and both captures show the page end without it; at
  1920 Chromium sometimes paints our fixed footer into the full-page shot, which can add a short band.
