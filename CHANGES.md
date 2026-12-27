# CHANGES: deliberate differences from the live site

Decision 3b: broken or dead parts are fixed or dropped, and each one is listed here.

How tools/check_pages.py uses this file. Under a heading that is exactly a page path (for example `## /contacto/`),
a bullet like `- drop: "text"` removes that text from the live reference before the text comparison, and
`- add: "text"` removes it from our page. Other bullets are prose. Later tasks add their entries under the page heading.

## Site-wide

- Search: the magnifier icon and the search overlay in the header are dropped. They submitted `?s=` to WordPress, which a static site cannot answer (the placeholder text was also wrong, "Resultados de búsqueda").
- Header menu: the live top menu has no submenus, so none were built. The top bar keeps INICIO, BODA CIVIL, BODA RELIGIOSA, SUGERENCIAS, CONTACTO. The side menu keeps XV AÑOS and the TEMAS DE INTERÉS list as on the live site. The live top bar omits XV AÑOS (menu inconsistency); kept as is, the side menu reaches it.
- Footer language line (Español / English) is dropped. The English link pointed to a WPML `?page_id=21668&lang=en` URL that does not exist in the rebuild, and a lone Español link would only point at the same page.
- Footer Twitter widget: the embedded timeline (dead since the Twitter widget API was retired) is replaced by the plain link "Mis tuits" to https://twitter.com/HaciendaVilleje.
- Footer Facebook widget: the Facebook page-plugin iframe is replaced by a plain text link "Hacienda Villejé en Facebook" to the same page, so the page loads no third-party scripts.
- Footer social icons: Google+ is dropped (the service and its URL no longer exist). Facebook, Twitter and Pinterest stay. Icons are inline SVG instead of the Elegant Icons font.
- Header and side-menu bars icons are inline SVG instead of the Font Awesome font; the close icon is the original close_side_menu.png.
- Google Analytics (UA-57982755-1, Universal Analytics was shut down in 2023), the Jetpack stats pixel, the WPML language selector CSS, the Facebook SDK and the Twitter widgets script are not included.
- Fonts: Raleway, Crete Round and Open Sans (the contact and body copy pages use it) are self-hosted as woff2 under `/assets/fonts/` (latin and latin-ext subsets), no Google Fonts link.
- The WordPress theme and plugin stylesheets and scripts (Stockholm, Visual Composer, jQuery, SmoothScroll, nicescroll, prettyPhoto, isotope) are not copied. The shared parts use one hand-written stylesheet (`/assets/css/site.css`) and one small script (`/assets/js/site.js`).
- Page loader (the pulsing circles preloader) is dropped. Nothing is loaded dynamically, so it has nothing to wait for.
- Header scroll behavior is kept (it turns white and shrinks to 50 px after scrolling on screens wider than 1000 px). The footer is "uncovered" at the page end on wide screens as on the live site.
- Links are normalized to root-relative paths on one host (the live site mixed `haciendavilleje.com` and `www.haciendavilleje.com`). The footer "PIDE INFORMACIÓN" image now links to `/contacto/` instead of `/?page_id=21738`.
- The logo, footer logo, favicon and the contact image keep their original upload paths under `/wp-content/uploads/` (2015/01/HaciendaLogo6.gif, 2015/01/Hacienda-Logo-Landscape2-BW-500px.png, 2014/12/favicon1.ico, 2014/12/contacto.png). The footer logo and the contact image come from the WordPress media export (the footer ones were served by the Jetpack photon CDN on the live site).
- Document `<head>`: the WordPress feed, pingback, emoji and prefetch links are not included. Page title and description are kept from the live pages. The keywords meta tag is dropped (search engines ignore it).

## /

Main content rebuilt: hero slider, the three intro columns, the filterable portfolio grid with VER MÁS OPCIONES, and the four feature cards (La casita de muñecas, Entretenimiento para todos, ¡Música maestro!, La historia de la hacienda Villejé). Page styles in `/assets/css/content.css`, `/assets/css/slider.css` and `/assets/css/home.css`; behavior in `/assets/js/slider.js` and `/assets/js/portfolio-filter.js`.

- Portfolio grid, broken image fixed (NL.3): the Boda Religiosa card pointed to `0131-16097-Nuestra-boda–-blog-800x600.jpg` through the Jetpack photon CDN, which failed, so the card showed a broken-image icon and an empty slot. It now uses the original 550x550 crop from the upload archive (`2014/09/0131-16097-Nuestra-boda–-blog-800x600-550x550.jpg`).
- Portfolio grid, empty slot fixed (NL.3): the live grid also carried three empty "filler" boxes and was 1270 px wide inside a 1280 px window, so the third card was clipped at the right edge. The rebuild is a plain three-column grid with 25 px on both sides (two columns on tablets, one on phones); the cards are about 410 px square at 1280 instead of 423 px.
- Hero slider, third slide image fixed: `0068-homepage-1920x8451.jpg` returned 404 on the live www host; the same file from the upload archive is used.
- Hero slider "Más información" buttons pointed to old `?portfolio_page=bodas-2`, `xv-anos` and `fashionevents` URLs that no longer exist. They now link to /portfolio_page/boda_religiosa/ (Celebraciones inolvidables), /portfolio_page/quinceanera/ (Fiestas familiares) and /portfolio_page/noche_de_gala/ (Eventos profesionales).
- Hero slider is a small crossfade slider (6 s autoplay, arrows, dots, swipe; autoplay off with reduced motion) instead of the Qode carousel; the skrollr parallax and the fade-on-scroll of the slide text are not rebuilt.
- Portfolio filter is a small script (buttons that show or hide cards) instead of isotope/mixitup. Choosing "eventos profesionales", which has no cards, shows the line "No hay opciones en esta categoría." (hidden otherwise) instead of an empty area.
- VER MÁS OPCIONES is a plain link to /page/2/ (the live button loaded page 2 by AJAX); its hidden loading label is dropped.
- drop: "Espere por favor..."
- Feature cards link to the posts with root-relative paths; the card images are the original 550x498 crops instead of the Jetpack CDN copies.
- The four empty spacer rows and the trailing empty rows are kept as spacing (92 px and 23 px), not as empty paragraphs.

## /contacto/

Main content rebuilt: title band, the three contact columns (address with VER MAPA, phones, e-mail), the "solicita una cotización" image and the contact form with the same fields (fname, lname, email, website, message, Enviar). Page styles in `/assets/css/content.css` and `/assets/css/contacto.css`.

- Google Maps embed dropped (NL.3): it errored on the live site ("This page can't load Google Maps correctly", no API key) and showed the wrong region. The plain VER MAPA link in the DIRECCIÓN column, to the same Google Maps place, stays as the way to the map; no static map image is added (it would need a Maps API key).
- drop: "Keyboard shortcuts Map data ©2026 Google Map data ©2026 Google Terms Report a map error This page can't load Google Maps correctly. Do you own this website? OK"
- VER MAPA link fixed: the live URL had a space and a positive longitude (`@19.697264, 99.842334`); it is now `@19.697264,-99.842334`, same place id.
- Contact form: `action="/api/contact" method="post"`. Delivery is not wired yet (the Vercel function comes in NL.9), so submitting it today goes nowhere useful. Name, last name and e-mail are marked required and the e-mail field is `type="email"`; each field has an accessible name (aria-label). The theme's AJAX submit script is not included.
- Phone numbers and the e-mail address are now tap-to-call (`tel:`) and `mailto:` links; the text is unchanged.
- The "solicita una cotización" image is the original upload instead of the Jetpack CDN copy, and gets a real alt text.

## /entretenimiento/

Main content rebuilt (NL.7): the single blog post with the large photo, category line, title, text, thumbnail gallery with captions, and the sidebar (Recién publicado, Categories, Tags). Styles in `/assets/css/blog.css`.

- Comment form dropped (NL.7): the "Publicar un comentario" form posted to wp-comments-post.php, which a static site cannot answer, so the form, its two e-mail subscription check boxes and the Akismet notice are gone. The old live page had no visible comments.
- drop: "Publicar un comentario Recibir un email con los siguientes comentarios a esta entrada. Recibir un email con cada nueva entrada. Este sitio usa Akismet para reducir el spam. Aprende cómo se procesan los datos de tus comentarios."
- Gallery thumbnails linked to WordPress attachment pages (`?attachment_id=`), which do not exist in the rebuild. Each 150x150 thumbnail now links to the full-size photo file instead; captions and order are unchanged. There is no lightbox.
- Links inside the text pointing to old WordPress addresses (`?p=`, `?page_id=`, `?portfolio_page=`) now point to the matching rebuilt pages (/musica_maestro/, /la-casita-de-munecas/, /contacto/, /portfolio_page/boda_civil/).
- Sidebar: "Recién publicado" and "Categories" keep their text and links. The tag cloud shows the two tags as plain labels (the /tag/ archive pages are not part of the rebuild), and the tag "nińos" (live typo, n with a tilde accent) is spelled "niños".
- drop: "historia nińos"
- add: "historia niños"

## /galeria-lugares-con-encanto/

Main content rebuilt: the full-screen slider with the four photos (Fuente de la Hacienda Villeje, Plaza de la fuente, Portón de entrada, Capilla de San José), using the original full-size uploads, dark dots and arrows as on the live page.

- WordPress comment form dropped: it posted to `wp-comments-post.php` with Akismet and a "subscribe" checkbox, which a static site cannot handle. The page is the slider only.
- drop: "Publicar un comentario Recibir un email con cada nueva entrada. Este sitio usa Akismet para reducir el spam. Aprende cómo se procesan los datos de tus comentarios."
- Slider height is the window height on desktop and the window height minus 94 px under the 100 px mobile header, as measured on the live page; crossfade instead of the Qode carousel.

## /historia_de_la_hacienda/

Main content rebuilt (NL.7): the single blog post with the large photo, category line, title, text, thumbnail gallery with captions, and the sidebar (Recién publicado, Categories, Tags). Styles in `/assets/css/blog.css`.

- Comment form dropped (NL.7): the "Publicar un comentario" form posted to wp-comments-post.php, which a static site cannot answer, so the form, its two e-mail subscription check boxes and the Akismet notice are gone. The old live page had no visible comments.
- drop: "Publicar un comentario Recibir un email con los siguientes comentarios a esta entrada. Recibir un email con cada nueva entrada. Este sitio usa Akismet para reducir el spam. Aprende cómo se procesan los datos de tus comentarios."
- Gallery thumbnails linked to WordPress attachment pages (`?attachment_id=`), which do not exist in the rebuild. Each 150x150 thumbnail now links to the full-size photo file instead; captions and order are unchanged. There is no lightbox.
- Links inside the text pointing to old WordPress addresses (`?p=`, `?page_id=`, `?portfolio_page=`) now point to the matching rebuilt pages (/musica_maestro/, /la-casita-de-munecas/, /contacto/, /portfolio_page/boda_civil/).
- Sidebar: "Recién publicado" and "Categories" keep their text and links. The tag cloud shows the two tags as plain labels (the /tag/ archive pages are not part of the rebuild), and the tag "nińos" (live typo, n with a tilde accent) is spelled "niños".
- drop: "historia nińos"
- add: "historia niños"
- Gallery caption junk dropped: the live caption of the second photo ended with seven stray "<" characters.
- drop: "<<<<<<<"

## /la-casita-de-munecas/

Main content rebuilt (NL.7): the single blog post with the large photo, category line, title, text, thumbnail gallery with captions, and the sidebar (Recién publicado, Categories, Tags). Styles in `/assets/css/blog.css`.

- Comment form dropped (NL.7): the "Publicar un comentario" form posted to wp-comments-post.php, which a static site cannot answer, so the form, its two e-mail subscription check boxes and the Akismet notice are gone. The old live page had no visible comments.
- drop: "Publicar un comentario Recibir un email con los siguientes comentarios a esta entrada. Recibir un email con cada nueva entrada. Este sitio usa Akismet para reducir el spam. Aprende cómo se procesan los datos de tus comentarios."
- Gallery thumbnails linked to WordPress attachment pages (`?attachment_id=`), which do not exist in the rebuild. Each 150x150 thumbnail now links to the full-size photo file instead; captions and order are unchanged. There is no lightbox.
- Links inside the text pointing to old WordPress addresses (`?p=`, `?page_id=`, `?portfolio_page=`) now point to the matching rebuilt pages (/musica_maestro/, /la-casita-de-munecas/, /contacto/, /portfolio_page/boda_civil/).
- Sidebar: "Recién publicado" and "Categories" keep their text and links. The tag cloud shows the two tags as plain labels (the /tag/ archive pages are not part of the rebuild), and the tag "nińos" (live typo, n with a tilde accent) is spelled "niños".
- drop: "historia nińos"
- add: "historia niños"

## /lugares_con_encanto/

Main content rebuilt (NL.7): the single blog post with the large photo, category line, title, text, thumbnail gallery with captions, and the sidebar (Recién publicado, Categories, Tags). Styles in `/assets/css/blog.css`.

- Comment form dropped (NL.7): the "Publicar un comentario" form posted to wp-comments-post.php, which a static site cannot answer, so the form, its two e-mail subscription check boxes and the Akismet notice are gone. The old live page had no visible comments.
- drop: "Publicar un comentario Recibir un email con los siguientes comentarios a esta entrada. Recibir un email con cada nueva entrada. Este sitio usa Akismet para reducir el spam. Aprende cómo se procesan los datos de tus comentarios."
- Gallery thumbnails linked to WordPress attachment pages (`?attachment_id=`), which do not exist in the rebuild. Each 150x150 thumbnail now links to the full-size photo file instead; captions and order are unchanged. There is no lightbox.
- Links inside the text pointing to old WordPress addresses (`?p=`, `?page_id=`, `?portfolio_page=`) now point to the matching rebuilt pages (/musica_maestro/, /la-casita-de-munecas/, /contacto/, /portfolio_page/boda_civil/).
- Sidebar: "Recién publicado" and "Categories" keep their text and links. The tag cloud shows the two tags as plain labels (the /tag/ archive pages are not part of the rebuild), and the tag "nińos" (live typo, n with a tilde accent) is spelled "niños".
- drop: "historia nińos"
- add: "historia niños"

## /musica_maestro/

Main content rebuilt (NL.7): the single blog post with the large photo, category line, title, text, thumbnail gallery with captions, and the sidebar (Recién publicado, Categories, Tags). Styles in `/assets/css/blog.css`.

- Comment form dropped (NL.7): the "Publicar un comentario" form posted to wp-comments-post.php, which a static site cannot answer, so the form, its two e-mail subscription check boxes and the Akismet notice are gone. The old live page had no visible comments.
- drop: "Publicar un comentario Recibir un email con los siguientes comentarios a esta entrada. Recibir un email con cada nueva entrada. Este sitio usa Akismet para reducir el spam. Aprende cómo se procesan los datos de tus comentarios."
- Gallery thumbnails linked to WordPress attachment pages (`?attachment_id=`), which do not exist in the rebuild. Each 150x150 thumbnail now links to the full-size photo file instead; captions and order are unchanged. There is no lightbox.
- Links inside the text pointing to old WordPress addresses (`?p=`, `?page_id=`, `?portfolio_page=`) now point to the matching rebuilt pages (/musica_maestro/, /la-casita-de-munecas/, /contacto/, /portfolio_page/boda_civil/).
- Sidebar: "Recién publicado" and "Categories" keep their text and links. The tag cloud shows the two tags as plain labels (the /tag/ archive pages are not part of the rebuild), and the tag "nińos" (live typo, n with a tilde accent) is spelled "niños".
- drop: "historia nińos"
- add: "historia niños"

## /portfolio_page/boda_civil/

Main content rebuilt (NL.6): Eight photos in the original order, text, "Categoría" line and the previous arrow (to Boda Religiosa). Two columns (photos left, text right) as on the live page, one column under 600 px. Styles in `/assets/css/portfolio-page.css`, shared by the four event pages.

- The live page has no lightbox or slider (photos are plain stacked images), so none was added; the photos load lazily.
- Links in the text: "música de tu elección" now points to /musica_maestro/ (the live `?p=21786`) and "Ven a visitarnos" / "Solicita información" to /contacto/ (the live `?page_id=21738`), since the old query URLs no longer exist.
- Photos come from the upload archive at the same size the live page uses (800x800 or 800x600, one 1920x845); the live Jetpack photon copies are not used.
- The header search icon is dropped site-wide; the current menu item is highlighted, which the live page did not do on this page.

## /portfolio_page/boda_religiosa/

Main content rebuilt (NL.6): Nine photos in the original order, text, "Categoría" line and the next arrow (to Boda Civil). Two columns (photos left, text right) as on the live page, one column under 600 px. Styles in `/assets/css/portfolio-page.css`, shared by the four event pages.

- The live page has no lightbox or slider (photos are plain stacked images), so none was added; the photos load lazily.
- Links in the text: "música de tu elección" now points to /musica_maestro/ (the live `?p=21786`) and "Ven a visitarnos" / "Solicita información" to /contacto/ (the live `?page_id=21738`), since the old query URLs no longer exist.
- Photos come from the upload archive at the same size the live page uses (800x800 or 800x600, one 1920x845); the live Jetpack photon copies are not used.
- The header search icon is dropped site-wide; the current menu item is highlighted, which the live page did not do on this page.

## /portfolio_page/noche_de_gala/

Main content rebuilt (NL.6): Four photos, text, "Categoría" line. Two columns (photos left, text right) as on the live page, one column under 600 px. Styles in `/assets/css/portfolio-page.css`, shared by the four event pages.

- The live page has no lightbox or slider (photos are plain stacked images), so none was added; the photos load lazily.
- Links in the text: "música de tu elección" now points to /musica_maestro/ (the live `?p=21786`) and "Ven a visitarnos" / "Solicita información" to /contacto/ (the live `?page_id=21738`), since the old query URLs no longer exist.
- Photos come from the upload archive at the same size the live page uses (800x800 or 800x600, one 1920x845); the live Jetpack photon copies are not used.
- The header search icon is dropped site-wide; the current menu item is highlighted, which the live page did not do on this page.

## /portfolio_page/quinceanera/

Main content rebuilt (NL.6): Seven photos, text (page title "XV Años" as on the live page), "Categoría" line. Two columns (photos left, text right) as on the live page, one column under 600 px. Styles in `/assets/css/portfolio-page.css`, shared by the four event pages.

- The live page has no lightbox or slider (photos are plain stacked images), so none was added; the photos load lazily.
- Links in the text: "música de tu elección" now points to /musica_maestro/ (the live `?p=21786`) and "Ven a visitarnos" / "Solicita información" to /contacto/ (the live `?page_id=21738`), since the old query URLs no longer exist.
- Photos come from the upload archive at the same size the live page uses (800x800 or 800x600, one 1920x845); the live Jetpack photon copies are not used.
- The header search icon is dropped site-wide; the current menu item is highlighted, which the live page did not do on this page.

## /sugerencias/

Main content rebuilt (NL.7): the "Sugerencias" title band (blurred hacienda photo, as on /contacto/) and the card grid with the five posts (photo, date, title, excerpt). Cards use the original 550x498 crops. Styles in `/assets/css/blog.css`, layout script `/assets/js/masonry.js`.

- Masonry: the live grid was positioned by a theme script. The rebuild uses a 20-line script that puts each card in the shortest column (five columns above 1400 px, four up to 1400 px and three up to 1000 px, as the theme's masonry widths; one column at 783 px and below, as the live page showed at 768 px, although the theme stylesheet would allow two); without JavaScript the cards sit in a plain grid.
- The "Cargar más" infinite scroll button (empty and invisible on the live page, there is only one page of posts) is not included.
- Card links are root-relative.

## /category/sugerencias/

Main content rebuilt (NL.7): the "sugerencias" category listing with the title band, the large post cards (photo, date, "en Uncategorized", title, full text and gallery) and the sidebar (Recién publicado, Categories with the current category highlighted, Tags). Styles in `/assets/css/blog.css`.

- Like and comment counters dropped: each post ended with a comment count (always 0, linking to a comment form) and a "like" heart button whose counter was saved by a WordPress plugin script. Neither works on a static site.
- drop: "0 5 September 16, 2014"
- add: "September 16, 2014"
- drop: "0 1 September 2, 2014"
- add: "September 2, 2014"
- drop: "0 3 August 26, 2014"
- add: "August 26, 2014"
- drop: "0 0 August 8, 2014"
- add: "August 8, 2014"
- drop: "0 1 Recién publicado"
- add: "Recién publicado"
- Search widget ("Buscar") dropped, as the header search (see Site-wide), together with its hidden "Search for:" label.
- drop: "historia nińos Buscar Search for:"
- add: "historia niños"
- Gallery thumbnails, in-text links and the tag cloud follow the same rules as the single posts (thumbnails link to the full photo; old `?p=` links point to the rebuilt pages; tags are plain labels, "nińos" spelled "niños").
- Gallery caption junk dropped: seven stray "<" characters at the end of one caption of the history post.
- drop: "<<<<<<<"
- The first thumbnail of the history post was a broken image on the live listing (its alt text showed instead); the rebuild shows the photo.

## /category/la-hacienda/

Main content rebuilt (NL.7): the "la hacienda" category listing with the title band, the large post cards (photo, date, "en Uncategorized", title, full text and gallery) and the sidebar (Recién publicado, Categories with the current category highlighted, Tags). Styles in `/assets/css/blog.css`.

- Like and comment counters dropped: each post ended with a comment count (always 0, linking to a comment form) and a "like" heart button whose counter was saved by a WordPress plugin script. Neither works on a static site.
- drop: "0 5 September 16, 2014"
- add: "September 16, 2014"
- drop: "0 1 August 8, 2014"
- add: "August 8, 2014"
- drop: "0 1 Recién publicado"
- add: "Recién publicado"
- Search widget ("Buscar") dropped, as the header search (see Site-wide), together with its hidden "Search for:" label.
- drop: "historia nińos Buscar Search for:"
- add: "historia niños"
- Gallery thumbnails, in-text links and the tag cloud follow the same rules as the single posts (thumbnails link to the full photo; old `?p=` links point to the rebuilt pages; tags are plain labels, "nińos" spelled "niños").
- Gallery caption junk dropped: seven stray "<" characters at the end of one caption of the history post.
- drop: "<<<<<<<"
- The first thumbnail of the history post was a broken image on the live listing (its alt text showed instead); the rebuild shows the photo.

## /category/celebraciones_familiares/

Main content rebuilt (NL.7): the "celebraciones familiares" category listing with the title band, the large post cards (photo, date, "en Uncategorized", title, full text and gallery) and the sidebar (Recién publicado, Categories with the current category highlighted, Tags). Styles in `/assets/css/blog.css`.

- Like and comment counters dropped: each post ended with a comment count (always 0, linking to a comment form) and a "like" heart button whose counter was saved by a WordPress plugin script. Neither works on a static site.
- drop: "0 3 August 26, 2014"
- add: "August 26, 2014"
- drop: "0 0 Recién publicado"
- add: "Recién publicado"
- Search widget ("Buscar") dropped, as the header search (see Site-wide), together with its hidden "Search for:" label.
- drop: "historia nińos Buscar Search for:"
- add: "historia niños"
- Gallery thumbnails, in-text links and the tag cloud follow the same rules as the single posts (thumbnails link to the full photo; old `?p=` links point to the rebuilt pages; tags are plain labels, "nińos" spelled "niños").
- The first thumbnail of the history post was a broken image on the live listing (its alt text showed instead); the rebuild shows the photo.

## /category/bodas_aniversarios/

Main content rebuilt (NL.7): the "bodas y aniversarios" category listing with the title band, the large post cards (photo, date, "en Uncategorized", title, full text and gallery) and the sidebar (Recién publicado, Categories with the current category highlighted, Tags). Styles in `/assets/css/blog.css`.

- Like and comment counters dropped: each post ended with a comment count (always 0, linking to a comment form) and a "like" heart button whose counter was saved by a WordPress plugin script. Neither works on a static site.
- drop: "0 3 August 26, 2014"
- add: "August 26, 2014"
- drop: "0 0 Recién publicado"
- add: "Recién publicado"
- Search widget ("Buscar") dropped, as the header search (see Site-wide), together with its hidden "Search for:" label.
- drop: "historia nińos Buscar Search for:"
- add: "historia niños"
- Gallery thumbnails, in-text links and the tag cloud follow the same rules as the single posts (thumbnails link to the full photo; old `?p=` links point to the rebuilt pages; tags are plain labels, "nińos" spelled "niños").
- The first thumbnail of the history post was a broken image on the live listing (its alt text showed instead); the rebuild shows the photo.

## /page/2/

Main content rebuilt (NL.7): page 2 of the home blog listing. It is the home page (slider, three intro columns, filter, four feature cards) with the one portfolio card that did not fit on page 1, Noche de Gala (eventos profesionales). Same styles and scripts as `/`.

- The "ver más opciones" button is not shown (there is no page 3), as on the live page.
- Slider buttons, filter and the other deliberate home differences listed under `/` apply here too.

## Redirects (vercel.json, NL.7)

- /en/ redirects (permanent) to /entretenimiento/, as the live site does today.
- /tag/historia/ and /tag/ninos/ (the two tag archives the live sidebar linked to) redirect to /category/sugerencias/, which lists every post, instead of returning 404.
- Not redirected on purpose: /feed/ and `?p=` style links (out of scope).

## Owner tweaks (2026-12-26)
- Navigation links turn white on hover (and the current page shows white) on pages with the purple header bar. Pages whose header sits over a photo (home, the four portfolio pages) and the white bar after scrolling keep magenta, since white would vanish there.
- Homepage intro columns ("Organizamos", "Somos expertos en", "Abrimos nuestras puertas a") get a side gutter: 45px on desktop, 25px on tablet and phone.
