# haciendavilleje.com reference inventory (captured 2026-12-23)

Site: WordPress 5.1, Stockholm theme (Qode), Visual Composer, WPML (es default, en), Jetpack, Google Sitemap plugin. HTTP only. Slow server (page loads often take 30 s or more).

## URL set (urls.txt, 18)
The sitemap lists 13 URLs, and the 5 REST posts (lugares_con_encanto, historia_de_la_hacienda, musica_maestro, entretenimiento, la-casita-de-munecas) are already among those 13. So the unique real set is 13. To reach the 18 asked for, five listing pages linked from the site were added: category/sugerencias, category/la-hacienda, category/celebraciones_familiares, category/bodas_aniversarios, page/2. Other linked URLs not captured: tag/ninos, tag/historia, and ?lang=en English variants (WPML).

Slugs: index, contacto, entretenimiento, galeria-lugares-con-encanto, historia_de_la_hacienda, la-casita-de-munecas, lugares_con_encanto, musica_maestro, portfolio_page-boda_civil, portfolio_page-boda_religiosa, portfolio_page-noche_de_gala, portfolio_page-quinceanera, sugerencias, category-*, page-2.
HTML is the rendered DOM at 1280 px after scroll. Screenshots are full page at 375, 768, 1280, 1920.

## Menu
Top bar (main_menu, no submenus): INICIO, BODA CIVIL (links to the www. host), BODA RELIGIOSA, SUGERENCIAS, CONTACTO. A side/mobile menu "MENU" additionally lists XV AÑOS. A sidebar block "TEMAS DE INTERÉS" lists categories: bodas y aniversarios, celebraciones familiares, la hacienda, sugerencias. Language switcher in footer: Español / English (WPML). Menu inconsistency: XV AÑOS (portfolio_page/quinceanera) is missing from the main bar.

## Home (index)
Full-width auto-start carousel (q_slider, Qode "carousel slide", with preloader) with skrollable slide content: H2 "EL EVENTO DE TU VIDA". Then three feature rows: "Celebraciones inolvidables" (bodas, aniversarios, bautizos), "Fiestas familiares" (XV años), "Eventos profesionales" (noches de gala, conferencias, off-sites). Then a portfolio-style grid of cards: BODA CIVIL, BODA RELIGIOSA, XV AÑOS, plus blog cards LA CASITA DE MUÑECAS, ENTRETENIMIENTO PARA TODOS, ¡MÚSICA MAESTRO!. Footer: TWITTER "Mis tuits", FACEBOOK, PIDE INFORMACIÓN. /page/2/ repeats the home with blog paging.

## Other pages
- portfolio_page/* (boda_civil, boda_religiosa, quinceanera, noche_de_gala): H1 title, text, image set (11 to 16 images).
- galeria-lugares-con-encanto: image gallery (11 images). No prettyPhoto links or filter found in the rendered DOM; isotope and prettyPhoto scripts are loaded by the theme but the lightbox is not wired to anchors on the pages sampled. Needs a manual check in the rebuild.
- lugares_con_encanto, historia_de_la_hacienda, musica_maestro, entretenimiento, la-casita-de-munecas: blog posts (title, image, text, category/tag sidebar). Tags: ninos, historia.
- sugerencias: text page. category-*: blog listings with the same sidebar.

## Slider, gallery, lightbox, filter
Slider: Qode q_slider carousel on the home only. Lightbox: theme ships prettyPhoto (default_thumbnail.gif missing, 404). Filter: isotope present in scripts; a filter_holder exists only in the home markup; no visible filter links on the pages. Treat the rebuild as: one hero carousel, plain galleries, optional lightbox.

## Fonts and colors
Raleway (body and headings), Crete Round (H3 sub-headlines), Open Sans, Verdana fallback. Body background rgb(245,245,245), body text rgb(96,96,96), headings on image bands white, grey headings rgb(139,139,139) on light cards. Google Fonts files are in mirror/fonts.googleapis.com and fonts.gstatic.com.

## Form on /contacto/
POST to /contacto/. Fields: fname "Nombre *", lname "Apellidos *", email "Correo electrónico *", website "Cupón de descuento" (text), message (textarea) "Mensaje", submit "Enviar". Page also shows address (Hacienda Villejé s/n, Mavoro, Municipio de Jocotitlán, c.p. 50730, Estado de México), phones CEL (712) 130-7354 and DIRECTO (712) 122-0591, email informacion@haciendavilleje.com, a "VER MAPA" link and a Google Maps embed that fails ("This page can't load Google Maps correctly", no API key). Heading "WE'D LIKE TO HEAR FROM YOU / TELL US ABOUT YOUR PLANS".

## Broken or leftover
- Google Maps embed on /contacto/ errors (missing API key).
- Search form in the sidebar is a GET form on / with field s and placeholder "Resultados de búsqueda" (wrong text), no visible search box in the header.
- 404 assets (see mirror-failures.txt): uploads 0068-homepage.jpg, 0120-16014-Nuestra-boda-portfolio.jpg, 0130-16078-Nuestra-boda-portfolio.jpg, 0109–-blog.jpg, 0157-blog.jpg, 0215-14038-Rancho-de-los-Monter-portfolio.jpg (www host, referenced by pages); js_composer vc_lte_ie9.css; prettyPhoto default_thumbnail.gif.
- Mixed hosts: some links and images use www.haciendavilleje.com, others the bare host.
- Plugin leftovers: wpml-cms-nav, sitepress-multilingual-cms, jetpack, google-sitemap-plugin, js_composer. English variants use ?lang=en URLs.
- Social: Twitter "Mis tuits" block (Twitter embed is likely dead), Facebook link.
- Several pages carry an old date (2014 to 2015) and a "Nuestra boda / Rancho de los Monter" file naming that suggests reused stock.

## Mirror
mirror/ has the assets referenced by the 18 pages (CSS, JS, fonts, images, uploads at full size where a -WxH variant was referenced). Not rewritten for offline use; paths mirror the live host layout.
