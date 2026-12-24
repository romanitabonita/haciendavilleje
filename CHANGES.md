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

Main content not built yet (placeholder page with the shared header, side menu and footer only).

## /contacto/

Main content not built yet (placeholder page with the shared header, side menu and footer only).

## /entretenimiento/

Main content not built yet (placeholder page with the shared header, side menu and footer only).

## /galeria-lugares-con-encanto/

Main content not built yet (placeholder page with the shared header, side menu and footer only).

## /historia_de_la_hacienda/

Main content not built yet (placeholder page with the shared header, side menu and footer only).

## /la-casita-de-munecas/

Main content not built yet (placeholder page with the shared header, side menu and footer only).

## /lugares_con_encanto/

Main content not built yet (placeholder page with the shared header, side menu and footer only).

## /musica_maestro/

Main content not built yet (placeholder page with the shared header, side menu and footer only).

## /portfolio_page/boda_civil/

Main content not built yet (placeholder page with the shared header, side menu and footer only).

## /portfolio_page/boda_religiosa/

Main content not built yet (placeholder page with the shared header, side menu and footer only).

## /portfolio_page/noche_de_gala/

Main content not built yet (placeholder page with the shared header, side menu and footer only).

## /portfolio_page/quinceanera/

Main content not built yet (placeholder page with the shared header, side menu and footer only).

## /sugerencias/

Main content not built yet (placeholder page with the shared header, side menu and footer only).

## /category/sugerencias/

Main content not built yet (placeholder page with the shared header, side menu and footer only).

## /category/la-hacienda/

Main content not built yet (placeholder page with the shared header, side menu and footer only).

## /category/celebraciones_familiares/

Main content not built yet (placeholder page with the shared header, side menu and footer only).

## /category/bodas_aniversarios/

Main content not built yet (placeholder page with the shared header, side menu and footer only).

## /page/2/

Main content not built yet (placeholder page with the shared header, side menu and footer only).
