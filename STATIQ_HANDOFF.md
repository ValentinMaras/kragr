# kragr (vormals Muly, davor Statiq) — Übergabe für neuen Chat (calc v0.11.29 · ref v0.3.88 · size v0.7.10 · projekt v0.1.25 · rechtliches v0.1.17 · Startseite; sichtbar: Schnittkräfte · Bemessung · Wissen · Rechenblätter)

## Merkliste — nächste Schritte (mit Valentin abgestimmt, Stand 17.11.2026)
- Schnittkräfte: Lasten in der Skizze antippen (Lastknöpfe unter der Skizze, neue Einzellast per Tipp auf den Träger) auch bei Durchlaufträger und Rahmen — bisher nur Einfeld- und Kragträger (`K4GEO`). Vorgemerkt am 17.11.2026.
- Wissen: Durchstanzen, Kriechen ausbauen.
- Schubwand: Werte nach NA nur mit frei zugänglicher Quelle.
- PDF durchsuchbar (Text statt Bild) — vor Umsetzung Vorschlag zeigen.
- Gemeinsamen Code der Apps in eigene Dateien auslagern — vor Umsetzung Vorschlag zeigen.

## Dateien
- `index.html` — Startseite der Suite (Module calc, size, ref)
- `calc.html` — Schnittgrößen-App (kragr·calc v0.11.13, sichtbar „Schnittkräfte“, DE/EN/FR/ES)
- `projekt.html` — „Rechenblätter“: Liste aller gespeicherten Berechnungen aus calc und size, Bericht/PDF, Öffnen, Umbenennen, Löschen, Datei (kragr·projekt v0.1.25; bis v0.1.23 „Projekte“ mit Positionen)
- `ref.html` — Nachschlagewerk (kragr·ref v0.3.88, sichtbar „Wissen“, vollständig auf Englisch, Französisch und Spanisch)
- `size.html` — Bemessung (kragr·size v0.7.10, sichtbar „Bemessung“, Beta: DE/EN/FR/ES, Pakete A–C mit 27 neuen Nachweisen, Abhilfe bei nicht erfüllten Nachweisen, vollständig auf Englisch, Bauphysik neu, dazu Wasserbau, Mauerwerk und Grundbau; Stahlbeton inkl. Stützen und Durchstanzen, Stahl inkl. Anschlüsse, Schweißnähte und Stützenfuß, Holz inkl. Verbindungen)
- `rechtliches.html` — Impressum (Platzhalter in eckigen Klammern), Haftung, Normen und Quellen, Datenschutz, Lizenzen; DE/EN/FR/ES (kragr·rechtliches v0.1.17)
- `manifest.json`, `sw.js`, `icons/` — Installierbare Web-App (PWA): Manifest, Service Worker für Offline-Betrieb, App-Symbole (192, 512, maskable 512, Apple 180, Favicon 32)
- `lang/` — Sprachdateien `size.en.js`, `size.fr.js`, `size.es.js`, `ref.en.js`, `ref.fr.js`, `ref.es.js` (müssen neben den HTML-Dateien liegen)
- `fonts/` — Figtree (Text), JetBrains Mono (Zahlen/Formeln) und Inter (nur griechische Buchstaben, unter dem Namen Figtree) als woff2 mit `fonts.css` und OFL-Lizenzen (muss neben den HTML-Dateien liegen)
- `statiq-tests/` — alle Tests, `python3 statiq-tests/run_all.py`

**Versionierung (Wunsch von Valentin):** in kleinen Schritten weiterzählen (0.8.1 → 0.8.2 …).
Einen Sprung auf die nächste Nebenversion (0.9) gibt es nur bei größeren neuen Funktionen (neues Tragsystem, neues Modul). Nicht zu schnell Richtung 1.0.
**Wichtig (Valentin, size 0.5.5):** v1.0 ist die finale Version. Neue Inhalte, auch ganze neue Bereiche, zählen nur die letzte Stelle hoch (0.5.5 → 0.5.6 …). Die mittlere Stelle nur nach Absprache. size wurde deshalb von 0.9.1 auf 0.5.5 zurückgesetzt.
Versionsnummer steht in `STATIQ_VERSION` und an 8 Stellen im HTML (Kopfzeile, Fußnoten).

---

## Statiq·size v0.4.0 — Druckbewehrung, Zugkraftdeckung, Stahlbetonstütze

- **Druckbewehrung** (nur Typ Balken/Rechteck): bei μ > μ_lim wird der Beton bis ξ_lim = 0,45 ausgenutzt (M_Rd,lim), das Restmoment ΔM über A_s2 (σ_s2 aus ε_s2 = 3,5‰·(x−d2)/x) und zusätzliches A_s1 mit Hebel d − d2. Neue Felder `in-n2`/`in-ds2` („Feld oben“, Klasse `dz-only`), Automatik über `topDruck()`. `res.DZ`, Abbildung zeigt F_s2. Bei Platte/Unterzug weiterhin Hinweis „Querschnitt vergrößern“.
- **Zugkraftdeckung und Staffelung** (Info-Zeile `zkd`): nur Balken/Unterzug, Einfeldträger (K = 1,0, kein Stützmoment), Gleichlast, ohne Druckbewehrung. Versatzmaß a_l = z·cot θ/2, die Hälfte der Stäbe (mind. 2 durchlaufend) endet bei x_E − l_bd (l_bd mit σ_sd = f_yd). Zugkraftdeckungsbild als SVG im Rechenschritt.
- **Stahlbetonstütze** (Typ `stuetze`, eigener Eingabeblock `#beton-stuetze`, Felder `su-*`): Modellstützenverfahren mit Nennkrümmung (5.8.8): λ_lim nach NA (25 bzw. 16/√n), M_0e = max(0,6·M02 + 0,4·M01; 0,4·M02), e_i = θ_i·l0/2 (α_h = 2/√l ≤ 1), e2 = K_r·K_φ·ε_yd/(0,45·d)·l0²/10, M_Ed ≥ M02 + N·e_i und ≥ N·max(h/30; 20 mm). Querschnitt: Dehnungsebenen-Integration (`stuetzeQS`, Parabel-Rechteck, B500 bilinear, symmetrische Bewehrung in zwei Lagen), A_s,tot,erf per Bisektion mit K_r(A_s). Interaktionsdiagramm (`figInteraktion`), Ansicht des Ersatzstabs mit Knickfigur (`figStuetze`). Bewehrungsregeln NA 9.5.2/9.5.3. Bericht `buildReportStuetze`.
- Tests: `test_size_beton2.py` (17, Sollwerte unabhängig in Python: Streifenmodell für M_Rd(N), Bisektion für A_s,erf, numerischer Endpunkt E).
- Offen in size/Stahlbeton: schiefe Biegung bei Stützen, Querkraft Stütze, Zugkraftdeckung für Durchlaufträger/Einzellasten (Durchstanzen erledigt in v0.6.0).

## Statiq·size v0.3.1 — Kräfte in den Abbildungen, kleinschrittige Nachweise

- **Rechenschritte:** Jede Zeile in `steps`, die mit `H('…')` (= `'§…'`) beginnt, ist eine nummerierte Schrittüberschrift in Worten (was und warum). Die folgenden Zeilen sind die Formeln mit Zahlen. `stepsHtml(S)` rendert das, auch im Bericht. Zusammengefasste „ · “-Zeilen wurden in einzelne Zeilen getrennt. Für alle Module (Beton, Stahl, Anschluss, Holz).
- **Abbildungen mit Kräften:** orange = Einwirkungen (`C_EW`), blau = innere Kräfte (`C_IN`). Helfer: `svgArrow` (auch Doppelpfeil = Momentenvektor), `svgPunkt` (⊙ Zug / ⊗ Druck senkrecht zur Ebene), `svgBogen` (Drehpfeil), `figLegend` (HTML-Legende unter dem SVG mit Werten).
  - Stahlbeton: Querschnitt mit Druckzone und Nulllinie, daneben „Ansicht am Schnitt“ mit M (Drehpfeil, Zug unten), V, F_cd, F_sd und z. Eigener Maßstab für die Ansicht (dünne Platten). `nachweise` liefert dazu `BI = {x, z, Fc}`.
  - Stahl: M_y/M_z als Momentenvektoren, V_z, N (⊙/⊗), Torsion als Drehpfeil, F_Ed auf dem Obergurt. `figProfil(P, K, I)`.
  - Anschluss: Kraft je Schraube als Pfeil, N als ⊙. Holz: M_y, V_z, N, Auflagerkraft. `figHolz(I, h)`.
- Tests mit Textabgleich angepasst (Stütze A_s,erf, w_k Stütze, χ_LT,mod, k_F, F_w,Rd).

## Statiq·size v0.3.0 — Stahl erweitert, Anschlüsse, Holz
Nebenversion erhöht (neuer Werkstoff Holz). Werkstoffumschalter Stahlbeton | Stahl | Holz; im Stahlteil Unterumschalter Träger/Stütze | Anschluss (`STMODE`). Info-Zeilen (`info:true`) erscheinen ohne Ausnutzung und zählen nicht zur größten Ausnutzung.
### Stahlträger
- **Klasse 4** (`effektiv`, EN 1993-1-5, 4.4): A_eff für reinen Druck (Steg ψ = 1, Gurte k_σ = 0,43), W_eff,y für reine Biegung iterativ (ψ, k_σ nach Tab. 4.1, Loch zwischen b_e1 und b_c − b_e2, Schwerpunktverschiebung); Querschnitt nach 6.44 (e_N = 0), Stabilität mit A_eff/W_eff und λ̄·√(A_eff/A). Geprüft gegen unabhängige Gitter-Integration (synthetisches Profil h/t_w = 160): Abweichung < 0,3 %
- **Biegung um z**: W_pl,z/W_el,z, Querschnitt (6.41) mit α = 2, β = 5n ≥ 1, M_N,z; Klasse 3/4 elastisch; Stabilität mit k_zz, k_yz (Anhang B), C_mz = C_my angenommen
- **Torsion** (`torsion`): gabelgelagerter Einfeldträger, Einzeltorsionsmoment in Feldmitte oder Streckentorsion, geschlossene Lösung (T_t, T_w, Bimoment B); Spannungen σ_w, τ_t, τ_w; elastischer Nachweis. Gegen Differenzenverfahren der Torsions-DGL geprüft (B, T_t identisch auf 3 Stellen)
- **Lasteinleitung** (`lasteinleitung`, EN 1993-1-5, 6): Typ a (Feld, k_F = 6) und Typ c (Trägerende, k_F = 2 + 6(s_s + c)/h_w ≤ 6, l_y = min(6.10, 6.11, 6.12)), m₂ abhängig von λ̄_F, Interaktion η₂ + 0,8η₁ ≤ 1,4
### Anschlüsse (EN 1993-1-8)
- Schrauben M12–M30, 4.6/5.6/8.8/10.9, Schraubenbild n₁ × n₂, ein-/zweischnittig, Gewinde/Schaft in der Scherfuge, d₀ normales Lochspiel
- Rand-/Lochabstände (Tab. 3.3), Abscheren, Lochleibung je Schraubenposition (End-/Randschrauben), Gruppenregel 3.7, Zug und Interaktion (Tab. 3.4), Kehlnaht vereinfachtes Verfahren mit β_w, Mindestdicke √t_max − 0,5 und Mindestlänge
### Holz (EC5 mit NA)
- Vollholz C14–C50, BSH GL20h–GL32c (Tabellen aus ref), k_mod (NKL, KLED), γ_M = 1,3, k_h
- Biegung, Schub (k_cr = 2,0/f_v,k bzw. 2,5/f_v,k), Auflagerpressung (l + 30 mm, k_c,90 1,5/1,75), Kippen (l_ef nach EN Tab. 6.1 mit +2h/−0,5h, σ_m,crit = 0,78·b²·E_0,05/(h·l_ef), k_crit), Knicken mit Biegung (6.23/6.24, β_c 0,2/0,1, k_m = 0,7) und mit Kippen (6.35), Durchbiegung w_inst, w_fin, w_net,fin mit k_def 0,6/0,8/2,0
- automatische Höhe (Vollholz 100–280 mm, BSH ab 120 mm in 40-mm-Schritten)
- Quellen: KIT-Zusammenfassung Holzbau, Leporello FH Bielefeld (k_cr, k_c,90, k_def, Grenzwerte)
### Tests
- `test_size_import.py` (14): calc → size für alle vier Systeme und alle Baustoffe, Hinweise
- `test_calc_cont.py` (11): Durchlaufträger mit Einspannung, Kragarmen, Gerberträger, EI je Feld, Einzelmomenten, Mechanismus
- `test_size_beton2.py` (17): Druckbewehrung, Staffelung, Stütze (λ, e2, M_Rd(N), A_s,erf, Kriechen, gedrungen, Bericht)
- `test_size_ext.py` (19): Torsion gegen Differenzenverfahren, W_eff gegen Gitter-Integration, A_eff, (6.41), Lasteinleitung Typ c, Schrauben 2×2 mit Zug, Abstände, Kehlnaht, Kippen BSH, Knicken C24, automatische Holzhöhe, Positionen und Berichte
- **Nicht online bestätigt:** l_y-Formeln 6.11/6.12 für Typ c (aus Sekundärquelle, teils unleserlich), l_ef-Tabelle 6.1 (NA erlaubt genaueres Verfahren), d₀ für M12 (+1 mm)
- Offen: V_y, Schubbeulen, Steifen, Torsion + BDK, Blockversagen/Nettoquerschnitt, Momentenanschlüsse, Holz: Querzug, Ausklinkungen, Verbindungsmittel, Brand, Schwingungen

## Statiq·size v0.2.0 — Stahlteil (EC3)
Nebenversion erhöht, weil ein neuer Werkstoff dazukommt. Umschalter „Stahlbeton | Stahl“ über den Eingaben (`MAT`, `setMat`, `showMat`); gemeinsame Ausgabe über `renderOut`, Bericht über `buildReportStahl`/`reportChecks`.
- Profile: 52 Walzprofile IPE/HEA/HEB (Tabelle aus ref kopiert), Stahlsorten S235–S460; `profil()` ergänzt I_T (Herstellerformel mit Ausrundung, Abweichung zu Tabellenwerten ≤ 3 %), I_w = t_f·b³·(h − t_f)²/24 (exakt wie Tabellen), A_vz mit η = 1,0
- **Querschnittsklassifizierung** (`klasse`, Tab. 5.2): Gurt 9ε/10ε/14ε, Steg unter N + M über α (plastisch) und ψ (elastisch); Klasse 4 wird erkannt und als „nicht enthalten“ gemeldet
- **Querschnitt**: N_pl, V_pl,z, M_c (W_pl bzw. W_el), Abminderung bei V > 0,5·V_pl (6.30), M_N,y,Rd (6.36), Klasse 3 elastisch, Schubbeulen-Grenze 72ε
- **Biegeknicken**: Knicklinien nach h/b (S460 a0/a), γ_M1 = 1,1; Knicklänge z aus dem Abstand der seitlichen Halterungen
- **Biegedrillknicken**: M_cr mit C₁, C₂ nach NCCI SN003 (Gleichlast 1,127/0,454, Einzellast 1,348/0,630, linear aus Tabelle), z_g aus Lastangriff; χ_LT nach 6.3.2.3 (λ_LT,0 = 0,4, β = 0,75, Linie b/c nach h/b) mit f und k_c; L_LT = 0 → gehalten
- **Interaktion** (6.3.3, Anhang B): k_yy, k_zy nach Tab. B.2 (torsionsweich) bzw. B.1 (gehalten), C_m nach Momentenverlauf
- **Durchbiegung** aus M_y,k mit c = 5/48, 1/12, 1/8 bzw. (1 + ψ)/16
- Automatische Profilwahl: leichtestes Profil der Reihe mit allen Nachweisen
- Positionen speichern auch Stahl; Neuladen bleibt im gewählten Werkstoff
- Tests: `test_size_stahl.py` (18), Sollwerte unabhängig in Python (M_cr, χ_LT, χ, k_yy/k_zy, Klassifizierung mit N, Querkraftabminderung, Auto-Profil)
- Geprüft online: γ_M1 = 1,1 und λ_LT,0 ≤ 0,4 im NA (LBV Brandenburg), C₁/C₂ (NCCI SN003), I_w/I_T gegen Profiltabellen
- Offen: Klasse 4, schiefe Biegung, Torsion, Stegkrüppeln, Anschlüsse, Holz

## Statiq·size v0.1.2 — Optimierung
- **Rissbreite über der Stütze** (`riss_st`): neue Eingabe |M_qp,Stütze|, Zustand II mit Druckzone b bzw. b_w, ρ_p,eff mit b_eff,Stütze beim Unterzug; obere Bewehrung wird automatisch auch nach Rissbreite gewählt
- **Indirekte Lagerung** (Unterzug auf Unterzug): l_bd,ind = max(α₁·l_b,rqd; 0,3·α₁·l_b,rqd; 10·Ø; 100 mm) ohne ⅔-Faktor, verfügbare Länge = Breite des stützenden Trägers − c_nom, Aufhängebewehrung A_s,h = V_Ed/f_yd
- **Positionen**: speichern (Bezeichnung = Name, gleicher Name überschreibt), laden, löschen mit Bestätigung ohne Pop-up; `localStorage` `statiq-size-positionen`
- Unterzug: Feldart setzt K für l/d automatisch (Einfeld 1,0 / Endfeld 1,3 / Innenfeld 1,5)
- Mobil: Ergebnis-Kurzinfo unter der Kopfzeile, Tipp springt zum Ergebnis
- Rechenzeit einer Auswertung mit automatischer Bewehrungswahl (Unterzug mit Stütze) ≈ 60 ms
- Tests: `test_size.py` jetzt 37

## Statiq·size v0.1.1 — Unterzug als Plattenbalken, Stütze, Endauflager
Valentins Frage: „Unterzug oder Plattenbalken?“ → Unterzug ist das Bauteil, Plattenbalken das Rechenmodell im Feld (Platte als Druckgurt); über der Stütze liegt die Platte in der Zugzone → Rechteck mit b_w.
- Neuer Bauteiltyp **Unterzug**: Eingaben h_f, b₁, b₂, Feldart (l₀ = 1,0/0,85/0,70·l); `beffCalc` nach 5.3.2.1
- Feldbiegung für beliebige Breite b(y) über Faserintegration (`biegeQS`, Parabel-Rechteck, gleiche Dehnungszustände wie `biegeState`, mit Memo); erkennt Nulllinie in Platte/Steg. Unabhängig in Python geprüft (Suche über x): Abweichung < 0,01 %
- A_s,min aus Rissmoment des T-Querschnitts (`tSection`)
- **Stützmoment** (alle Bauteiltypen, Betrag): Rechteck mit b bzw. b_w, obere Bewehrung; Unterzug: über b_eff,Stütze (l₀ ≈ 0,3·l bei gleichen Stützweiten) verteilt; Hinweis ¼ Feldbewehrung am Zwischenauflager
- **Gurtanschluss** (6.2.4): F_ca aus Faserintegration, Δx = l₀/4, ΔF_d = 0,75·F_ca (Gleichlast), cot θ_f = 1,2, v_Rd,max = ν₁·f_cd·sin θ_f·cos θ_f, Grenze 0,4·f_ctd, a_sf
- **Endauflager** (alle Typen, abschaltbar): F_Ed = V_Ed·cot θ/2 (Balken) bzw. V_Ed·d/z (Platte, a_l = d), l_bd,dir = max(⅔·α₁·l_b,rqd; 0,3·α₁·l_b,rqd; 6,7·Ø; 100 mm), vorhandene Länge t − c_nom
- Rissbreite Zustand II mit b(y) (`rissbreiteQS`), ρ_p,eff mit b_w; unabhängig geprüft
- Bügelwahl: erst Abstände ≥ 15 cm mit allen Ø, dann engere
- Tests: `test_size.py` jetzt 30
- **Nicht online bestätigt:** ⅔-Faktor und 6,7·Ø bei direkter Lagerung (aus Sekundärquelle), Faktor 0,75 für ΔF_d (Annahme Gleichlast)
- Offen: Zugkraftdeckung/Staffelung, Druckbewehrung, Mehrsprachigkeit

## Statiq·size v0.1.0 — erstes Modul: Stahlbeton (Beta)
Entscheidungen von Valentin: Start mit Stahlbeton; Schnittgrößen **nur von Hand** (keine Übernahme aus calc); Ergebnis = Nachweise **und** Druckbericht.
- Eine Seite `size.html`, links Eingaben, rechts Ergebnis (Übersicht mit Ausnutzungsbalken), Querschnittsbild, Nachweise mit allen Zwischenschritten
- Bauteile: Rechteckbalken (zweischnittige Bügel, Längsbewehrung einlagig) und Platte (1 m Streifen, ohne Querkraftbewehrung)
- Nachweise (`nachweise(I, R)` → Liste `C` mit `eta`, `ok`, `steps`, `note`): Betondeckung/Nutzhöhe/Mindestfestigkeit · Biegung (ω-Verfahren, A_s,min, 0,08·A_c) · Stababstände (lichter Abstand, s_max Platte) · Querkraft (V_Rd,c, V_Rd,max, a_sw, ρ_w,min, s_max nach Tab. NA.9.1) · Rissbreite (direkt, optional Mindestbewehrung für Zwang mit f_ct,eff ≥ 3,0) · Biegeschlankheit
- Automatische Bewehrungswahl (`autoBewehrung`, `stirrups`): kleinste Fläche, die Biegung, Stababstände und Rissbreite erfüllt; Bügel kleinster Ø, größter Abstand
- Bericht: `buildReport()` aus dem letzten Ergebnis, eigene Druckansicht (`@media print`), „Drucken / als PDF speichern“
- Eingaben werden im Browser gemerkt (`localStorage`, Schlüssel `statiq-size-v1`, mit try/catch)
- Normdaten und Formeln sind aus ref **kopiert** (BETON, EXPO, deckung, Parabel-Rechteck, querkraft, rissbreite) — bei Änderungen beide Dateien anpassen (später gemeinsames Modul)
- Startseite: size-Karte verlinkt, Badge „BETA“, neue Beschreibung und Tags in 4 Sprachen; Fußzeile mit size-Version
- Tests: `test_size.py` (20, Playwright), Sollwerte unabhängig in Python (ω numerisch integriert, Querkraft, Rissbreite Zustand II)
- **Noch nicht enthalten:** Druckbewehrung, Plattenbalken, Stützmomente/Durchlaufträger (nur Feld), Verankerung und Zugkraftdeckung, Torsion, Brandschutz, Speichern mehrerer Positionen, Mehrsprachigkeit (nur Deutsch), Stahl und Holz

## Statiq·ref v0.3.1 — Stahlbeton erweitert, ref auf der Startseite freigeschaltet
- **Startseite:** ref-Karte ist verlinkt (LIVE, `badge-live-2`) und steht vor size; Rückfall-Animation für `.module-card`; Tag „Concrete EC2“ auch im statischen HTML; Untertitel um Eurocode 7 ergänzt
- **Druckbewehrung** im Biegerechner (`biegeDruck`): ξ = 0,45 fest, σ_s2 aus ε_s2, Prüfung 0,08·A_c. Kontrolle von Hand: 30/60, C30/37, 600 kNm → A_s1 30,09 / A_s2 6,59 cm²
- **Plattenbalken** (`beffCalc`, `updatePlattenbalken`): b_eff nach 5.3.2.1, Nulllinie in Platte → ω-Verfahren mit b_eff, sonst Näherung z = d − h_f/2 mit σ_cd-Kontrolle und Hinweis bei b_eff/b_w < 5
- **Durchstanzen** (`durchstanzen`): NA-Werte geprüft (C_Rd,c = 0,18/γ_c, Abminderung u₀/d < 4 bei Innenstützen, β 1,10/1,40/1,50/1,35/1,20, v_Rd,max = 1,4·v_Rd,c, ρ_l ≤ min(0,02; 0,5 f_cd/f_yd)); Rand- und Eckstützen mit verkürztem u₁
- **Stützen** (neues Kapitel): Schlankheit (λ_lim nach NA geprüft), Nennkrümmung (K₁, e_i, e₀ ≥ h/30 bzw. 20 mm), Querschnittsbemessung symmetrisch bewehrt über Dehnungsebenen (`ebene`, `querschnittNM`, `stuetzeAs`). Gegen eine unabhängige Python-Implementierung geprüft (3 Fälle, Abweichung < 0,1 %); konstruktive Regeln 9.5
- **Rissbreite:** w_max Tab. 7.1DE, Mindestbewehrung, Grenzdurchmesser Ø* = w_k·3,48·10⁶/σ_s² (Tab. 7.2DE), direkte Berechnung mit s_r,max = Ø/(3,6·ρ_p,eff) nach NA; Rechner `rissbreite` (Zustand II linear-elastisch, von Hand nachgerechnet)
- **Nicht einzeln online bestätigt:** Tab. 7.1DE-Zeilen für XD/XS, Bügelabstände Stützen (12·Ø/300 mm, × 0,6), K₁-Formel, l₀-Werte Plattenbalken (aus EN-Bild 5.2)
- Tests: `test_ref.py` jetzt 67

## Statiq·ref v0.3.0 — Fach Stahlbeton, Sohlwiderstand
### Neues Fach Stahlbeton (EC2), 8 Themen
- Baustoffe: Beton Tab. 3.1 (`BETON`, gegen Formeln f_ctm = 0,3·f_ck^(2/3), E_cm = 22·(f_cm/10)^0,3 geprüft), f_cd mit α_cc = 0,85; Betonstahl B500A/B, f_yd, γ_c/γ_s
- Dauerhaftigkeit: Expositionsklassen XC/XD/XS (`EXPO`) mit c_min,dur, Δc_dur,γ, Δc_dev nach Tab. 4.4DE, Mindestfestigkeit; Rechner `updateDeckung`
- Biegung: ω-Tabelle wird live aus dem Parabel-Rechteck-Diagramm gerechnet (`biegeAusMu`, ε_s ≤ 25 ‰, horizontaler Stahlast). Unabhängig per numerischer Integration geprüft; stimmt mit Literaturtafeln überein (μ 0,10/0,20/0,25 → ω 0,1057/0,2263/0,2946). Rechner mit A_s,min aus Rissmoment und Stabvorschlag
- Querkraft: V_Rd,c (inkl. v_min, κ₁ zwischen d = 600 und 800 mm interpoliert), V_Rd,max, a_sw, ρ_w,min, z nach NA, Bügelabstände Tab. NA.9.1; Rechner `updateQuerkraft`
- Bewehrung: A_s-Tabellen (n Stäbe, je Meter), Plattenregeln; Verankerung f_bd/l_b,rqd-Tabelle und Rechner `updateVerankerung`
- Gebrauchstauglichkeit: Biegeschlankheit K·35 und K²·150/l, Rechner `updateSchlank`
- Abbildung `figBiegung` (Querschnitt, Dehnung, Spannungsblock)
### Sohlwiderstand (Grundbau › Flachgründungen)
- Tabellen DIN 1054 A 6.1, A 6.2 (nichtbindig) und A 6.5–A 6.8 (bindig) in `SOHL_NB`/`SOHL_B`, Voraussetzungen, Erhöhungen/Abminderungen, Rechner `sohlBerechne`/`updateSohl` mit Interpolation
- Werte = 1,4 × zul. σ der DIN 1054:2005. Geprüft gegen Baugrundgutachten (gemischtkörnig steif 210/250/310/350, tonig-schluffig steif 170/200/220/250; Regeln +20 % Rechteck, −10 %/m für b 2–5 m, +1,4 × Entlastung für d > 2 m) und Programmbeispiel (nichtbindig d = b = 1 m: 520; bindig steif Streifen 250 / Rechteck 300). **Halbfeste/feste Zeilen und Ton-Tabelle nicht einzeln online bestätigt.**
### Sonstiges
- `textTable` bricht lange Texte in hinteren Spalten automatisch um (Klasse `text-table`), statt waagerecht zu scrollen
- `deNum` rundet Halbwerte korrekt (1,575 → 1,58)
- Startseite: Tag „Stahlbeton EC2“ in allen vier Sprachen; `FAECHER_SOON` ist leer
- Tests: `test_ref.py` jetzt 55

## Statiq·ref v0.2.1 — Werte ergänzt und geprüft
- **Nutzlasten:** vollständige Tab. 6.1DE (22 Kategorien A1 … Z mit Beispielen), A2 ohne Q_k (vorher fälschlich 1,0), Fußnote A3 (−0,5 kN/m² für Weiterleitung), Kat. H (Q_k = 1,0) und F (3,5 kN/m² / 20 kN), Beispiel Trennwandzuschlag
- **ψ-Beiwerte:** „Sonstige Einwirkungen 0,8 / 0,7 / 0,5“ ergänzt, Erklärung ψ₀/ψ₁/ψ₂ mit Zahlenbeispiel
- **Kombinationen:** EQU-Beiwerte (1,10 / 0,90) ergänzt
- **Eigenlasten:** 22 Wichten (Datenarray `WICHTEN`), Putz/Estrich je cm, Ausbau-Pauschalwerte, neuer Rechner **Deckenaufbau** (`updateAufbau`, 4 Schichten)
- **Nägel:** Einschlagtiefe Abscheren nach NA vereinfacht (9d voll, 4d … 9d × t/9d, < 4d zählt nicht), Herausziehen nach EN 8.3.2(7) (glatt 8d/12d, Sondernagel 6d/8d mit Abminderungsfaktoren), Mindestholzdicke 8.3.1.2(6), neuer Rechner `updateNagel`
- **Bodenkennwerte:** Spalten E_s und k, Kies und Ton halbfest ergänzt, Lagerungsdichte/Konsistenz mit I_c
- **Grundbruch:** Teilsicherheitsbeiwerte DIN 1054 Tab. A 2.1/A 2.3 (BS-P/T/A)
- Quellen: Mauerwerksbau-Lehre (Tab. 6.1DE, Putzlasten), xlstatik (6.1DE/6.10DE), KIT-Zusammenfassung Holzbau (9d/4d), EN 1995-1-1 Text 8.3.2; Wichten aus EN 1991-1-1 Anhang A bzw. EN 338/EN 14080 (ρ_mean · g), Bodenwerte als Größenordnungen (Abgleich mit einem echten Baugrundgutachten)
- **Nicht online gegengeprüft:** Bodenkennwerte (nur Plausibilität), Kat. F Q_k, einige Wichten (Gussasphalt, Mineralwolle)
- Tests: `test_ref.py` jetzt 37 (+8: Deckenaufbau, Nagelrechner, 22 Nutzlastkategorien, ψ)

## Statiq·ref v0.2.0 — neue Fächer

Neue Nebenversion, weil fünf Fächer dazukommen (Versionsregel: 0.x-Sprung nur bei größeren neuen Funktionen).
45 Themen insgesamt (vorher 12). Reihenfolge auf der Startseite: Baustatik, Lastannahmen, Stahlbau, Holzbau, Grundbau, Mathematik; Stahlbeton (EC2) „in Vorbereitung“.

| Fach | Kapitel / Themen | Rechner, Abbildungen |
|---|---|---|
| **Baustatik** | Lager und Gelenke, Statische Bestimmtheit, Schnittgrößen/Vorzeichen · Balkentafeln (Einfeldträger, Kragarm, eingespannte Träger, Durchlaufträger) · Querschnittswerte + Steiner (Beispiel T-Querschnitt), Spannungen, Euler · Arbeitssatz, Koppeltafel (mit Beispiel 5qL⁴/384EI) | Rechteck-Rechner · SVG Lagersymbole |
| **Lastannahmen** | Kombinationen GZT/GZG (EC0), ψ-Beiwerte (NA) · Wichten, Nutzlasten (Auszug Tab. 6.1DE), Schnee (Zonen-Formeln NA, μ₁), Wind (vereinfachte q nach NA, c_pe,10 Wände) | Schnee- und Wind-Rechner |
| **Stahlbau** | Stahlsorten, Kennwerte, γM (NA) · Walzprofile IPE 80–600, HEA/HEB 100–500 (Filter) · Querschnittsklassen, Widerstände · Biegeknicken (χ, Knicklinien) | Knick-Rechner (Profil, Stahl, L_cr, Achse → N_b,Rd) · SVG I-Profil |
| **Grundbau** | Bodenkennwerte (Anhaltswerte, deutlich als solche gekennzeichnet), Setzungen · Erddruckbeiwerte + Verteilung · Sohldruck/Kernweiten, Grundbruch DIN 4017 (N-Tabelle), Gleiten | Erddruck-Rechner · SVG Stützwand |
| **Mathematik** | Trigonometrie, Flächen und Schwerpunkte · Ableitungen/Integrale, DGL der Biegelinie · Gleichungen/LGS, Einheiten (mit typischem Fehlerbeispiel) | SVG Dreieck |

### Geprüft / Quellen
- **Walzprofile:** aus Nennmaßen (h, b, t_w, t_f, r) mit Herstellerformeln berechnet; Abgleich mit veröffentlichten Werten für 14 Profile: max. 0,26 % Abweichung (Rundung). W_pl stichprobenartig geprüft
- **Wind:** vereinfachte Geschwindigkeitsdrücke gegen Herstellerunterlage (DIN 1055-4 = NA-Werte) bestätigt
- **Schnee:** Mindestwerte, Zone-2-Formel und +25 % für 1a/2a bestätigt; Zone 1 und 3 nach demselben Aufbau
- **Grundbruch:** N-Beiwerte gerechnet, stimmen mit DIN-4017-Tabellenwerten (φ = 30°: 18,4/30,1/10,0)
- **Nicht online prüfbar (Stichprobe gegen Norm empfohlen):** Nutzlasten-Tabelle (nur gängige Kategorien aufgenommen), ψ-Tabelle, Wichten, Bodenkennwerte (als Anhaltswerte gekennzeichnet)

### Navigation
- Logo „statiq“ führt jetzt wie in calc zur **Startseite** (`index.html`), Pfadleiste: statiq › ref › Fach › Kapitel › Thema
- Suche findet auch einzelne Profile („HEB 200“) und stellt die Profiltabelle direkt auf die Reihe

### Tests
`test_ref.py` jetzt 29 Prüfungen: u. a. alle 45 Themen, Rückweg zur Startseite, Schnee (Formel, Mindestwert, Zone 2a), Wind (Wert, Gültigkeitsgrenze 25 m), Erddruck, Biegeknicken (unabhängig nachgerechnet), Profilwerte gegen veröffentlichte Werte, Rechteck, Suche.

---

## Statiq·ref v0.1.1 (aus v0.1.0)

### Fachliche Korrekturen (gegen Norm/Sekundärquellen geprüft)
- **BSH (EN 14080):** f_c,90,g,k = 2,5 N/mm² für **alle** Klassen (vorher 2,7…3,3 bei GL26…GL32). GL26c E_0,mean/E_0,05 = 12,0/10,0 (vorher 11,3/9,4), GL28c 12,5/10,4 (vorher 12,3/10,2)
- **γM:** Tabelle war mit „NA Deutschland“ überschrieben, enthielt aber die EN-Empfehlungswerte (BSH 1,25, LVL/Holzwerkstoffe 1,20). Nach DIN EN 1995-1-1/NA gilt γM = 1,30 für Holz, Holzwerkstoffe und Verbindungen. Jetzt zwei Spalten: NA / EN-Empfehlung
- **Durchbiegung:** Tabelle mischte Kombinationen (w_net,fin „quasi-ständig ℓ/250“, Kragarme ℓ/150 und ℓ/125). Jetzt NA-Werte: w_inst ℓ/300 (Krag ℓ/150), w_fin − w_c ℓ/200 (ℓ/100), w_net,fin ℓ/300 (ℓ/150); Kriech-Formeln für G, Q₁, Qᵢ ergänzt; k_def für OSB/2 und OSB/3,4 getrennt
- **Schwingung:** Frequenzbereiche waren vertauscht. EN 1995-1-1, 7.3.3: f₁ ≤ 8 Hz → Sonderuntersuchung; Steifigkeits- und Geschwindigkeitskriterium gelten für f₁ > 8 Hz. Hinweis, dass der deutsche NA abweicht
- **Mindestabstände:** Stabdübel und Bolzen wurden in einer Tabelle vermischt, a₃,c „max(3,5d; 40 mm)“ steht in keiner der beiden. Jetzt getrennt nach Tab. 8.5 (Stabdübel) und 8.4 (Bolzen); Nägel vollständig (nicht vorgebohrt ρ ≤ 420 und 420–500, vorgebohrt; a₃,c, a₄,c und a₄,t für d < 5 mm ergänzt). Legende korrigiert: t = beansprucht, c = unbeansprucht (vorher bei a₃,c „belastet“)
- **kmod:** Zuordnung nach NA ergänzt (Schnee ≤ 1000 m „kurz“, Wind Mittelwert kurz/sehr kurz → 1,00 in NKL 1/2)
- **Nagel-Einschlagtiefe:** Die Zahlen (8d voll, 6d–8d linear, < 6d nicht tragend) ließen sich nicht belegen → durch Hinweis „in DIN EN 1995-1-1/NA nachschlagen“ ersetzt. **Offen: prüfen und ergänzen**

### Neu
- **Adressen je Seite** (`#/holzbau/baustoffe/vollholz`): Zurück-Taste und Wischgeste funktionieren, Seiten verlinkbar, Neuladen bleibt auf der Seite. Links statt `onclick`-divs (Tastatur, Barrierefreiheit)
- **Suche** auf der Startseite über Titel und Inhalte aller Themen, mit Textausschnitt und Markierung
- **Rechner „Bemessungswerte“** bei Vollholz und BSH: Klasse, NKL, KLED (inkl. Wind), γM (NA/EN) → f_d für alle Festigkeiten (ohne k_h, k_cr, k_sys — steht dabei)
- **Skizze Mindestabstände** (schwarz-weiß SVG): a₁…a₄, Kraft unter α, beanspruchte/unbeanspruchte Seite
- Weiter/Zurück zwischen Themen eines Kapitels, Themenanzahl in Listen, Seitentitel je Thema
- Tabellen: erste Spalte bleibt beim waagerechten Scrollen stehen, Zeile antippen = markieren
- Links zu calc (Kopfzeile, Durchbiegung) und zur Übersicht; statiq·size-Verweise ohne Pop-up als „folgt“
- Druckansicht ohne Kopf/Navigation

### Tests
`statiq-tests/test_ref.py` (14, Browser): alle Themen laden, Direktlink + Zurück + Neuladen, Rechner (C24/NKL1/mittel → 14,77; Wind → kmod 1,00; GL24h γM 1,25 → 15,36), korrigierte Werte, Suche, ungültige Adresse, keine Pop-ups.


---

## Startseite (index.html)
- Fußzeile mit echten Versionen (jetzt calc v0.8.4 · ref v0.2.0) statt v0.5.5
- Sprachauswahl mit Kürzeln EN/DE/FR/ES statt Flaggen-Emojis (Windows zeigt Flaggen nur als Buchstaben); aktive Sprache über `data-lang` statt `onclick.toString()`
- calc-Karte: aktuelle Beschreibung und Stichworte (Wind, exakte Durchbiegung, Bericht als PDF), alle Stichworte in 4 Sprachen (auch size und ref)
- ref-Karte beschreibt den tatsächlichen Inhalt (Holzbau statt „IPE/HEA/HEB“), bleibt „bald“ und unverlinkt
- Neuer Link „Gespeicherte Berechnungen & Berichte“ → `calc.html#saved`
- Einblendung: ohne Korrektur wäre die ref-Karte durch den neuen Link unsichtbar geblieben (`nth-child`)

## size v0.5.13 — Übersichtlichkeit

- **Auswahlmenü** (`#pick`, `buildPick`, `updatePick`): ein Knopf „Bereich › Nachweis ▾“ ersetzt die Bereichsleiste und die Unterleisten. Die alten Leisten (`#seg-mat`, `#seg-typ`, `#seg-st`, `#seg-ho`, `#seg-mw`, `#seg-gr`, `#seg-wb`) bleiben im DOM (Klasse `ux-hide`), das Menü wird aus ihnen gebaut und klickt sie an — neue Nachweise erscheinen also automatisch, wenn sie in ihrer Leiste stehen. Zuordnung in `PICK_GROUPS`.
- **Projekt-Menü** (`#proj-btn`, `#proj-panel`, `openProj/closeProj`): Positionen und calc-Import werden beim Start aus der Eingabespalte in ein Fenster unter der Kopfzeile verschoben; Aufruf aus calc (`#calc=`) öffnet es.
- **Aufklappbare Eingabekarten** (`initFold`): Titel klickbar, zugeklappt mit Kurzfassung der sichtbaren Felder (`foldSummary`, max. 4 Werte). Nebenkarten starten zu (`FOLD_CLOSED`, Schlüssel = erste Feld-ID der Karte), Zustand je Karte in `statiq-size-fold`. Zuklappen über max-height (Felder bleiben im Layout, Tests können sie füllen).
- **Nachweisdetails** (`foldDetails`): zugeklappt, nicht erfüllte offen, „Alle aufklappen“, Klick in der Ergebnisliste öffnet; geöffnete bleiben bei neuer Rechnung offen (`DET_OPEN`). Bericht unverändert vollständig.
- Tests: Klicks auf die alten Leisten durch `setMat/setTyp/setStMode` ersetzt, Positionen/calc-Import öffnen vorher `openProj()`, Checkboxen in zugeklappten Karten vorher aufklappen. Neu `test_size_ux.py` (21).
- Noch offen aus dem Vorschlag: Hinweistexte hinter (i), Ergebnis mitlaufen lassen; calc (Lasten zugeklappt, „Erweitert“) und ref (Pfadleiste mit Dropdowns, Inhaltsmenü).

## Design 2026 für calc v0.8.14 · ref v0.3.3 · size v0.5.8

- Neuer Stil wie die Startseite als CSS-Schicht am Ende des ersten `<style>`-Blocks jeder Seite („Design 2026“): Variablen überschrieben (weiß, --card #f8f8f9, Radius 18/10 px), Raster `body::before` aus, Schrift Inter (zusätzlich zu DM Mono für Zahlen/Formeln geladen).
- Karten ohne Rahmen/Schatten mit hellgrauer Fläche, Kartentitel fett schwarz statt Mono-Großbuchstaben, Seitentitel groß und fett, Eingabefelder weiß mit feiner Kontur, Segmente als graue Leiste mit weißem aktivem Feld, Hauptknöpfe schwarz, Zweitknöpfe hellgrau.
- size: Bereichsleiste immer 3er-Raster, Unterleisten umbrechen; ref: Kacheln/Listen/Suchtreffer als dezente Knöpfe (Pfeile ausgeblendet), Tabellen ohne Rahmen; calc: Kopfzeile auf `header-links` umgestellt, Tabs als graue Pillen, Speichern-Knöpfe hellgrau, Diagramm-Umschalter behalten ihre Schnittgrößenfarben.
- Rückgängig: die Schicht „Design 2026“ löschen und den Google-Fonts-Link zurücksetzen.

## Startseite neu (Design-Test, von Valentin freigegeben)

- Weiß, ohne Raster, Rahmen und Schatten; Schrift Inter (fett, schwarz), „iq“ in Blau (#2563eb) oben und in der Fußzeile.
- Oben nur großes „statiq“ + „Eurocode 0 · 1 · 2 · 3 · 5 · 6 · 7“, kein Slogan, keine Überschrift „Module“, kein kleines Logo in der Kopfzeile (nur Sprachwahl).
- Module in der Reihenfolge Schnittkräfte, Bemessung, Theorie & Tafeln; nur Kennung + Status + großer Titel (Beschreibung und Stichworte per CSS ausgeblendet, Texte bleiben in der Datei). Keine Pfeile.
- Dezenter Knopf: hellgraue Fläche (#f9f9fa, Radius 18 px), beim Überfahren dunkler, beim Drücken dunkler + scale(0,985).
- Fußzeile: „Valentin Maras · calc … · ref … · size …“ (in allen Sprachen).
- Nächster Schritt laut Plan: calc, size und ref im gleichen Stil angleichen (zusammen mit der Übersetzung von size/ref).

## size v0.5.7 — Korrektur Skizze Holzverbindung

- `figHV`: Der Schnitt quer zur Faser zeigt jetzt alle m Reihen von Verbindungsmitteln übereinander (Abstand a₂, Rand a₄, mit Maß a₂), vorher war unabhängig von m nur ein Stift gezeichnet. Bauteilhöhe im Schnitt aus 2a₄ + (m − 1)a₂. Rechnung unverändert.

## size v0.5.6 — neuer Bereich Wasserbau (Hydrostatik und Hydrodynamik)

- Reiter „Wasserbau“ (`MAT='wasser'`, `WBMODE` druck/schwimm/rohr/gerinne/wehr, Positionstypen `wasser_*`). g = 9,81, γ_w = 9,81 kN/m³. Auf dem Handy wird die Bereichsleiste ab 560 px zum 3er-Raster. Hinweis „Schnittgrößen aus calc“ ist bei Wasserbau ausgeblendet (`page-calc`). `renderOut` zeigt „Ergebnisse berechnet“, wenn ein Fall nur Info-Abschnitte hat.
- **Wasserdruck** (`wd-*`, `wdFlaeche`): ebene Rechteckfläche, Neigung α, Oberkante t_o unter Wasser, Unterwasser h_u; Druckfigur (Trapez), F, Druckmittelpunkt (auch Steiner), Komponenten, Gegendruck, Resultierende und Moment um die Unterkante.
- **Schwimmkörper** (`ws-*`): Ponton L×B×H, G, z_G; Tiefgang, Freibord, z_B = T/2, BM = B²/(12T), GM = z_B + BM − z_G; Süß-/Seewasser.
- **Rohrleitung** (`wr-*`): v, Re, λ (laminar 64/Re, sonst Colebrook-White iterativ), h_v = (λL/D + Σζ)·v²/2g gegen Δh, Q_max per Bisektion; Energie- und Drucklinie, Reserve.
- **Gerinne** (`wg-*`): Rechteck/Trapez, Manning-Strickler (h_n per Bisektion), Grenztiefe aus Q²B/(gA³) = 1, Froude, spezifische Energie E(h) als Diagramm, Freibord.
- **Wehr** (`ww-*`): Poleni, μ-Vorgaben scharf-/rund-/breitkronig, Kontrolle der vernachlässigten Zulaufgeschwindigkeit, Oberwasserstand gegen zulässigen Wert.
- Tests: `test_size_wasserbau.py` (28) mit unabhängiger Python-Rechnung (numerische Integration, scipy brentq).

## size v0.5.5 (vorher als 0.9.1 ausgeliefert) — Setzung mit Bodenschichten

- Setzung hat eine eigene Baugrundkarte (die allgemeine Grundbau-Karte ist im Modus Setzung ausgeblendet, `gr-Es` entfällt): 1–4 Schichten (`gs-n`), je Schicht Bodenauswahl `gs-b{i}` (füllt γ und E_s aus `GR_BODEN`, `gsPreset`), Dicke `gs-h{i}` (letzte Schicht unbegrenzt), `gs-g{i}`, `gs-E{i}`; γ über der Sohle `gs-g0`; Grundwasser `gs-gw`/`gs-zw` (Tiefe unter Gelände).
- `gsUeber(I,z)`: wirksame Überlagerungsspannung schichtweise, unter GW γ′ = γ − 10; GW über der Sohle verringert auch die Aushubentlastung.
- Abbildung mit Schichtnamen und Farben, GW-Linie; Bericht mit Schichttabelle (Δs je Schicht).
- Tests in `test_size_grundbau.py` angepasst (33): drei Profile inkl. Grundwasser gegen unabhängige Boussinesq-Integration.

## size v0.5.4 (vorher 0.9.0) — neuer Bereich Mauerwerk (EC6 mit NA, γ_M = 1,5, ζ = 0,85)

- Reiter „Mauerwerk“ (`MAT='mauer'`, `MWMODE` druck/teil/keller/schub, Positionstypen `mauer_*`, `LAST.mat='mauer'`). Baustoffkarte `mw-*`: Steinart (Ziegel/KS/Porenbeton/Leichtbeton, Gruppe 1/2), Normal- oder Dünnbettmörtel; f_k nach EN 1996-1-1 Gl. 3.1–3.3 mit **empfohlenen** K-Werten (Tab. 3.3) oder eigener Wert (NA-Tabelle/Zulassung); f_vk0 nach Tab. 3.4 (empfohlen).
- **Wand auf Druck** (`md-*`): DIN EN 1996-3/NA vereinfachtes Verfahren. ρ_2 = 0,75/0,90/1,0 (t ≤ 175/≤ 250/> 250 mm, Holzbalkendecke 1,0), Φ_2 = 0,85·a/t − 0,0011·(h_ef/t)², Φ_1 = 1,6 − l_f/6 (f_k < 1,8: /5) ≤ 0,9·a/t, Dachdecke 0,333, Zwischenauflager ohne Φ_1; kurze Wand A < 0,1 m² → f_d·0,8. Anwendungsgrenzen (Auszug) als eigener Nachweis.
- **Teilflächenpressung** (`mt-*`): EN 1996-1-1 6.1.3, Ausbreitung 60° bis h_c/2, β = (1 + 0,3a_1/h_c)(1,5 − 1,1A_b/A_ef), 1 ≤ β ≤ min(1,25 + a_1/(2h_c); 1,5), Lochsteine β = 1.
- **Kellerwand** (`mk-*`): EN 1996-3 4.5, n_min ≥ ρ_e·h·h_e²/(β·t) mit β = 20/60 − 20b_c/h/40, n_max ≤ t·f_d/3, Anwendungsbedingungen (Auszug).
- **Schubwand** (`mh-*`): EN 1996-1-1 6.2, e = M/N, l_c = 3(l/2 − e), f_vk = f_vk0 + 0,4σ_d ≤ 0,065f_b, Stoßfugen unvermörtelt 0,5·f_vk0, Randdruck, e ≤ l/3. Hinweis: NA ergänzt Steinzug/Schubschlankheit.
- Offene Prüfpunkte: K/f_vk0-Werte sind EN-Empfehlungen, nicht NA-Tabellen; NA-Tabellen für f_k ggf. ergänzen.
- Tests: `test_size_mauerwerk.py` (29), unabhängige Python-Rechnung.

## size v0.5.3 (vorher 0.8.0) — neuer Bereich Grundbau (EC7 mit DIN 1054, BS-P)

- Vierter Reiter „Grundbau“ (`MAT='grund'`, Untermodi `GRMODE` flach/setzung/wand/upl, Positionstypen `grund_*`, `LAST.mat='grund'`, `LAST.mode`). Gemeinsame Baugrund-Karte `gr-*` mit Anhaltswerten wie in ref (`GR_BODEN`: γ, φ′, c′, E_s), „eigene Werte“ sobald ein Feld geändert wird.
- **Flachgründung** (`gf-*`): Eigengewicht Fundament + Überschüttung, H an OK Fundament (Hebel h_f). Lage der Resultierenden e_G ≤ b/6, e ≤ b/3 (ungünstig: volles M, nur V_G). Grundbruch DIN 4017 (`grundbruch()`: N_d0/N_b0/N_c0, Form- und Neigungsbeiwerte, m = (2 + b′/a′)/(1 + b′/a′), b′ als kürzere Seite im Breitenglied), R_n,d = R_n,k/1,4 gegen V_d = 1,35·G + 1,5·Q. Gleiten R_t,d = V_G·tan φ′/1,1. Streifen je m.
- **Setzung** (`gs-*`): σ_1 = V/A − γ·d, Steinbrenner (`steinbrenner`, `steinPunkt` durch Überlagerung), kennzeichnender Punkt 0,37a/0,37b von der Mitte, Grenztiefe 20 %-Kriterium, bis 3 Schichten (Schicht 1 E_s aus Baugrundkarte), Vergleich mit Mitte der schlaffen Last, optional s_zul.
- **Winkelstützmauer** (`gw-*`): Erddruck auf Ersatzwand am hinteren Sporn, Coulomb (`kaCoulomb`, δ_a = 0, φ/3, 2φ/3), Eigengewichte + Erde über den Spornen, Kippen über Exzentrizität, Gleiten, Grundbruch (Streifen) mit derselben Funktion.
- **Auftrieb** (`gu-*`): G aus Sohle, Außenwänden, Decke, Zusatzlast; A = γ_w·h_w·L·B; BS-P/T: 1,05/0,95, BS-A: 1,00/0,95; erforderliche Sohldicke.
- Tests: `test_size_grundbau.py` (28): N_d0 gegen DIN-4017-Tabellenwerte, Grundbruch/Exzentrizität/Gleiten unabhängig, Steinbrenner gegen numerisch integrierte Boussinesq-Lösung, Setzung und Grenztiefe unabhängig integriert, Stützwand, Auftrieb.
- Wasserbau erledigt in size v0.5.6.

## size v0.5.2 (vorher 0.7.0) — Schweißverbindungen (EN 1993-1-8, 4.5)

- Stahl › „Schweißnaht“ (`STMODE='schweiss'`, Felder `sw-*`, Positionstyp `schweiss`, Bericht `buildReportSW`). Drei Fälle über `sw-fall`:
  - `stirn` Träger an Stirnplatte, Rundumnaht: Gurtnähte außen (l = b) und innen (b − t_w − 2r, nur wenn je Stück ≥ max(30; 6a)), Stegnähte l_w = h − 2t_f − 2r. A_w, I_w mit Schwerpunkten in Nahtmitte; σ_w = N/A_w + M/I_w·z auf alle Nähte, τ_w = V/A_w,Steg nur Steg. Nachweis am äußeren Gurtrand und am Stegnahtende.
  - `lasche` Flachstahl an Knotenblech: Stirnnaht σ_w,Rd = f_u/(√2·β_w·γ_M2), Flankennaht τ_∥,Rd = f_u/(√3·β_w·γ_M2), lange Nähte β_Lw,1 (4.11), Tragfähigkeiten addiert; Flachstahl N_pl,Rd.
  - `konsole` Konsolblech an Stütze: zwei senkrechte Nähte, σ_w = F·e/W_w, τ_∥ = F/A_w; Blech im Anschnitt mit Vergleichsspannung.
- `swPunkt`: σ⊥ = τ⊥ = σ_w/√2, beide Bedingungen aus 4.5.3.2(6), Vergleich zum vereinfachten Verfahren in jedem Nachweis. `swKonstr`: a ≥ max(3; √t_max − 0,5) (NA), l ≥ max(30; 6a); a ≤ 0,7·t_min nur als Empfehlung.
- Nicht enthalten: Stumpfnähte, Ermüdung, Hohlprofile, Grundwerkstoff im Anschluss (Stirnplatte, Stützengurt).
- Tests: `test_size_schweiss.py` (16), unabhängige Python-Rechnung.

## calc v0.8.10 — Streckenlast auf dem Riegel in drei Richtungen

- Riegel-Streckenlast hat jetzt eine Richtung `rdir` (eigener Schlüssel, damit alte Dateien mit `dir` unverändert bleiben):
  - `v` (Standard): senkrecht, je m Grundriss — wie bisher.
  - `n`: rechtwinklig zum Riegel, je m Stablänge; q > 0 drückt auf den Riegel (Winddruck), q < 0 = Sog. Global (sin α, −cos α)·q.
  - `h`: waagerecht, je m Höhe (Projektion), q > 0 nach rechts; auf flachem Riegel wirkungslos.
- Position a/b bleibt die waagerechte Koordinate x. Zeichnung: Pfeile in Lastrichtung, Beschriftung ohne Überlappung, Zeichenfläche wächst bei vielen Lastlagen nach oben (`placeLabels(..., Y0)`).
- Bericht nennt die Richtung (`perNormal`, `perHeight`), alle Texte in 4 Sprachen (`rdirV/N/H`, `rdirNote`).
- Tests: `test_calc_rafterload.py` (9) gegen erweitertes `fem.py` (`rdir` dort unabhängig umgesetzt) und Gleichgewicht.

## size v0.5.1 (vorher 0.6.0) — gelenkiger Stützenfuß und Durchstanzen

### Stützenfuß (EN 1993-1-8, 6.2.5) — Stahl › „Stützenfuß“ (`STMODE='fuss'`)
- Felder `fp-*`; Fugenfestigkeit f_jd = 2/3·k_j·f_cd mit k_j = min(B_f/B, L_f/L, 3); c = t_p·√(f_y/(3·f_jd·γ_M0)).
- Wirksame Fläche als Vereinigung der T-Stummel um Gurte und Steg, auf die Platte begrenzt (`fpFlaeche`); N_j,Rd = A_eff·f_jd.
- Querkraft über Reibung 0,2·N_c,Ed, Kehlnähte am Steg. Import aus calc füllt N/V aus der Rahmenstütze. Positionstyp `fuss`.
- Tests: `test_size_fuss.py` (7), A_eff unabhängig per Raster.

### Durchstanzen (DIN EN 1992-1-1 mit NA, 6.4) — Stahlbeton › „Durchstanzen“
- Felder `ds-*`: Stütze rechteckig/rund, Innen-/Rand-/Eckstütze (β = 1,10/1,40/1,50 nach NA), V_Ed, Biegebewehrung oben in beiden Richtungen.
- d als Mittel aus d_x/d_y; ρ_l = √(ρ_x·ρ_y) ≤ min(2 %, 0,5·f_cd/f_yd).
- u_0, u_1 im Abstand 2d (Rand: 2c₁ + c₂ + π·2d, Ecke: c₁ + c₂ + π·d; rund: Halb-/Viertelkreis + D). C_Rd,c nach NA (Innenstütze mit u_0/d < 4 abgemindert), v_min, v_Rd,max = 1,4·v_Rd,c.
- Durchstanzbewehrung: A_sw je Reihe mit s_r = 0,75d, f_ywd,ef = 250 + 0,25d; NA-Faktoren 2,5 (1. Reihe) und 1,4 (2. Reihe); äußerer Rundschnitt mit C_Rd = 0,15/γ_c, Anzahl Reihen bis 1,5d innerhalb u_out.
- Abbildung: Draufsicht mit u₁, Bewehrungsreihen und u_out (freie Ränder bei Rand-/Eckstütze), Schnitt mit Bruchkegel.
- Nicht enthalten: Öffnungen, Stützenkopfverstärkung, genaues β, Fundamente, Mindestmomente 6.4.4.
- Tests: `test_size_durchstanzen.py` (13), unabhängige Python-Rechnung für 8 Fälle.

## size v0.5.0 — Holzverbindungen (EN 1995-1-1, Abschnitt 8)

- Holz hat Untermodi „Träger / Stütze“ und „Verbindung“ (`HOMODE`, `setHoMode`, Felder `hv-*`, Bericht `buildReportHV`, Positionstyp `holzverb`).
- Verbindungsmittel: Stabdübel (f_u,k 360/490), Nägel glattschaftig (vorgebohrt oder nicht), Holzschrauben (d_ef = 1,1·d_k; ≤ 6 mm nagelartig, sonst wie Stabdübel; F_ax,Rk aus ETA).
- Anordnungen: Holz–Holz ein-/zweischnittig (8.6/8.7), Schlitzblech innen (8.11), Bleche außen (8.12/8.13), Blech–Holz einschnittig (8.9/8.10) mit Interpolation zwischen dünnem und dickem Blech. Alle Modi werden mit Zahlen angezeigt, maßgebender markiert.
- f_h,k (Nägel/Stabdübel, Winkel mit k90 = 1,35 + 0,015·d), M_y,Rk = 0,3·f_u·d^2,6, Einhängeeffekt begrenzt (Nagel 15 %, Schraube 100 %, Stabdübel 0); Nagel-F_ax aus f_ax,k/f_head,k mit Einbindetiefe.
- n_ef: Stabdübel (8.34) mit Interpolation 0°–90°, Nägel Tab. 8.1 (k_ef). Mindestabstände Tab. 8.2/8.5 (Hirnholz belastet, Rand bei α = 0 unbelastet), Mindestholzdicke und Einbindetiefe nicht vorgebohrter Nägel.
- Abbildung: Schnitt mit verformtem Stift (Fließgelenke, Lochleibung farbig, Kräfte der Teile) und Draufsicht mit a₁…a₄.
- Nicht enthalten: Blockscheren/Nettoquerschnitt, Querzug, axial beanspruchte Schrauben, vereinfachtes Verfahren des NA.
- Tests: `test_size_holzverb.py` (16).

## size v0.4.3 · ref v0.3.2 (Grundgerüst Sprache)

- Beide Seiten haben dasselbe Gerüst wie calc: `LANG` (aus `statiq-lang`), `I18N` mit Schlüsseln, `tx(key, …)`, `applyI18n()` für `data-i18n`, `data-i18n-ph` (Platzhalter), `data-i18n-title`. **Rückfall ist Deutsch** (Inhalte bisher nur deutsch). Oberflächenrahmen (Kopf, Positionen, calc-Import, Baustoffwahl, Bericht-Knöpfe; in ref Startseite, Suche, Zähler, „in Vorbereitung“) läuft schon über Schlüssel.
- Bei EN/FR/ES erscheint ein Hinweis in der gewählten Sprache: Seite bisher nur deutsch, Nachweise nach deutschem NA (`showLangNotice`).
- Regel für neue Inhalte: Texte gleich als Schlüssel anlegen. Reihenfolge laut Absprache: erst Inhalte, zum Schluss Übersetzung von size/ref zusammen mit der Design-Überarbeitung.
- ref: Kopfzeile hat jetzt auch einen Link zu size.

## calc v0.8.9 (Mehrsprachigkeit)

- Alle Texte in calc über feste Schlüssel: statisch `data-i18n="key"` (innerHTML) und `data-i18n-title`, dynamisch `tr(key)` bzw. `trf(key, …)` mit Platzhaltern {0}. Zusätzliche Schlüssel in `I18N_UI` (EN/DE/FR/ES), wird in `calcTranslations` gemischt; fehlt ein Schlüssel, gilt Englisch.
- `applyCalcTranslations()` neu ohne Textvergleich; Sprachwahl EN/DE/FR/ES im Menü (`setCalcLang`, gemeinsamer Schlüssel `statiq-lang` mit der Startseite), danach werden Lastlisten, Durchlaufträger, Rahmen und Gespeichert neu aufgebaut.
- Bericht, Namen gespeicherter Berechnungen, Hinweise (`MSG.fr/es`), Datumsformat (`LOCALE()`) in der App-Sprache. Theorie-Fenster aller vier Systeme vollständig übersetzt; Durchlaufträger-Hilfe inhaltlich aktualisiert (Randbedingungen mit Kragarm, Superposition als Handrechnung).
- Namen bereits gespeicherter Berechnungen bleiben in der Sprache, in der gespeichert wurde.
- Offen: size und ref sind nur deutsch.
- Tests: `runtests_report.py` prüft die Berichte auf DE (Inhalte) und EN/FR/ES; `test_calc_ui.py` FR-Hilfe und Rückfall auf Englisch.

## calc v0.8.8 · size v0.4.2 (calc → size)

- calc, Gespeichert: Knopf „In size bemessen →“ (`tr('toSize')`) öffnet `size.html#calc=<Schlüssel>`.
- size: Karte „Schnittgrößen aus statiq·calc“ (`#calc-import`) mit Auswahl aller gespeicherten calc-Berechnungen; bei Rahmen Wahl Riegel / Stiel (stärker gedrückt). Übernahme in den gerade aktiven Baustoff und das Bauteil (`importCalc`), Hinweistext mit Quelle und den übernommenen Werten.
- `calcSchnitt(sdf)` liest die gespeicherten Verläufe (`plot`): Vorzeichen M = −plot.M bei Einfeld-/Durchlaufträger, +plot.M beim Kragarm; Rahmen über `plot.fine` (Zug innen +, N Zug +). Feldmoment = max M > 0, Stützmoment = max(−M), V = max|Q|; DLT: Stützweite und K/l0-Faktor des Feldes mit dem größten Feldmoment (Endfeld 1,3 / 0,85, Innenfeld 1,5 / 0,7). Einfeldträger: Momentenverlauf Gleichlast oder Einzellast aus den Lasten. Stiel: M02/M01 aus den Endmomenten (gleiches Vorzeichen = einsinnig, M01 > 0).
- Nicht übernommen (Hinweis): M_qp, charakteristische Momente für Durchbiegung, Knicklänge/Kriechzahl. Alte Speicherstände ohne `plot` → Hinweis „neu speichern“.
- Tests: `test_size_import.py` (14).

## calc v0.8.7 · size v0.4.1 · Startseite (Navigation)

- calc: Menü verlinkt size und ref (vorher „SOON“, ausgegraut); Kopfzeile mit Links calc · size · ref wie in size; Bereichsname oben in der gewählten Sprache (`showTab` las eine nie gesetzte Variable `window._i18n`).
- size: Kopf-Link „ref“ folgt dem Baustoff (#/stahlbeton, #/stahlbau, #/holzbau); `scroll-margin-top` für Karten und Ergebnis, damit Sprünge nicht unter der festen Kopfzeile landen.
- Startseite: `overflow-x: clip` auf html/body — der dekorative I-Träger stand auf dem Handy 20 px über.
- Offen aus der UI-Prüfung: englische Reste in calc auf Deutsch (Auflagertabelle, „Reaction V_A“, „Bending Moment“, „Head Support“) und deutsche Reste auf Englisch („Gespeichert“, Namen gespeicherter Berechnungen) → gehört zur Mehrsprachigkeit.
- Hinweis: Die Seiten verlinken sich über relative Pfade — alle vier HTML-Dateien müssen im selben Ordner liegen.

## calc v0.8.6 (Durchlaufträger: Einspannung, Kragarme, Gelenke, EI je Feld, Einzelmomente)

- Zustand `contCfg = {supL, supR, ovL, ovR, hinges}`; `ovL`/`ovR` sind wie ein Feld aufgebaut (`L` = 0: kein Kragarm), Zugriff über `contSeg(k)` mit k = Feldindex, `'L'` oder `'R'`. `spanData[i]` hat zusätzlich `k` (I_i/I) und `mom` (Einzelmomente, ↻ +).
- `contLayout()` liefert Abschnitte, Lager (Typen an den Enden wählbar: Festlager, Loslager, Einspannung; innen Loslager) und Gelenk-x. Nur Loslager → ein Lager wird intern waagerecht gehalten (`hfix`).
- `lineBuildModel` kann jetzt `hinges` (zweiter Drehfreiheitsgrad `rot2` rechts vom Knoten) und `EIfn(x)` (EI je Stelle). Einfeldträger/Kragarm nutzen das nicht, Verhalten unverändert.
- Mechanismus → Hinweis „kinematisch verschieblich“. Auflagertabelle: Moment über jedem Lager (inkl. Einspannmoment).
- Bericht/SDF: `geometry.ovL/ovR/k`, `system.hinges`, `loads.ovL/ovR`, `mom`; `plot.layout` für das Diagramm (ältere Speicherstände ohne layout werden wie bisher gezeichnet).
- Neue dynamische Texte über `tr(key)` mit Schlüsseln in allen vier Sprachen (Anfang der Umstellung auf Schlüssel statt Textvergleich). Theorie-Hilfe: Lösungsweg korrigiert (Weggrößenverfahren statt Dreimomentengleichung) und Abzählkriterium ergänzt (`data-i18n`, EN/DE).
- Tests: `test_calc_cont.py` (11) gegen eigene Balken-FEM mit Gelenk-Freiheitsgraden und Handwerte (−qL²/12, Gerberträger M_B = −48,75 kNm, M im Gelenk = 0).

## calc v0.8.5 (Rahmentypen, Theorie-Hilfe, Modellprüfung)
### Rahmentyp-Schaltflächen (Dreigelenkrahmen wieder da)
Seit dem gemeinsamen Solver (v0.8.0) ist ein Rahmen mit zwei Gelenklagern ein **Zweigelenkrahmen** (1-fach unbestimmt). Der Dreigelenkrahmen braucht ein echtes Riegelgelenk, das man vorher von Hand setzen musste. Neu oberhalb von „Lager A“:
- **Dreigelenkrahmen**: Gelenk/Gelenk + Riegelgelenk in Feldmitte (b/2), kein Kopflager
- **Zweigelenkrahmen**: Gelenk/Gelenk, keine Gelenke
- **Eingespannt**: Einspannung/Einspannung, keine Gelenke
- `applyFramePreset(name)` setzt Lager und Gelenke; `updatePresetButtons()` (aufgerufen aus `updateIndetInfo`) hebt den passenden Typ hervor, auch wenn man das System von Hand so einstellt
- Prüfung: q=10, h=4, b=5 → V=25 kN, H=±7,81 kN, Eckmoment −31,25 kNm, Gelenkmoment 0 (stimmt mit Handrechnung)

### Theorie-Fenster Rahmen neu geschrieben
Abzählregel n = a − 3 − g, typische Rahmen, Dreigelenkrahmen von Hand (V = qb/2, H = qb²/(8h), M_Ecke = −qb²/8 mit Zahlenbeispiel), wie calc rechnet (Weggrößenverfahren), Vorzeichen. Schlüssel `mfs1h…mfs5t` in en/de; fr/es fallen auf Englisch zurück. `data-i18n` fällt jetzt generell auf Englisch zurück, statt leer zu bleiben.

### Modellprüfung (Fuzz-Tests)
- `fuzz_frame.py`: zufällige Rahmen (Lager, Gelenke, Kopflager, Lasten, Neigung) gegen `fem.py`. 3 × 150 = 450 Fälle: 298 Übereinstimmung, 132 Mechanismen von beiden erkannt, 20 kleine Abweichungen 0,2–0,7 % — alle durch das grobe Referenznetz (`nseg=50`); mit `nseg=400` sinkt die Abweichung von 0,39 % auf 0,01 %. **Keine echte Abweichung.**
- `fuzz_beam.py`: 60 zufällige Balken (Einfeld, Kragarm, DLT) gegen `beamfem.py`: 60/60
- Aufruf: `python3 statiq-tests/fuzz_frame.py [Anzahl] [Seed]` bzw. `fuzz_beam.py` — langsam, deshalb nicht in `run_all.py`
- `fem.py` erkennt jetzt Mechanismen: skalierte Steifigkeitsmatrix, kleinster/größter Eigenwert ≤ 1e-14 → Fehler. Gemessen: stabile Systeme 4e-13 … 7e-12, Mechanismen ≤ 1e-16

### Tests
- `test_calc_ui.py` (12, Playwright): Schaltflächen, Dreigelenk-Ergebnisse, Gelenkmoment 0, Hervorhebung, Theorie-Fenster DE und FR

## calc v0.8.4
- `calc.html#saved` (sowie `#beam`, `#cantilever`, `#cont`, `#frame`) öffnet direkt den Bereich

---

## Was in v0.8.3 passiert ist (Vorzeichen der Lagerkräfte vereinheitlicht)

Überall gilt jetzt dieselbe Regel: **Kraft des Lagers auf das Tragwerk, H → +, V ↑ +, M ↺ +** (Rahmen-Tabelle, Bericht, Einfeldträger, Kragarm). Die Beschriftungen tragen die Pfeile (Tooltip „Kraft des Lagers auf das Tragwerk“).
- **Einfeldträger H_A:** zeigte bisher die Summe der Horizontallasten (= −H_A). Beispiel H = 5 kN → : jetzt H_A = −5,00 kN
- **Kragarm H_A:** ebenso
- **Kragarm M_A:** zeigte bisher das Schnittmoment an der Einspannung (Zug oben negativ, z. B. −37,5), der Bericht aber das Lagermoment (+37,5 ↺). Jetzt überall das Lagermoment ↺
- **Kragarm M max** bleibt das Schnittmoment mit Vorzeichen, Einheit jetzt „kNm · Zug unten +“. Last nach unten: M_A = +37,5 ↺, M max = −37,5
- Tests: Lagerkräfte von Einfeldträger und Kragarm gegen die FEM-Reaktionen, und App = Bericht (im Browser)

---

## Was in v0.8.2 passiert ist (Bericht)

### Behobene Fehler
- **Bericht für Einfeldträger, Kragarm, Durchlaufträger stürzte immer ab** (`sup.A` auf nicht gespeicherte Lager). Außerdem las er Auflagerkräfte aus nicht existierenden Feldern (`b-res-VA`) und aus der aktuellen App-Anzeige statt aus der Speicherung; L wurde nie angezeigt
- **Gespeichert wurde der Stand beim Klick auf „Speichern“**, nicht der berechnete. Wer nach dem Berechnen etwas änderte, bekam Eingaben und Ergebnisse, die nicht zusammenpassen. Jetzt hält jede erfolgreiche Berechnung einen Schnappschuss (`lastCalc[sys]`: Geometrie, Lager, Lasten, Steifigkeit, Auflagerkräfte, Maxima, Systembild, Verläufe). Speichern nimmt nur diesen; nach einem Rechenfehler wird er gelöscht
- **Rahmen-Bericht:** Einzellast auf dem Riegel stand als „H=20 kN“, Lager auf Englisch, Verläufe aller Stäbe als eine flache Kurve hintereinander, w eine Fantasiekurve
- **Doppelte SVG-ids** (Pfeilspitzen, Muster) zwischen App, Bericht und Speicherliste → Pfeilspitzen konnten fehlen. `uniquifySvgIds()` für gespeicherte Systembilder, eigenes id-Präfix für Diagramme (`target.idp`)

### Neuer Bericht
- **Verläufe am Tragwerk** mit denselben Zeichenfunktionen wie die App: `renderDiagram` und die Builder (`renderBeamDiagram`, `renderCantDiagram`, `renderContDiagram`, `renderFrameDiagram`) nehmen ein Ziel `{svg, mode, idp}` an (`ex.target` bzw. `opts.target`) und verändern dann den App-Zustand (`diagData`) nicht
- **Exakte Verformung** (Balken: w, Rahmen: u der Stiele und w des Riegels) als Diagramm und als Kennwert
- **Inhalte:** Systembild, Typ, Geometrie, Lagerung (inkl. Kopfhalterung, Gelenke), Steifigkeit, lesbare Lastliste mit Stab, Lage und Richtung, Maxima, Auflagerreaktionen mit Vorzeichenregel, beim DLT die Stützmomente. N-Diagramm entfällt, wenn N überall 0 ist (DLT)
- **Druck/PDF:** eigene Druckregeln (keine App-Kopfzeile, kein Raster, volle Seitenbreite, Diagramme zweispaltig, keine Umbrüche in Karten/Tabellen) → Rahmen-Bericht auf 2 A4-Seiten
- **Ältere Speicherungen** (ohne `sdf.plot`): öffnen weiter, vereinfachte Verläufe (`renderReportDiagramsLegacy`) mit Hinweis; Durchbiegung wird nicht mehr als Ersatzkurve erfunden, sondern als „nicht enthalten, neu berechnen“ angezeigt
- Rahmen-Speichername deutsch: „Rahmen Einspannung/Festlager b=5m h=4/4m“

### SDF (neu ab 0.8.2)
`sdf.plot` = exakte Verläufe (Balken: `ts, M, Q, N, w` in den Array-Vorzeichen der App; Rahmen: `allM/allQ/allN, NP, fine{left,rafter,right}` mit `t, M, Q, N, ux, uy`), `sdf.system.supports/loads/stiffness` für alle Systeme, `results.w` (und beim Rahmen `results.u`), beim DLT `results.supportMoments`. `results.members` (gleichmäßig) bleibt für statiq·size.
Lasten im Schnappschuss tragen `i` (Nummer wie in der Eingabe) und `enabled`; `loadSDF` entfernt sie beim Laden.

---

## Was in v0.8.1 passiert ist

### Pop-ups ersetzt (Bedienung)
Alle 18 `alert()` sind raus.
- **Hinweisfeld unter jedem Berechnen-Knopf** (`#msg-beam|cant|cont|frame`): Fehler rot, Warnungen gelb. Bei einem Fehler werden alte Ergebnisse ausgeblendet (vorher blieben veraltete Werte stehen)
- **Einblendung unten** (`showToast`) für Aktionen in der Speicherliste (Laden, Export)
- Texte zentral in `MSG` (EN + DE, FR/ES fallen auf EN zurück), `msgText(key, …)`. Helfer: `showCalcMsgs`, `clearCalcMsg`, `calcError`

### Behobene Fehler
- **Gelenk am Stützenfuß bei Fest-/Loslager** zählte als Gelenk → z. B. Festlager + Loslager + Gelenk am Fuß wurde als „Mechanismus“ abgebrochen, obwohl stabil. Neu `frameEffectiveHinges()`: zählt nur wirksame Gelenke (nicht am gelenkigen Fuß, doppelte Stellen einmal, Stütze + Riegel an derselben Ecke einmal). Gelenk am Fuß einer Einspannung wirkt wie ein Festlager
- **Kragarm, M max:** zeigte immer −|M|max, auch bei positivem Moment (Last nach oben). Jetzt der betragsgrößte Wert mit Vorzeichen (wie das Einspannmoment)
- **Positionen außerhalb des Stabs** wurden still aufs Stabende gesetzt → jetzt mit Hinweis (Lasten, Gelenke, alle Systeme). Beschriftung wie in der Eingabe (F1, q2, P1, L2·F1 …)
- **Streckenlast über das Stabende hinaus** wurde auf den Stab *gestaucht* (0→10 kN/m auf 0…6 m wurde auf 0…5 m zu 0→10). Jetzt abgeschnitten mit linear interpolierter Ordinate (0→8,33). Helfer `cutRange()`, `checkPos()`. a > b ist erlaubt (wird getauscht)
- **Eingabegrenzen beim Rahmen** (`max` der Positionsfelder) werden bei Änderung von b/h/hA/hB nachgeführt (`refreshFrameInputs()`); Gelenke nutzen hA/hB statt h

---

## Was in v0.8.0 passiert ist

### Ein Rechenweg für alle vier Systeme
Einfeldträger, Kragarm und Durchlaufträger laufen jetzt über dasselbe Weggrößenverfahren wie der Rahmen
(`lineBuildModel` / `lineSolve`, Abschnitt LINIENTRAGWERKE). Ein Balken ist ein gerader Stab auf der x-Achse.
Wiederverwendet: `frameSolveDSM`, `frameForcesAt`, `frameDispAt`, `sampleFine`, `sampleUniform`
(die beiden letzten sind die aus `frameSampleFine`/`frameSampleForces` herausgelösten Kerne).
- Alte Formeln entfernt: Handformeln Einfeldträger/Kragarm, Dreimomentengleichung (`spanLoadTerms`, `gaussElim`),
  numerische Durchbiegung (`computeDeflection`, `computeDeflectionCant`), alter Rahmen-Zweig im w-Renderer
- Array-Vorzeichen je System unverändert (Einfeldträger/DLT: M- und Q-Array = −M/−Q, Kragarm: +M/−Q),
  neu dazu `ts` (Stützstellen), `w` (exakt, mm) und `uni` (gleichmäßig, für SDF/Bericht)
- EI-Eingaben bei Einfeldträger/Kragarm/DLT rechnen neu (vorher nur neu gezeichnet)

### Behobene Fehler (vorher durch den neuen Balken-Test gegen FEM gefunden)
- **Durchlaufträger, Durchbiegung:** Um Größenordnungen falsch (z. B. −2364 mm statt −6.53 mm). Integriert wurde über die Pixellänge, als Einfeldträger über die Gesamtlänge; Innenstützen wurden ignoriert
- **Durchlaufträger, ungleiche Felder:** Diagrammpunkte gleichmäßig über die Gesamtlänge verteilt → Verlauf verzerrt, Stützmoment optisch bis ~1 m neben der Stütze (bis zu 30 kNm Abweichung an der gezeichneten Stelle)
- **Durchlaufträger, unsymmetrische Streckenlast (Trapez, Teilbereich):** Lastglieder der Dreimomentengleichung vertauscht → falsche Stützmomente (ΔM ≈ 1.8 kNm im Testfall)
- **Durchlaufträger speichern:** stürzte immer ab (`contSpans` nicht deklariert; `?.` schützt nicht vor nicht deklarierten Namen), max-Werte wurden mit falscher id gelesen
- **Rahmen laden:** Gelenke und Kopfhalterung wurden gespeichert, aber nicht geladen → geladenes System war ein anderes. Jetzt inkl. Kopfhalterungs-Typ und Steifigkeiten (neu im SDF: `supports.headType`, `stiffness`)
- **Speichern-Button FR/ES:** zeigte „undefined“ (`'💾 '+t.save||…` — Operator-Vorrang)
- **Umschalter (Lager, Kopfhalterung):** `.toggle-btn` hatte keinen CSS-Stil → Browser-Standardknöpfe; aktive Auswahl nicht erkennbar. Jetzt gestylt
- **Loslager-Knopf:** war fest „Gleitlager“ → wurde nicht übersetzt. Jetzt „Roller ○“ als Ausgangstext

### Aufräumen
- Emojis durch Linien-Icons ersetzt (`ICON.save/eye/eyeOff/check/warn/indet`, Farbe über currentColor). Statische Stellen über `data-icon="…"`
- Versionskonstante `STATIQ_VERSION` für App und SDF. SDF vor 0.8 tragen immer „0.5.5“ (auch aus v0.6/0.7), daher keine Migration möglich
- `escapeHtml()` für Namen in der Speicherliste (Namen erzeugt die App selbst, Import gibt es nicht → vorsorglich)
- „Laden“ erscheint nur noch bei Rahmen (für Balken gab es nie eine Ladefunktion)
- Entfernt: `syncColumnHeights` (nie aufgerufen), `calcFlags` (nie benutzt), Parameter `SM`, `Morig`-Fallbacks, Kommentar „Force Method“
- Beschriftungen: Sprungwert, der dasselbe zeigt wie ein nahes Label, entfällt; Stützen sind Sperrflächen im Systembild

---

## Was in v0.7.0 passiert ist (alle 5 offenen Punkte aus v0.6.0)

### 1. Exakte Spitzenwerte (nicht gleichmäßige Stützstellen)
Neue Funktion `frameSampleFine(model, NP)`. Stützstellen je Stab:
- gleichmäßiges Raster k/NP (wie bisher)
- jede Elementgrenze (Einzellast, Gelenk, Lastgrenze) **doppelt**: Ende des Elements davor + Anfang danach → Sprünge in Q/N und Knicke in M liegen exakt auf einer Stützstelle
- Nullstellen von Q im Element (Bisektion) → Feldmoment max M exakt

Ausgabe je Stab: `t[]` (0…1, nicht gleichmäßig), `M[] Q[] N[]`, `ux[] uy[]`.
Die Renderer nutzen `mem.ts`, wenn vorhanden, sonst wie bisher `i/n` (Beam/Kragarm/DLT, geladene Dateien).
M max / Q max / N max in der Ergebniszeile kommen jetzt aus den feinen Arrays.
Die gleichmäßigen Arrays (NP+1 = 51) bleiben für SDF/Bericht/statiq·size und für die Tests (`members[i].uni`).

### 2. Exakte Durchbiegung (W-Modus)
`frameDispAt(e, ξ)`: v(ξ) = v_i + θ_i·ξ + 1/EI·∫₀^ξ (ξ−τ)·M(τ)dτ, Knotenwerte aus `u`, 4-Punkt-Gauss (exakt, M ist kubisch).
- Der Solver rechnet jetzt mit **echtem EI in kNm²**: EI = E·Iy·10 (E-Eingabe in 10³ N/mm², Iy in 10³ cm⁴). Schnittgrößen unverändert (nur das Verhältnis zählt).
- Neuer Renderer `renderFrameDeflection()`: verschiebt jeden Punkt um (ux, uy), Biegelinie schließt an den Ecken von selbst, Knick an Gelenken, Lagerverschiebungen (Loslager) sichtbar.
- Beschriftung: Stützen → größte horizontale Verschiebung **u**, Riegel → größte vertikale Durchbiegung **w** (mm). Hinweis „u → +, w ↑ +“ unten rechts.
- Vorher: Stützen als Kragarme integriert, Riegel als Einfeldträger → physikalisch falsch bei Rahmen.

### 3. Stützen-Streckenlasten (Wind)
Streckenlast auf einer Stütze hat jetzt `dir`:
- `dir='h'` → horizontal, **q > 0 nach rechts →** (globale Richtung; Wind von links = beide Stützen positiv)
- `dir='ax'` → axial, q > 0 nach unten (Standard, wenn `dir` fehlt → alte Dateien rechnen gleich)
UI: Auswahl „Direction“ erscheint, sobald Stab = Stütze. Beim Wechsel auf eine Stütze wird `dir='h'` gesetzt und a/b auf die Stützenhöhe begrenzt.
*Achtung:* Einzellasten F auf Stützen bleiben „nach außen positiv“ (wie v0.6). Streckenlasten sind global „→ positiv“. Das ist bewusst so (Wind), steht in der UI dran.

### 4. Beschriftungen ohne Überlappung
Neue Funktion `placeLabels(list, W, H, blocked)`: Beschriftungen mit Priorität, Ausweichpositionen (oben/unten/seitlich oder vorgegebene `cands`), gedrehte Labels (`rot:-90`), Sperrflächen (Pfeile, Lager).
- Diagramm: Eckwerte (prio 0) → Maxima (1) → Sprungwerte (2, dürfen entfallen)
- N-Modus: bei konstantem Verlauf steht das Riegel-Label in Stabmitte (nicht mehr auf dem Kopf-A-Label)
- M-Modus: Riegel zeigt das **Feldmoment** (lokales Extremum im Inneren), nicht noch einmal den Eckwert
- Q-Modus: Riegel zeigt **beide Endwerte**
- Systembild: gestapelte Streckenlasten (jede Last sitzt auf der Oberkante der darunter), Label über dem Block oder daneben; Stützenlasten senkrecht beschriftet; Einzellast-Pfeil auf dem Riegel reicht über gestapelte Lasten hinaus

### 5. Ecken-Rendering
Keine Hypotenusen-Linie in anderer Farbe mehr, sondern ein **gefülltes Dreieck** Stützenordinate – Eckpunkt – Riegelordinate in Diagrammfarbe. Riegelordinaten stehen überall senkrecht zum Riegel (der alte Trick „an den Enden nur horizontal“ und die Clip-Pfade sind raus) → saubere Ecken auch bei hA ≠ hB.

### Weitere Fixes
- Sprunglinien im Rahmen lagen auf der falschen Seite (Vorzeichen) → gleiche Offset-Funktion wie das Diagramm
- Gelenke werden auch im Schnittgrößen-/Biegeliniendiagramm als Kreis gezeichnet
- Systembild: Gelenke/Einzellasten auf Stützen nutzten `h`/`col_top` statt hA/hB, Gelenk auf geneigtem Riegel lag nicht auf dem Riegel → behoben
- Einfeldträger/Kragarm W-Modus: w-Label stand weit neben der Kurve → sitzt jetzt am Maximum
- Positionsgrenze in der Lasteingabe nutzt hA bzw. hB je Stütze

---

## Konventionen (für alle Stäbe gleich)

**Stabrichtung:** linke Stütze A→K2 (nach oben), Riegel K2→K3, rechte Stütze K3→B (nach unten).
Array-Reihenfolge wie bisher: `Mleft[0]`=Fuß A, `Mraf[0]`=links, `Mright[0]`=Kopf B.

- **M > 0** = Zug innen (gestrichelte Faser innen)
- **Q** = dM/ds in Stabrichtung
  *Änderung:* Q in der linken Stütze hat jetzt das umgekehrte Vorzeichen wie vorher. Das ist konsistent: Bei einem symmetrischen System ist Q antimetrisch.
- **N > 0** = Zug
- **Reaktionstabelle:** H > 0 nach rechts →, V > 0 nach oben ↑, M > 0 gegen den Uhrzeigersinn ↺ (Pfeile im Tabellenkopf)
  *Änderung:* Vorher war H je nach Fall unterschiedlich, und M zeigte das Fußmoment statt der Reaktion.

**Lasteingabe:**
- Streckenlast: Riegel je m Grundriss (a, b = x); Stütze je m Höhe (a, b = z), `dir='h'` horizontal (→ +) oder `dir='ax'` axial (↓ +)
- Einzellast linke Stütze: F > 0 nach links, rechte Stütze: F > 0 nach rechts (beide nach außen), H > 0 nach unten
- Einzellast Riegel: F > 0 senkrecht zum Riegel nach unten, H > 0 in Riegelrichtung, Position z = x

*Achtung:* Bei Stützenlasten war H vorher dasselbe wie F (horizontal). Jetzt ist H wie beschriftet ∥ zum Stab, wirkt also axial. Alte gespeicherte Dateien mit H auf Stützen rechnen dadurch anders.

---

## Auswahlmenü als Akkordeon (size v0.5.13)
`buildPick()` baut je Bereich `.pick-group[data-mat]` mit Kopf `.pick-head` (Name, Anzahl bzw. aktuelles Thema, ▾) und `.pick-body` mit den `.pick-item`. Nur der aktuelle Bereich ist offen; Klick auf einen Kopf klappt um (eine Liste zur Zeit), das Menü bleibt offen. Aktives Thema mit blauem Punkt.

## Holz-Erweiterung in size (v0.5.10)
`HOMODE` jetzt `bauteil | verbindung | ausklink | sattel | versatz`. Gemeinsame Baustoffkarte `#ho-x` (`hx-art`, `hx-kl`, `hx-nkl`, `hx-kled`, `fillHxKlassen`, `hxMat()` ohne k_h, `M.kh(h)` gesondert). Dispatcher `HX_FN[mode] = [read, validate, nachweise, fig]`, `runHX`, `buildReportHX`, `LAST.mat = 'holzx'`, Positions-Typ `holz_<mode>`.
- **Ausklinkung** (6.5.2): τ = 1,5V/(k_cr·b·h_ef) ≤ k_v·f_v,d; k_v nach (6.62) mit k_n = 5 (VH) / 6,5 (BSH); oben k_v = 1; Hinweis α < 0,5.
- **Satteldach/Pultdach** (6.4, nur BSH): σ-Maximum am angeschnittenen Rand numerisch (Test gegen L·h₀/(2h_ap) bzw. L·h₀/(h₀+h_ap)), k_m,α (6.40, Druckrand), k_h an der Stelle; First: k_l = k₁, k_p = k₅, V = b·h_ap²(1 − tanα/4) ≤ 2/3·V_b, k_dis = 1,4; Schub am Auflager mit k_cr.
- **Versatz** (6.2.2): Stirn σ = S·cos²(γ/2)/(b·t_v), Ferse σ = S·cos γ/(b·t_v), f_c,α,d (6.16) mit k_c,90 (Eingabe, Standard 1); t_v ≤ h/4 (γ ≤ 50°) … h/6 (γ ≥ 60°); Vorholz l_v,ef = min(l_v; 8t_v) ohne k_cr.

---

## Lehrbuch-Skizzen in ref (v0.3.4)
Bibliothek im Skript direkt vor „RECHNER (neue Fächer)“: `SK` (Farben), `sv(w,h,label,body)` (SVG mit Markern skd/ska/skb/skc, max-width 1,7·w), Text `it` (kursiv, Formelzeichen) und `tl` (Beschriftung; **nicht** `tx`, das ist die i18n-Funktion), `ln`, `poly`, `pl`, `dimL` (Maßlinie), `arcA` (Winkelbogen), `arcArrow` (Momentenpfeil), `rAng`, `cen` (Schwerpunkt), `axH/axV`, Lager `supPin/supRoll/supClamp`, `hinge`, `beam`, Lasten `udl/pload/vec`, `mLine` (M-Verlauf, positiv unten).
Einbinden: `fig(svg, caption)`, `shapeCard(svg, titel, [[k,v],…])` in `shapeGrid([...])`, zwei nebeneinander mit `<div class="sk-row">`.
Skizzen: Mathematik (9 Flächen, Dreiecke, Einheitskreis, Kraftzerlegung, Ableitung, Biegelinie), Baustatik (Schnittufer, Bestimmtheit, Balkentafeln `BT.*` mit `btTile`, Durchlaufträger `dlTrag(n)`, T-Querschnitt, Spannungen, Eulerfälle, PVK), Schnee μ₁, Knicklinien χ, Plattenbalken b_eff, Rundschnitt u₁, Fachwerkmodell, Sohldruck, Grundbruchkörper.

---
## Startseite — vier Kacheln
- Vierte Kachel „Gespeichert“ (`#saved-card`, Link `calc.html#saved`) ersetzt die Textzeile unter calc; zeigt die Anzahl gespeicherter Einträge aus calc (`statiq_sdf_*`) und size (`statiq-size-positionen`) — `savedCount()`, Texte `saved`/`saved_n` in allen vier Sprachen
- Zusätze „LIVE“ und „BETA“ entfernt (samt CSS)

## PDF bricht bei „ß“ in Großbuchstaben ab — k5/pdf.js · size v0.7.59 · projekt v0.1.48 (28.12.2026)

- Meldung Valentin (iPhone): „PDF konnte nicht erstellt werden.“ beim Bericht „Bauphysik · U-Wert“. Ursache: Überschrift „Bauteilaufbau (innen → außen)“ mit `text-transform:uppercase`; aus „ß“ wird „SS“, der Text ist ein Zeichen länger als der Textknoten, html2canvas wirft `IndexSizeError` (`Range.setEnd`). Betraf auch jeden anderen Bericht mit „ß“ in einer solchen Überschrift.
- `makePdf`: Textknoten, deren Großschreibung eine andere Länge hat, werden für die Aufnahme selbst groß geschrieben und danach zurückgesetzt (`gross`).
- Test: `test_pdf` +3 (ohne Korrektur rot). Alle Berichte der Bemessung einmal als PDF erzeugt.

## Wissen: Analysis am Balken — ref v0.3.88 (27.12.2026)

- Neues Thema `mathematik/analysis/balken` zwischen „Ableitungen und Integrale“ und der Biegelinie. Entwürfe A und B vom Board (Seite „Analysis am Balken“); C (selbst zeichnen) ist verworfen, am Handy zu fummelig.
- Vier Abschnitte: Bedeutung (Tafel), Ausprobieren (Stelle von max M schätzen, auflösen, Einzellast verschieben), Übung (eine von drei Momentenlinien wählen, eigene Erklärung je Fehler), Nachrechnen mit Integrationskonstante.
- Code: `AB` (System und Zustand), `abRechnung(a)`, `updateAB`, `abLoesen`, `abWahl`, `abStart` (in `AFTER`). Einfeldträger 6 m, q = 4 kN/m, F = 12 kN; Q oben positiv, M nach unten. Der Schätzregler steht genau unter der Markierung.
- Achtung: Die Lehrbuchseite übernimmt die id der `.card` nicht, deshalb nur über Klassen oder innere ids zugreifen.
- Regler (`SPB_RANGE`) in kragr-Blau, auch beim Spannungsbild. Texte in vier Sprachen. Test: `test_ref_analysis_balken`.
- Offen (mit Valentin besprochen, 27.12.2026): eigene Themen „Was ist eine Ableitung?“, „Was ist ein Integral?“, „Kurvendiskussion“ nach demselben Muster; Regeln um Substitution und Beispiele ergänzen.

## Wissen: Lupe statt festem Suchfeld — ref v0.3.87 (22.12.2026)

- Wunsch Valentin: Lupe rechts oben auf Höhe des Pfads. Ab 1000 px `.k-lupe.lp-hdr` in der Kopfzeile links neben dem Menü, darunter `.k-lupe.lp-row` rechts in der Pfadzeile (`#pick`).
- `toggleSearch`/`lupeSet`: `body.ref-lupe` zeigt das Suchfeld (Cursor steht darin), die Lupe wird zum Kreuz. Schließen: Kreuz, Escape, Treffer oder Themenwechsel; der Fokus geht an die Lupe zurück. Text `searchClose` in vier Sprachen.
- Tests öffnen die Suche mit `lupeSet(true)`; Lage und Verhalten in `test_ref_layout`.

## Wissen öffnet direkt ein Thema, Suche über jedem Thema — ref v0.3.86 (22.12.2026)

- Valentin möchte ein einheitliches Erscheinungsbild: **keine Kacheln und keine eigene Startansicht in Wissen** (schon v0.3.72, am 22.12.2026 bestätigt; die Kachel-Entwürfe auf dem Board sind verworfen). Umsetzung zum Testen.
- `render()`: Ohne gültiges Fach in der Adresse (`ref.html`, `#/`, ungültig) wird per `history.replaceState` das zuletzt gelesene Thema geöffnet (`localStorage kragr-ref-last`), beim ersten Mal `baustatik/grundlagen/lager`. Kapitel- und Fachübersichten bleiben erreichbar.
- `searchHtml()`: Suchfeld über jeder Seite. Während der Suche blendet `body.ref-suche` Thema und Inhaltsverzeichnis aus; Escape, leeres Feld oder ein Treffer beendet sie. `viewFaecher` und der Text `pickHome` sind entfallen.
- Tests: `test_ref_layout` (+7), `test_ref`, `test_ref_i18n` angepasst.

## Fehleingaben, Überlastung, Dezimalzeichen, Feldnamen — calc v0.11.58 · size v0.7.58 (22.12.2026)

- Anlass: Härtetest aller 59 Nachweise mit extremen Eingaben. Drei Eingaben ließen den Tab hängen (an-n2, hv-n, wj-L), mehrere zeigten „NaN“ oder „Infinity“.
- size, `eingabeGrenzen()` am Anfang von `run()`: Tabelle `EIN_GR` (je Feld [min, max]) und Auffanggrenze nach Einheit (`EIN_EINH`). Verstoß → `showBad` mit „Höhe h muss zwischen 15 und 1000 cm liegen“ (`einGr`, vier Sprachen), Feld mit `aria-invalid` (roter Rand), keine Rechnung. **Die Grenzen sind bewusst weit und keine Normregeln** — sie fangen Tippfehler und falsche Einheiten ab. Leere Felder prüfen weiter die `validate…`-Funktionen.
- Überlastung ist keine Fehleingabe: Schubwand (e ≥ l/2, Wand kippt), Grundbruch (H > V + A′·c′·cot φ: Neigungsbeiwerte 0) und zweiachsige Platte erklären den Grund und gelten als nicht erfüllt. `deNum` zeigt nie mehr NaN/Infinity, sondern „–“ bzw. „∞“. Satteldachträger ab 45° Neigung: Hinweis statt NaN.
- calc: Ergebnisse, Auflagertabellen und Beschriftungen der Schnittgrößenbilder mit Dezimalzeichen der Sprache (`dz()`). Gespeichert wird weiter mit Punkt; der Rahmen liest seine Ergebnisse aus der Anzeige und wandelt sie zurück. Skizzen von Durchlaufträger und Rahmen bleiben bei Längen ≤ 0 stehen.
- `k5/feld.js` (calc, size; in sw.js): verknüpft Beschriftung und Feld (`for`, `aria-labelledby`).
- Tests: neu `test_eingaben_grenzen.py`; Erwartungen mit Komma in den calc-Tests, `harness.js`/`harness_beam.js` angepasst.
- Offen: Lastenrechner (Entwurf A empfohlen), unabhängige Kontrolle aller Nachweise, „Finde meinen Fehler“ (erst skizzieren).

## Durchlaufträger: Endlager als Knöpfe — calc v0.11.57 (26.11.2026)

- Wunsch Valentin: statt der Auswahllisten „Lager links/rechts“ Knöpfe mit den Lagerzeichen wie beim Rahmen.
- `renderContUI`: je Ende eine `.toggle-row` mit `#btn-sC{L|R}-{fixed|pin|roller}` (Reihenfolge wie beim Rahmen), `setContSup` setzt `active`. `k11SupBtns` zeichnet die Zeichen (Durchlaufträger: Einspannung als Wand links/rechts, Rahmen: am Fuß) und läuft jetzt auch am Ende von `renderContUI`.
- Handy (≤ 520 px): Lagerknöpfe (`.k-suprow`, Rahmen und Durchlaufträger) drei nebeneinander, Zeichen über dem Wort.
- Tests: `test_lagersymbole.py` erweitert, `test_stufen.py` prüft den Knopf statt der Liste.

## Lagerzeichen in den Eingaben wie in den Skizzen — calc v0.11.56 (26.11.2026)

- Wunsch Valentin: die kleinen Zeichen ⊞ △ ○ (Kurzfassung „Lager und Gelenke“, Übersicht „Lager A/B“) sollen den richtigen Lagersymbolen ähneln.
- `k11Ic(ty, dir)` zeichnet sie mit denselben Funktionen wie die Skizzen (`ksSup`, `ksHatch`, `ksWall`): Festlager = Gelenk, Dreieck, Schraffur; Loslager = zusätzlich Gleitlinie; Einspannung = Wand mit Schraffur und Stab (Stabende links/rechts) bzw. Stab auf Schraffur (Rahmenfuß, `dir='down'`). Farben auf `currentColor` (folgt Text- bzw. Blau-Farbe und dunkler Ansicht), Striche kräftiger als in der Skizze.
- Kurzfassung: `k11SupHtml` — der Text bleibt „A △ · B ○“ (Zeichen unsichtbar in `.k-vh`, für Tests und Kopieren), sichtbar ist das Bild mit `role=img` und Namen (`supW`). Durchlaufträger: erstes Zeichen Endlager links, letztes rechts.
- Rahmen-Lagerknöpfe (`.toggle-btn[id^=btn-s]`, auch Kopfhalterung): Zeichen am Ende ebenfalls als Bild (`k11SupBtns`, läuft in `k11Sum`, also auch nach Sprachwechsel). Die Auswahllisten beim Durchlaufträger behalten die Schriftzeichen (in `<option>` geht kein Bild).
- Test: neu `test_lagersymbole.py`.

## PDF am Rechner speichern statt teilen — k5/pdf.js · projekt v0.1.47 (24.11.2026)

- Meldung Valentin (Windows, Chrome/Edge): „PDF teilen“ öffnete das Windows-Teilen-Fenster; „Kopieren“ dort legte die Datei nicht in die Zwischenablage.
- Am Rechner (`(hover:hover) and (pointer:fine)`) nie mehr das Teilen-Menü, auch wenn der Browser Dateien teilen kann. Knopf heißt dort immer „PDF speichern“ und speichert mit einem Klick: wo der Browser es kann, mit „Speichern unter“ (`showSaveFilePicker`, Ort frei wählbar, z. B. Desktop; der Dialog öffnet sich vor dem Rechnen, weil er einen frischen Klick braucht; Abbrechen = nichts tun), sonst als Download. Erneuter Klick speichert dieselbe Datei ohne neu zu rechnen.
- Handy/Tablet unverändert: „PDF erstellen“ → „PDF teilen“.
- Unter Automatisierung (`navigator.webdriver`) kein Dialog, direkt Download. test_pdf: Rechner mit simulierter Teilen-Funktion → kein Teilen, zwei Downloads.

## Stahlbeton Balken/Unterzug: dritte Bewehrungslage — size v0.7.57 (24.11.2026)

- Wunsch Valentin: dritte wählbare Bewehrungslage, Variante B (Auswahl der Lagen plus Stäbe je Lage).
- Eingabe: `#in-lagen` (eine/zwei/drei Lagen), `#in-l1` „Stäbe in Lage 1 (unten)“, `#in-l2`, `#in-l3` (nur sichtbar, wenn gewählt), darunter `#in-nsum` „zusammen n Ø … = … cm²“. Gerechnet wird weiter mit den nun verborgenen Feldern `in-n` (gesamt), `in-nl2` und neu `in-nl3` — dadurch bleiben gespeicherte Stände, Projekte und Dateien lesbar (alte Stände ohne `in-nl3` = zwei Lagen). `lagenSet()` schreibt sichtbar → verborgen, `lagenUI()` (am Anfang von `runBeton` und nach der Automatik) verborgen → sichtbar, ohne ein gerade fokussiertes Feld zu überschreiben.
- `geometrie`: `m2`, `m3`, `m = m2 + m3`; d = d₁ − (n₂ + 2·n₃)/n·(Ø + a_v), a_v = max(Ø; d_g + 5; 20) (EN 1992-1-1, 8.2). Regeln: Lage 1 ≥ 2, Lage 2 ≤ Lage 1, Lage 3 ≤ Lage 2 (Stäbe lotrecht übereinander).
- Biegung, nur bei drei Lagen: Dehnung der obersten Lage ε_s3 = ε_c·(d₃ − x)/x aus der Dehnungsebene des Nachweises (ω-Verfahren, T-Querschnitt oder x = 0,45·d mit Druckbewehrung). Liegt sie unter ε_yd, Hinweis (kein Fehlschlag): der Ansatz „alle Stäbe mit f_yd im Schwerpunkt“ ist dann zu günstig.
- Automatik: dritte Lage nur, wenn weder eine noch zwei Lagen passen (n₁ ≥ m₂ ≥ m₃ ≥ 2, Lage 1 grob auf Platz geprüft). Beim Rechteckbalken begrenzt meist die Druckbewehrung oben vorher; typischer Fall ist der Plattenbalken (z. B. 30/70, M = 1300 kNm → 6 + 6 + 4 Ø 20).
- Skizze zeichnet Lage 3 über Stäben der Lage 2; Bewehrungszeile „(a + b + c in drei Lagen)“; Stababstände mit Absatz zur 3. Lage; Hinweistext unter der Bewehrung angepasst („in einer bis drei Lagen“).
- Sprachen: Schlüssel `zl1`–`zl7` statt `z062`/`z064`, neue Rechenweg-Texte in EN/FR/ES.
- Tests: neu `test_size_3lagen.py` (eigene Nachrechnung von d aus Einzelstäben, ω-Verfahren, ε_s3, Nicht-Fließen-Fall 40/30, Regeln, Automatik mit Gegenprobe, Skizze, Bericht, Speichern, alter Stand, Englisch); `test_size.py` füllt `#in-l1` statt `#in-n`.

## Speichern als Symbol in der Kopfzeile — calc v0.11.55 · size v0.7.56 (24.11.2026)

- Wunsch Valentin: „Als Rechenblatt speichern“ kleiner und nach oben, zwischen Vor und Menü, nur als Speicher-Symbol.
- Kopfzeile jetzt: Pfad · Zurück · Vor · **Speichern** (`#k5-save`, Diskette, 44 × 44, Titel/aria-label = `T.save`) · Menü. Gebaut im gemeinsamen `data-blatt`-Block (calc und size gleich), `k5/undo.js` setzt Zurück/Vor vor `#k5-save`, falls es schon da ist.
- Die Speicherleiste `.kbl` bleibt im Bereich (calc: je Reiter, size: in main), bekommt aber `.kbl-top`: sie ist unsichtbar und erscheint mit `.kbl-on` als kleines Fenster rechts unter der Kopfzeile (Namensfeld, Speichern, Abbrechen). Ihr eigener Knopf `.kbl-btn` ist immer verborgen.
- Schließen: Abbrechen, Escape, Tippen daneben, erneutes Tippen aufs Symbol. Nach dem Speichern (oder „geöffnet“-Hinweis) steht die Meldung mit Link etwa 6 s im Fenster.
- calc „Gespeichert“: Symbol verborgen (`showTab` umhüllt, `window.kragrSaveTop()`). Sprachwechsel setzt den Titel mit.
- Fit-Layout: die Rasterzeile für die Speicherleiste unter der rechten Spalte entfällt (size), ebenso der Abstand in calc.
- Tests: Klicks auf `.kbl-btn` → `#k5-save` (test_pdf, test_knoten, test_calc_bedienung, test_rechenblaetter); test_rechenblaetter prüft Reihenfolge, Symbol, Schließen daneben und „Gespeichert“; test_stufen_einheitlich ohne Speicherleiste unten.

## Rechner: Seite passt ins Fenster, Eingaben offen — calc v0.11.54 · size v0.7.55 (23.11.2026)

Wünsche:
- In der Browser-Ansicht sollen die Eingabemenüs (links) komplett geöffnet sein, weil dort Platz ist.
- Die Seite soll im Browser als Ganzes stehen und nicht selbst scrollen, nur die beiden Spalten.
- Die Impressum-Zeile kommt ganz nach unten, mit kleinerer Schrift.

- **Eingaben offen am Rechner:**
  - calc: Ab 1000 px sind beim Öffnen alle Stufen offen (`K11_WIDE`), darunter alle zu.
  - size: Ab 861 px (zwei Spalten) öffnet `foldReset` alle Eingabekarten, darunter schließt es alle; das gilt beim Öffnen und nach jedem Wechsel des Nachweises.
  - Der Testbetrieb (webdriver ohne `?k5zu`) bleibt wie vorher.
- **Seite ohne eigenes Scrollen** (`@media (min-width:1000px) and (min-height:560px)`):
  - Body: `height:100dvh; overflow:hidden`.
  - Hauptbereich: `height:100dvh − Kopf − 34px`.
  - Spalten: `height:100%`.
  - Fußleiste `.legal-bar`: eine Zeile, 34 px hoch, 11 px Schrift; der Hinweis kürzt sich mit „…“, die Version steht rechts. `.k-fill` ist aus.
  - size: Das Raster hat zwei Zeilen; `.col-in` geht über beide, „Als Rechenblatt speichern“ (`.kbl`) steht unter der rechten Spalte.
  - calc: Gilt nur für die Bereiche mit `.cols`, per `:has(> .cols)`. „Gespeichert“ und der Bericht scrollen wie bisher; in size der Bericht ebenso (`body:not(.show-report)`).
- **Tests:**
  - test_stufen_einheitlich: Rechner offen, Handy zu; Seite ohne Scrollen, Fußleiste 11 px unten, Speichern im Bild; „Gespeichert“ scrollt normal.
  - test_spalten: Am Spaltenende scrollt die Seite nicht mehr mit.
  - sw.js `statiq-2026-11-23-2`.

## Pfad in der Kopfzeile am Rechner (Entwurf P1) — calc v0.11.53 · size v0.7.54 · ref v0.3.85 · projekt v0.1.46 · rechtliches v0.1.23 (23.11.2026)

Wunsch: Am Rechner sollen beide Spalten oben bündig beginnen. Vier Entwürfe für den Pfad (Entwurfsfläche, Reihe P1–P4), Valentin wählte P1.

- **k5-Block (alle Seiten), nur für calc, size und ref:** Neuer Knopf `#k5-hcrumb` hinter dem Logo in der Kopfzeile. Text „Modul › Bereich › **Thema**“, gefüllt in derselben rAF-Funktion wie `k5-same`, aus `#pick-g`/`#pick-t`. Der Knopf öffnet das Menü.
- **Ab 1000 px Breite:** Der Knopf wird angezeigt (mit feinem Trennstrich), `.pick` auf der Seite verborgen. Damit beginnen `.col-in` und `.col-out` auf gleicher Höhe. Darunter bleibt die Pfadzeile über den Eingaben wie bisher.
- **Tests:**
  - test_menue_baum prüft am Rechner den Pfad in der Kopfzeile und die bündigen Spalten, am Handy die Pfadzeile auf der Seite.
  - Klicks auf die Auswahl laufen über `#pick-btn:visible, #k5-hcrumb:visible`.
  - Angepasst: test_layout_rahmen, test_size_ux, test_ref_layout, test_design_k5 (Kopfzeile darf `k5-hcrumb` zeigen), test_vertrauen (Kante der ersten Spalte), test_ref_i18n, test_kopf_vorne.
  - sw.js `statiq-2026-11-23-1`.

## Ohne „Weiter“, beim Öffnen alles zu, Zahlenfelder ohne Browser-Pfeile — calc v0.11.52 · size v0.7.53 · ref v0.3.84 · projekt v0.1.45 · rechtliches v0.1.22 (18.11.2026)

Rückmeldung mit iPhone-Screenshot (Einfeldträger):
- Schwarzer Knopf „Weiter: …“ entfernen.
- Beim Öffnen eines Moduls waren einzelne Eingabemenüs offen; alle sollen zugeklappt starten.
- In den Zahlenfeldern (z. B. Lasten) wirkten die Pfeile außerhalb nicht, beim Antippen des Felds erschienen zwei weitere Pfeile.

- **calc:**
  - `k11Next` wird nicht mehr aufgerufen (Funktion bleibt, ungenutzt).
  - `K11_DEF` ist alles zu.
  - `k11Keep` merkt sich offene Stufen nur in der Sitzung; der alte Speicher `statiq-stufen` wird beim Laden gelöscht. Tests setzen `kragr-stufen` (nur gelesen, nie geschrieben).
- **size:** `foldReset` schließt beim Laden und nach jedem Wechsel des Nachweises alle Eingabekarten. Aufgeklappte Karten bleiben weiter offen, bis man sie schließt.
- **Testbetrieb:** Unter `navigator.webdriver` ohne `?k5zu` gilt das alte Verhalten:
  - calc: Abmessungen und Lasten offen.
  - size: am Rechner alle Karten offen, am Handy die erste.
  - Grund: Die vielen Feldprüfungen müssen so nicht jede Karte öffnen (wie `k5-still` / `?k5motion`).
  - Das echte Verhalten prüft test_stufen_einheitlich mit `?k5zu`.
- **Zahlenfelder (k5-Block, alle Seiten):** `appearance:textfield` und keine `::-webkit-*-spin-button`, damit erscheinen keine Browser-Pfeile mehr. `touch-action:manipulation` auf Knöpfen verhindert den Doppeltipp-Zoom. Mit Doppeltipp-Zoom kommt am iPhone bei schnellem Tippen auf − / + jeder zweite Tipp nicht an; das ist die vermutete Ursache für „die Pfeile außerhalb funktionieren nicht“. In Chromium funktionierten alle − / + (abgesucht in allen Systemen und Bemessung); am iPhone bestätigen lassen.
- **Tests:** test_stufen_einheitlich (kein „Weiter“, alles zu mit `?k5zu`, nach Neuladen zu, alter Speicher gelöscht, Zahlenfelder). test_stufen (Kopfzeilen statt „Weiter“, nichts gemerkt). Acht Tests auf `kragr-stufen` umgestellt. sw.js `statiq-2026-11-18-3`.

## Menü: andere Module erst aufklappen, dann springen — calc v0.11.51 · size v0.7.52 · ref v0.3.83 · projekt v0.1.44 · rechtliches v0.1.21 (18.11.2026)

Rückmeldung: In Bemessung sprang ein Tipp auf „Schnittkräfte“ im Menü sofort dorthin; erst sollte sich die Auswahl der Systeme öffnen.

- **k5/katalog.js (neu, erzeugt):** `window.KRAGR_KATALOG = {calc|size|ref: {de|en|fr|es: [{n:Bereich, i:[[Text, Ziel]]}]}}`.
  - Erzeugt von `statiq-tests/katalog_bauen.py`: lädt jede Seite je Sprache, ruft `buildPick()` und liest die Liste.
  - Wissen ist aus anderen Modulen nur bis zum Kapitel enthalten, sonst würde die Datei zu groß.
  - Etwa 25 kB, steht in sw.js, wird vor GSAP und vor dem k5-Block geladen.
  - test_menue_baum prüft, dass die Datei zum Stand der Seiten passt. **Nach Änderungen an einer Auswahl `python3 statiq-tests/katalog_bauen.py` ausführen.**
- **Menü (k5-Block, alle Seiten):** Andere Module mit Katalog sind Knöpfe `.k5-other` (aria-expanded) mit `.k5-tree.k5-cat`. Bereiche `.k5-cgh`/`.k5-cgb` lassen sich aufklappen; bei höchstens 8 Themen sind alle offen. Themen `.k5-ci` sind Verweise. Der eigene Baum ist `.k5-tree:not(.k5-cat)`; das war beim ersten Versuch ein Fehler, weil `#pick-menu` im Katalogbaum von calc landete. Rechenblätter bleibt ein Verweis.
- **Sprungziele:**
  - `calc.html#frame:three|two|fixed` (neu, nach dem Wiederherstellen des Entwurfs angewendet, danach ohne #).
  - `calc.html#beam|cantilever|cont` (gab es schon).
  - `size.html#nw=<Bereich>/<Nr.>` (neu, nach `load(); run();`, Nr. wie `data-i` der Auswahl).
  - Ref-Kapitel `ref.html#/fach/kapitel`.
- **Tests:** test_menue_baum +9 (Aufklappen statt Springen, Sprung in calc/size/ref, projekt/index, Englisch, Katalog aktuell). test_design_k5: Module calc, size, ref sind Knöpfe. test_flip: Reihenfolge der Skript-Tags (Katalog vor GSAP). sw.js `statiq-2026-11-18-2`.

## Auswahl im Burger-Menü als Baum (Vorschlag C) — calc v0.11.50 · size v0.7.51 · ref v0.3.82 · projekt v0.1.43 · rechtliches v0.1.20 (18.11.2026)

Wunsch: das „Balkenmenü“ (Auswahlkarte `.pick`) aufgeben und alles über das Burger-Menü führen. Vier Entwürfe gezeigt (Entwurfsfläche „kragr Menü-Vorschläge“), Valentin wählte C.

- **Gemeinsamer k5-Block, in allen sechs Seiten gleich:**
  - Steuerung: `PICKM` (calc, size, ref) setzt `html.k5-pm-on`.
  - Menü, Hauptseite `.k5-pm`: Module als Zeilen ohne Untertitel. Das aktuelle Modul ist ein Knopf `.k5-cur` (aria-expanded); er klappt `.k5-tree` auf und zu. Andere Module sind Verweise mit ›. Darunter „Einstellungen ›“ (`.k5-setbtn`) und der Fuß.
  - Menü, Unterseite `.k5-ps`: „‹ Einstellungen“ (`.k5-back`) mit Übungsmodus, Erscheinungsbild, Bemessungsgrundlage, Sprache. `menu.k5-sub` schaltet um; `openMenu` startet immer auf der Hauptseite.
  - Baum: `renderMenu` ruft die `buildPick()` der Seite und hängt deren `#pick-menu` in `.k5-tree` (geliehen). `pickBack()` gibt die Liste vor dem Neuaufbau und beim Schließen zurück an `#pick`; bei ref wird sie entfernt, wenn `#pick` inzwischen neu gebaut wurde (keine doppelte id).
  - Ein Klick auf `.pick-item`/`.pick-k` im Baum schließt das Menü (Capture, vor dem Handler der Seite bzw. der Navigation).
  - `window.togglePick` wird in `init()` ersetzt: Der Tipp auf die Pfadzeile öffnet das Menü und rollt zum aktiven Thema.
  - Pfadzeile: `.pick-btn` ohne Kasten. `.pick-txt::before` = `var(--k5-modname)` + „›“ (gesetzt in `labelBurger`, folgt der Sprache), dann `.pick-g ›`, dann `.pick-t` groß. `.pick.k5-same` blendet den Modulnamen aus, wenn `pick-g` schon so heißt (ref-Startseite). Der Chevron ist ausgeblendet; das alte Aufklappmenü auf der Seite öffnet nie mehr.
  - Neue Texte: `back` (4 Sprachen).
- **Tests:**
  - test_menue_baum.py neu (Handy und Rechner, in run_all).
  - Einstellungen über `.k5-setbtn` in test_design_k5, test_dunkel, test_na_grundlage, test_*_uebung, test_calc_design2, test_size_design3, test_rechtliches, test_calc_ux.
  - Prüfungen „Auswahl offen“ prüfen jetzt `#k5-menu.open` (test_size_ux, test_calc_ux, test_ref_layout).
  - test_rechenblaetter: Modulzeile ohne Untertitel.
  - sw.js `statiq-2026-11-18-1`.

## Eingabe in Schnittkräfte einheitlich — calc v0.11.49 (15.11.2026)

Rückmeldung: Die Eingabemenüs der vier Systeme waren unterschiedlich aufgebaut. Mit Valentin abgestimmter Vorschlag, umgesetzt:

- **Alle vier Systeme:** System → Abmessungen → Lager und Gelenke → Lasten → Erweitert. „Weiter: …“ steht in Abmessungen und Lager, die Kurzfassung im Kopf überall rechts (auch in der Lasten-Karte).
- **Einfeld-/Kragträger (`k11Build`, else-Zweig):**
  - Länge (`bL`/`cL`) aus der System-Karte in „Abmessungen“ (Kurzfassung „L = 5 m“).
  - Neue Stufe „Lager und Gelenke“ mit Übersicht `.k-supinfo`: Einfeldträger Lager A Festlager, Lager B Loslager; Kragträger Lager A Einspannung, freies Ende. Kurzfassung „A △ · B ○“ bzw. „A ⊞ · frei“.
  - Lastknöpfe und Antippen in der Skizze bleiben in der System-Karte.
- **Federn und Setzungen:** `sxUI` legt sie bei allen Systemen in „Lager und Gelenke“ ab (vorher bei Einfeld-/Kragträger in „Erweitert“). Die Meldung „Federn/Setzungen“ steht in der Kurzfassung der Lager statt in „Erweitert“.
- **Durchlaufträger:** `#span-load-cards > .card` ohne eigenen Kasten (`!important` gegen die k5-Kartenregel). Je Feld steht eine Zwischenüberschrift „Feld n — Lasten“ mit Trennlinie, weiter aufklappbar.
- Neue Texte `free`/`freeEnd` in K11T (4 Sprachen). `k11Sum` nutzt für Einfeld-/Kragträger eine eigene Lagerliste, weil `SX_SUPS`, `k12` und `sxSupName` erst in einem späteren Skript entstehen (sonst ReferenceError beim ersten Aufruf).
- **Nicht dabei (bewusst, eigener Schritt):** Lasten in der Skizze antippen auch bei Durchlaufträger und Rahmen.
- **Tests:**
  - test_stufen_einheitlich.py neu (in run_all).
  - test_stufen: Einfeldträger mit allen Stufen.
  - test_federn: Federn in „Lager und Gelenke“.
  - test_calc_design2: Selektoren auf `.k-loads` eingeschränkt, fünf Karten.
  - sw.js `statiq-2026-11-15-1`.

## iPhone: Kopfzeile und Ergebnisleiste nach der Tastatur mitten im Bild — calc v0.11.48 · size v0.7.50 · ref v0.3.81 · projekt v0.1.42 (14.11.2026)

Rückmeldung mit Screenshot (Bemessung, iPhone hochkant, als App): Die schwarze Leiste „max η · maßgebend“ stand mitten im Bild, die Kopfzeile fehlte oben.

- **Deutung:** Nach dem Schließen der Tastatur bleibt der sichtbare Ausschnitt (visualViewport) gegen die Seite verschoben, ein bekannter iOS-Fehler. Feste und klebende Elemente richten sich nach der unverschobenen Seite: die Kopfzeile liegt über dem Bild, die Leiste etwa 380 px über dem unteren Rand (passt zur Tastaturhöhe). Am Gerät nicht nachgestellt, nur im Test mit nachgebautem visualViewport.
- **Behebung (Fußleisten-Skript in calc, size, ref, projekt):**
  - `resync()` scrollt um 1 px und zurück, wenn kein Feld mehr den Fokus hat und `visualViewport.offsetTop>0` oder die Höhe nicht zum Fenster passt.
  - Aufrufe: nach `focusout` eines Felds (120 und 450 ms) und bei `visualViewport`-`resize` nur, wenn die Höhe um mehr als 120 px wächst (Tastatur zu). Beim Ein-/Ausblenden der Safari-Leiste wird nicht nachgescrollt; das würde Schwungscrollen abbrechen.
- **Füller vor der Fußleiste:**
  - Wird nicht mehr erst auf 0 gesetzt und dann neu gemessen; neue Höhe = Fensterhöhe − (Ende − aktuelle Füllhöhe), gesetzt nur bei Änderung.
  - Maß ist `documentElement.clientHeight` statt `innerHeight`, damit eine offene Tastatur kurze Seiten nicht schrumpfen lässt.
- **Tests:** test_spalten +13: kein Nachscrollen ohne Versatz, Neuausrichten mit Versatz (Lage bleibt), kein Nachscrollen bei kleinem Höhensprung, Füller, Fußleiste schließt kurze Seiten ab. sw.js `statiq-2026-11-14-1`.
- Offen: am iPhone bestätigen lassen (Prüfliste).

## Menü am Handy quer nicht mehr gestaucht — calc v0.11.47 · size v0.7.49 · ref v0.3.80 · projekt v0.1.41 · rechtliches v0.1.19 (13.11.2026)

Rückmeldung: Am Handy quer wird das Burger-Menü zu gedrungen dargestellt, Schrift überlagert sich.

- **Ursache:** `.k5-menu` ist eine Flex-Spalte mit fester Höhe (top/bottom 10 px). Bei wenig Höhe hat Flex die Einstellungszeilen (`.k5-row.k5-col`: Bemessungsgrundlage, Sprache) und den Fuß zusammengeschoben, statt zu scrollen; die Titel lagen unter den Segmentknöpfen.
- **Behebung:** Im gemeinsamen k5-Block hat `.k5-menu > *` jetzt `flex-shrink:0`, in allen sechs Seiten gleich. Das Menü scrollt.
- **Tests:** test_spalten prüft auf allen sechs Seiten bei 844×390: keine Überlappung der Menüzeilen, keine zusammengeschobene Zeile, das Menü scrollt. Gegen den alten Stand schlägt die Prüfung fehl. sw.js `statiq-2026-11-13-4`.

## Schmale Seiten-Scrollleiste — calc v0.11.46 · size v0.7.48 (13.11.2026)

Rückmeldung (Desktop-App): Links eine schmale Scrollleiste (Eingabespalte), rechts eine breitere. Die breitere war die Leiste der ganzen Seite.

- Im selben Media-Block wie die eigenständigen Spalten ist jetzt `html { scrollbar-width:thin; }` gesetzt, damit alle Leisten gleich schmal sind. Nur am Rechner bzw. Tablet quer, nur in calc und size.
- test_spalten prüft `scrollbarWidth` für Seite und beide Spalten. sw.js `statiq-2026-11-13-3`.

## Wiederholen als Pfeil, Spalten scrollen für sich — calc v0.11.45 · size v0.7.47 (13.11.2026)

Wünsche: statt des Hinweises „Wiederholen“ ein gespiegelter Undo-Pfeil oben; am Rechner und quer am Handy beide Spalten getrennt scrollbar.

- **k5/undo.js:** Zweiter Knopf `#k5-redo` (Klasse `k5-undo k5-redo`, gleiches SVG mit `scaleX(-1)`) zwischen `#k5-undo` und `#k5-burger`. Er ist aus, solange nichts zu wiederholen ist (`title` „Nichts zu wiederholen“). Der Hinweis `.k5-undo-toast` ist entfallen. Hinterlegen der Felder bleibt, jetzt auch beim Wiederholen. Unter 381 px Breite sind die Knöpfe 40 px breit.
- **Spalten (size `@media (min-width:861px) and (min-height:541px)`, calc im Block `min-width:1000px`):**
  - `.col-in` und `.col-out` sind `height:calc(100dvh - var(--k-hdr-h) - 8px)` hoch, mit `overflow-y:auto`, `scrollbar-gutter:stable`, Innenrand 10 px und `margin:0 -10px` (Schatten nicht abgeschnitten).
  - Bewusst nicht `sticky`: Sonst schiebt sich die rechte Spalte beim Seitenscrollen über die Speichern-Leiste `.kbl` darunter (fiel in test_pdf auf).
  - Am Ende einer Spalte läuft das Mausrad an die Seite weiter, bis zur Speichern- und Fußleiste.
  - Handy quer (`data-quer`) unverändert, Handy hochkant unverändert eine Spalte.
- **Tests:**
  - test_spalten.py neu (Rechner, Tablet quer, Handy quer, hochkant; in run_all).
  - test_undo: Wiederholen-Knopf statt Hinweis.
  - test_design_k5: Kopfzeile darf `k5-redo` zeigen.
  - test_layout_rahmen: Auswahl gleich breit wie der Inhalt der Eingabespalte.
  - test_flip: keine hängengebliebene Mindesthöhe.
  - test_calc_ux: beide Spalten mit eigenem Scrollen.
  - sw.js `statiq-2026-11-13-2`.

## Rückgängig-Knopf — calc v0.11.44 · size v0.7.46 (13.11.2026)

Wunsch: ein Undo-Knopf oben links neben dem Menü-Knopf.

- **k5/undo.js (neu, selbst gehostet, in sw.js):** `kragrUndo({get, set, nav, navFns})` setzt einen Knopf `#k5-undo` vor `#k5-burger`: gleiche Größe, ausgegraut, solange es nichts zurückzunehmen gibt.
  - Verlauf: Vergleich des JSON-Stands nach jedem `change`, Klick und (verzögert 1,2 s) `input`. Bis 50 Schritte, nicht über das Neuladen hinaus.
  - Vor der ersten echten Bedienung (`pointerdown`/`keydown`/`focusin`) wird der Ausgangsstand nur nachgeführt. Die Seite baut beim Laden noch Felder auf (calc: Lastzeilen), sonst entstünde ein Schein-Schritt.
  - `nav`-Schlüssel (Reiter bzw. Nachweis) zählen nicht zum Vergleich. Ändert sich der Nav-Teil, wird der Stand still übernommen (size schreibt beim Wechsel Vorgaben in Felder). `navFns` hüllt `showTab` bzw. `setMat`/`setTyp`/`set…Mode` ein und prüft danach. Beim Zurücknehmen springt die Seite in den Reiter bzw. Nachweis der Änderung.
  - Beim Zurücknehmen zählt zuerst das gerade Getippte als Schritt (Feld verlassen, `check`).
  - Nach dem Zurücknehmen: Hinweis unter der Kopfzeile „Rückgängig gemacht · Wiederholen“ (4,5 s). Geänderte Felder werden kurz gelb hinterlegt (`.k5-undone`), zugeklappte Karten gehen auf (`k5refold` führt die Kurzfassung nach), und die Seite scrollt bei Bedarf hin. Neue Änderung verwirft „Wiederholen“.
  - Tastatur: Strg/Cmd+Z, Strg/Cmd+Umschalt+Z bzw. Strg+Y. In Eingabefeldern bleibt das Rückgängig des Browsers.
  - Der alte calc-Hinweis „Last gelöscht · Rückgängig“ (`#k-undo`) wird beim Zurücknehmen über den Knopf ausgeblendet.
  - Für Tests: `kragrUndoInfo()`.
- **calc.html:** Neue Funktion `k4Apply(d, tabToo)` (aus `k4Restore` herausgelöst). Anmeldung nach `k4Restore` mit `get:k4Snap`, `set:k4Apply+liveCalc+k2All+k4Save`, `nav:['tab']`.
- **size.html:** Anmeldung nach `load(); run();` mit `get:snapshot`, `set:apply+run+save`, nav = typ, mat und alle `*mode`.
- Nicht in Wissen, Rechenblätter und Startseite.
- **Tests:** test_undo.py neu (je Rechner und Handy; in run_all). test_design_k5: Kopfzeile darf in calc/size zusätzlich `k5-undo` zeigen. sw.js `statiq-2026-11-13-1`.

## Eingabekarten auch am Handy ohne Akkordeon — size v0.7.45 (12.11.2026)

Rückmeldung: Am Handy dürfen die Karten zuerst zugeklappt sein, sollen nach dem Öffnen aber offen bleiben.

- **k5-Block (`P==='size'`):** Der Klick auf einen Kartentitel schließt keine anderen Karten mehr, weder am Rechner noch am Handy. Der Klick-Hörer auf `.pick-menu, .seg button, [data-mode]` ruft nur noch `deco` auf. Vorher schloss er am Handy auch beim Tippen auf Seg-Knöpfe innerhalb einer Karte die übrigen offenen Karten.
- **Anfangszustand unverändert:** Am Handy ist beim Laden und nach einem Wechsel des Nachweises nur die erste Karte offen (`foldReset`), am Rechner sind alle offen (v0.7.44).
- **Tests:** test_size_ux (Handy: zweite Karte öffnen lässt die erste offen; neue Eingabe schließt nichts), test_design_k5 („andere Karte öffnen lässt die erste offen“). sw.js `statiq-2026-11-12-5`.

## Eingabekarten am Rechner bleiben offen — size v0.7.44 (12.11.2026)

Rückmeldung: In der Bemessung (Rechneransicht) klappten sich die Felder der linken Spalte von selbst wieder ein.

- **Zweispaltig (≥ 861 px):** kein Akkordeon mehr. Im k5-Block (`<script data-k5>`, Teil `P==='size'`) prüft `WIDE()` per `matchMedia('(min-width:861px)')`. Klick auf einen Kartentitel klappt nur diese Karte auf oder zu; beim Laden und beim Wechsel über Auswahl oder Seg-Knöpfe wird nichts geschlossen. `foldReset` (Block `data-foldreset`) öffnet am Rechner alle Eingabekarten, am Handy wie bisher nur die erste.
- **Handy (einspaltig):** unverändert, immer nur eine Karte offen.
- Der k5-Block ist in allen Seiten gleich geändert (test_rahmen_einheitlich).
- **Tests:** test_size_ux neu gefasst (Rechner: alle offen, einzeln zuklappen, Kurzfassung, Wechsel, Neuladen; Handy: Akkordeon wie bisher), test_size_st_erweitert öffnet die Karte Schnittgrößen nur, wenn sie zu ist. sw.js `statiq-2026-11-12-4`.

## Berichtsfuß mit kragr-Adresse — calc v0.11.43 (12.11.2026)

- Fuß des Schnittkräfte-Berichts (steht im PDF jetzt auf jeder Seite) zeigte noch `valentinmaras.github.io/statiq`, jetzt `valentinmaras.github.io/kragr`. Sonst kommt die alte Adresse nirgends mehr vor. sw.js `statiq-2026-11-12-3`.

## PDF: Kopf auf jeder Seite, Blanko überall, „=“ bündig — calc v0.11.42 (12.11.2026)

Rückmeldung zum zweiten PDF vom iPhone: Ausrichtung anpassen, Blanko-Hintergrund überall, jede Seite mit dem Kopf der ersten.

- **„=“ bündig (k5/pdf.js):** html2canvas setzt den hängenden Einzug von `.eq-r` (negatives `text-indent`) falsch um, die erste Zeile stand versetzt. Während der Aufnahme gilt `body.kragr-pdf .eq-r{text-indent:0;padding-left:0}`. Bildschirm und Druck unverändert.
- **Blanko (calc.html):** `.rb-grid` ohne Karo (nur noch Abstand), die Druckregel dazu entfällt. Der Bericht der Bemessung war schon blanko.
- **Kopf auf jeder Seite (k5/pdf.js):** Das Schriftfeld `.rb-sf` wird einmal vorab aufgenommen und ab Seite 2 oben eingesetzt (`headH` + 14 px Abstand); `breaks(el,pageH,nextH)` rechnet ab Seite 2 mit der kürzeren Höhe. Im PDF ist das Schriftfeld immer einzeilig (vier Spalten), auch bei Handybreite.
- **Fußzeile:** `.rb-foot` wird während der Aufnahme ausgeblendet (`data-kragr-pdf-off`, danach zurückgesetzt); der Text des ersten Feldes steht als Seitenfußzeile links auf jeder Seite, rechts die Seitenzahl. Vorher stand der Fuß teils allein auf einer letzten Seite.
- **Überschriften:** `HEAD`-Elemente (`.rb-h`, `.rb-dia-t`, `.st-h`, h1–h4) bleiben nicht allein am Seitenende: zwischen Überschrift und Beginn des folgenden Blocks wird nicht getrennt.
- **Tests:** test_pdf.py +4 (Schriftfeld vorab, kürzere Folgeseiten, Fuß aus/an, kein Karo). sw.js `statiq-2026-11-12-2`.

## Anmerkungen aus dem ersten PDF vom iPhone, Rechenblätter ohne Auswahlmenü — calc v0.11.41 · projekt v0.1.40

- Valentin hat ein PDF vom iPhone mit vier Anmerkungen geschickt. `k5/pdf.js`: jede SVG im Bericht wird vor der Aufnahme selbst gerastert (serialisieren → Bild → Canvas) und für die Aufnahme durch das Canvas ersetzt, danach zurück — html2canvas zeichnete die Systemskizze verschoben und abgeschnitten (zweites Feld fehlte) und das „r“ der Wortmarke versetzt. Dazu `text-size-adjust:100 %` während der Aufnahme (iPhone vergrößerte Fließtext, Schritt-Überschriften blieben winzig).
- calc: Streckenlast-Beschriftungen am Durchlaufträger werden nur noch innerhalb eines Feldes gestaffelt (q1 und q2 in verschiedenen Feldern auf gleicher Höhe). Der Verweis „Integraltafel in Wissen“ (`a.k-reflink`) erscheint nicht mehr im Rechenblatt, im Rechenweg der App bleibt er.
- Rechenblätter: Kopfkarte über die ganze Breite, ohne Auswahlmenü (klein „Schnittkräfte + Bemessung“, groß die Anzahl); Filter nach Modul und sein Speicher entfallen; leere Liste über die ganze Breite.
- Tests: `test_pdf.py` +2 (SVG zurück, Verweis verborgen, Aufnahme nur mit gerasterten Bildern), `test_rechenblaetter.py` Kopf statt Menü (4 Prüfungen weniger).

## Stufen ohne Nummern, Modulnamen im Menü der Startseite — calc v0.11.40

- Valentin: Die Nummern ① ② ③ an den Stufen in Schnittkräfte entfallen (`.k-stn` ausgeblendet; Markup bleibt). Im Menü der Startseite standen noch „calc / size / ref“, weil `window.kmod` dort fehlte — jetzt wie in den Apps (Schnittkräfte, Bemessung, Wissen; EN/FR/ES).

## Handy-Skizzen, Eingabe während der Abhilfe-Suche, strenger Gesamtlauf — size v0.7.43

- **Zweiteilige Skizzen am Handy untereinander** (`figStack()` in size): Passt die Skizze in `#fig` nur unter 72 % ihrer Zeichenbreite in die Karte, wird sie an der breitesten leeren Stelle zwischen den Teilen (Querschnitt | Ansicht) in zwei SVG mit eigenem Bildausschnitt geteilt; Elemente der anderen Hälfte werden entfernt, leere Ränder oben/unten abgeschnitten. Texte zählen als Einheit (samt tspan). Die Lupe zeigt weiter die ganze Skizze (`#fig._orig`). Neu bei Größenänderung (ResizeObserver).
- **Zugkraftdeckungsbild** im Rechenweg: Zeichenbreite 400 statt 520 und am Handy bis an den Kartenrand (`svg.k-wide`), Schrift gut 7 statt 6 px.
- **Eingabe während der Abhilfe-Suche** (Ursache des „55“ im Test): Die Suche schrieb Probewerte in die Eingabefelder und setzte sie zurück; ein Feld, in dem gerade getippt wurde, verlor dabei Markierung und Schreibmarke. Jetzt wird der Probewert bei Zahlenfeldern nur vorgespiegelt (Eigenschaft am Element), zurückgeschrieben wird nur Geändertes. Test in `test_size_abhilfe.py`.
- **run_all.py**: bricht ab, wenn playwright/shapely/scipy/numpy fehlen; übersprungene, abgestürzte oder leere Testdateien zählen als Fehler; schlägt eine Datei fehl, läuft sie ein zweites Mal, und der Lauf meldet „erst im zweiten Anlauf grün“.
- **Startseite**: Fußleiste im Aufbau der Apps (Linie, Hinweis, Prüfsatz, Name · Impressum · Versionen); auf kleinen Handys (Höhe ≤ 700 px) entfällt der Prüfsatz, damit die Seite ohne Scrollen passt.

## PDF-Datei statt Druckdialog — calc v0.11.39 · size v0.7.42 · ref v0.3.79 · projekt v0.1.39 · rechtliches v0.1.18

- Valentin: Am iPhone (installierte App) ließ sich das PDF nicht teilen oder speichern. Entscheidung: echte PDF-Datei im Browser. Neues `k5/pdf.js` (lädt `k5/html2canvas.min.js` 1.4.1 und `k5/jspdf.umd.min.js` 2.5.2 erst beim ersten Gebrauch; beide MIT, selbst gehostet, im Service Worker).
- Knöpfe `data-kragr-pdf="#report"` (Rechenblätter, Bericht in Bemessung) bzw. `#report-content` (Bericht in Schnittkräfte); Name aus `data-kragr-pdf-name` (Position). Ablauf: alle `@media print`-Regeln der Seite gelten während der Aufnahme (Schriftfeld, Karo, zwei Spalten), Bericht auf 760 px Breite, Umbrüche an Blockkanten (nie durch Zeilen, Bilder, Tabellenzeilen, Schrittköpfe), je Seite ein JPEG auf A4 mit 12 mm Rand und Seitenzahl; Hinweis „PDF wird erstellt …“ deckt die Seite währenddessen ab.
- Rechner: Download sofort. Handy (navigator.canShare mit Dateien): erster Tipp „PDF erstellen“, zweiter Tipp „PDF teilen“ öffnet das Teilen-Menü — Safari erlaubt `navigator.share` nur direkt nach einem Tipp, nicht nach der Rechenzeit. Anderer Bericht im selben Fenster → neu erstellen.
- Einschränkung: Text in der PDF ist Bild (nicht durchsuchbar). Strg+P druckt weiterhin die Druckansicht.
- Texte „als PDF drucken“ → „als PDF teilen“ (Menü und Hinweis in Rechenblätter, alle Sprachen). Lizenzen in rechtliches ergänzt.
- Neuer Test `test_pdf.py` (10).

## Einheitlicher Seitenschluss und Startseite in App-Breite — calc v0.11.38 · size v0.7.41 · ref v0.3.78 · projekt v0.1.38

- Valentin: unten sahen Bemessung und Schnittkräfte verschieden aus, die Startseite war schmaler. Jetzt schließt jede App-Seite gleich ab: Fußleiste (gemeinsames Skript, in calc/size/ref/projekt identisch) mit drei Zeilen — Hinweis, „Impressum · Datenschutz · Hinweise“, „kragr · ‹Modul› v‹Version› · Fehler gefunden? Bitte melden.“ (Modulname je Sprache aus der Datei, Version aus `.app-header .version`). Breite wie der App-Rahmen (1180 px, Rand 24 px, Handy 16 px); `body` ohne `padding-bottom`, die Leiste ist das Letzte auf der Seite.
- Entfallen: `#k-verfoot` (calc/size, Mono-Zeile unter der Leiste), die vier Fußnoten `data-foot` in calc, die Wissen-Fußnote samt `#ref-foot` (`footnote()` liefert ''). „Fehler melden“: `window.kragrFehler` je App (calc mit System, size mit Eingaben, ref mit Thema), sonst einfache E-Mail (`kragrFehlerHref`). Der Link in der size-Karte „Umfang und Grundlagen“ bleibt.
- Ränder am Handy: calc-Auswahl (`nav.calc-top`) und Wissen (`.layout > .main`) mit 16 px wie Bemessung/Rechenblätter (vorher 20 bzw. 32 px).
- Startseite: `.header/.hero/.modules/.footer` mit Breite und Rand des App-Rahmens (vorher 760 px), Modulkarten ohne negativen Rand.
- Tests: `test_vertrauen` (Fußleiste gleich in vier Apps, gleiche linke Kante Startseite/Apps bei 1280 und 390 px), `test_design_kragr` (Version in der Fußleiste).

## Auswahlmenü: aktueller Bereich bleibt gemerkt — calc v0.11.37 · size v0.7.40 · ref v0.3.77

- Valentin: In Bemessung und Schnittkräfte klappten Bereiche wieder ein. Ursache: Der beim Öffnen automatisch offene aktuelle Bereich stand nicht im gemerkten Zustand; nach einer Auswahl in einem anderen Bereich war er nicht mehr „aktuell“ und klappte zu. `buildPick` trägt den aktuellen Bereich jetzt mit `pickOpenSet(…, true)` ein (alle drei Apps). Zu bleibt ein Bereich nur, wenn man ihn selbst zuklappt.
- `test_handy_durchklick.py` +3: nach Auswahl in einem anderen Bereich ist der vorherige beim Wiederöffnen noch offen (Bemessung, Schnittkräfte, Wissen; schlägt mit dem alten Stand fehl).

## Auswahlmenü ohne Themenanzahl — calc v0.11.36 · size v0.7.39 · ref v0.3.76

- Valentin: „17 Themen“ usw. im Auswahlmenü weglassen. Die rechte Angabe am Bereichskopf (`.pick-hc`) zeigt nur noch im aktuellen Bereich das gewählte Kapitel bzw. den gewählten Nachweis/das System, sonst nichts — in Wissen, Bemessung und Schnittkräfte gleich. Schlüssel `topics`/`nTopics` bleiben in den Sprachdateien (ungenutzt).
- `test_wissen_allgemein`: Prüfung „keine n Themen“ jetzt an den Köpfen des Auswahlmenüs.

## Auswahl in Schnittkräfte wieder volle Breite — calc v0.11.35 · size v0.7.38 · ref v0.3.75 · projekt v0.1.37

- Valentin (iPhone): Auswahlmenü in Schnittkräfte zu schmal. Ursache war die Fußleisten-Änderung (v0.11.33): `body` als Flex-Spalte schrumpfte zentrierte Blöcke mit `margin:auto` auf Inhaltsbreite (`nav.calc-top` 254 statt 335 px). Jetzt bleibt `body` ein Block; das Fußleisten-Skript setzt die Höhe des Füllers `.k-fill` per Skript (Fensterhöhe minus Ende der Leiste samt `padding-bottom` des body), neu berechnet über ResizeObserver auf `body`, `resize`, `load`, `hashchange`.
- `test_handy_durchklick.py` prüft zusätzlich: Auswahl oben ≥ 80 % der Breite in Schnittkräfte, Bemessung, Wissen, Rechenblätter (je Sprache).

## Auswahlmenü ohne Akkordeon — calc v0.11.34 · size v0.7.37 · ref v0.3.74

- Valentin: aufgeklappte Bereiche im Auswahlmenü sollen nicht wieder zuklappen. Klick auf einen Bereichskopf klappt nur diesen auf oder zu, die anderen bleiben, wie sie sind. Aufgeklappte Bereiche merkt sich jede App in `localStorage` (`kragr-pick-open-calc|size|ref`, Helfer `pickOpenGet`/`pickOpenSet`); beim Öffnen sind der aktuelle Bereich und die gemerkten offen. Wissen: Filter leeren stellt denselben Zustand wieder her.
- Tests: `test_ref_layout` (+3), `test_size_ux` (+1, setzt den gemerkten Zustand vor dem Abschnitt zurück), `test_calc_ux` (+1).

## Fußleiste immer ganz unten — calc v0.11.33 · size v0.7.36 · ref v0.3.73 · projekt v0.1.36

- Valentin: Versionszeile und Haftungsleiste sollen auf kurzen Seiten (z. B. Wissen-Start, leere Rechenblätter) ganz unten stehen. Das Fußleisten-Skript (in calc, size, ref, projekt gleich) macht `body` am Bildschirm zu einer Flex-Spalte mit `min-height:100dvh` und setzt vor die Leiste einen Füller `.k-fill` (flex 1). Steht ein Element `body > [data-bottom]` davor, kommt der Füller vor dieses Element. Druck unverändert (Leiste und Füller ausgeblendet).
- Wissen: neue Zeile `#ref-foot` (data-bottom) nach `.layout`; `render()` verschiebt die Versionszeile `.footnote` aus `#main` dorthin.

## Wissen-Startseite nur mit Suche — Wissen v0.3.72

- Valentin: Kacheln auf der Startseite von Wissen sind doppelt zur Auswahl oben. `viewFaecher()` zeigt nur noch Suchfeld, Suchergebnisse und Fußnote; die Fächer erreicht man über „Thema wählen ▾“. CSS-Regel `.home-tiles` für ≥ 1000 px entfernt.
- Tests: `test_ref_layout` (Desktop und Handy: Suche ohne Kacheln), `test_ref` (ungültige Adresse → Suche), `test_wissen_allgemein` (Prüfung der Kachel-Unterzeilen entfällt, 1 Prüfung weniger).

## Prüfliste Durchklicken — Schnittkräfte v0.11.32 · Wissen v0.3.71

- Prüfliste (Claude Doc), Teil „Durchklicken“: 111 Punkte belegt/überholt und abgehakt, 4 korrigiert (offen mit Vermerk), 23 offen (nur am eigenen Handy, eigene Einschätzung oder Recht/Marke).
- Neuer Test `test_handy_durchklick.py` (24): alle Bemessungs-Modi (Grund- und Zusatzmodi), alle Wissen-Themen, vier Systeme, Startseite, Rechenblätter, Rechtliches in 360 px (DE) und 390 px (EN/FR/ES) — keine Seitenfehler, kein waagerechter Überlauf, keine Beschriftung außerhalb einer Skizze, keine überlappenden Beschriftungen, Skizzenschrift ≥ 6,5 px (Bemessung wegen Lupe ≥ 4,5 px), Karte „Umfang und Grundlagen“ in jedem Modus.
- Wissen: Seitentitel trennen lange Wörter (`hyphens:auto`, vorher bis 28 px Überlauf am 360-px-Handy); `skDreigelenk` untereinander statt nebeneinander (340 breit, vorher 5–6 px Schrift); `skSpannung` Beschriftung „Querschnitt“ unter das Maß b; `skKeller` Maß h weiter rechts (lange Übersetzungen von „Druckbogen“); Fachwerk-Legende beginnt bei x = 130 (FR „[kN]“ war abgeschnitten); Steinmaße mit 10,5 px und mehr Abstand.
- Schnittkräfte: Rechenblatt-Druck — Schritte mit mehr als 11 Zeilen dürfen umbrechen (`.rb .st:has(.st-f > :nth-child(12))`), Kopf und Einzelzeilen bleiben zusammen; Rahmen-PDF 5 statt 6 Seiten.
- Startseite: englische Unterzeile der Kachel Rechenblätter „Internal forces + Design“ (stand noch alt im HTML), Prüfhinweis „über 2.000“ statt „über 1.500“ in allen Sprachen.
- Offen als Vorschlag: Querschnittskizzen in Bemessung (Balken, Unterzug, Platte, Durchstanzen, Holzverbindung, Schweißnaht) haben am 360-px-Handy 5–6 px Schrift.

## Prüfliste Normwerte abgearbeitet — size v0.7.35 · ref v0.3.70

- Prüfliste (Claude Doc) im Teil „Normwerte“ durchgesehen: 83 Punkte belegt und abgehakt (Urteil und freie Quelle als Absatz „Nov. 2026: …“ am Punkt), 20 korrigierte Punkte bleiben offen mit Vermerk, 53 offen mit Vermerk (meist „frei nicht belegt“). UI-Durchklicken und Markenrecherche nicht angefasst.
- **Haftscherfestigkeit f_vk0 nach DIN EN 1996-1-1/NA** statt EN-Empfehlung (size `readMW`, ref `mwFest`): NM II 0,08 · IIa 0,18 · III 0,22 · IIIa 0,26 · DM 0,22 N/mm² (Lücking Tab. 8, KS-Themenheft 9 Tafel 18). Reibung 0,4·σ_d und Grenze 0,065·f_b bleiben nach EN; neue Anmerkung in size, Tabelle auf der Wissensseite Schubwand mit NA-Werten.
- **Frostempfindlichkeit nach ZTV E-StB** (ref, Tabelle Bodengruppen): UL/UM/UA F3, neu OU F3 und OT/OH/OK F2 (Quelle: Lernkarte zur ZTV E-StB, Nachprüfung an ZTV E-StB 17 Tab. 1 empfohlen).
- Tests: `test_size_mauerwerk.py` Schub mit f_vk0 0,22, `test_ref_mauerwerk.py` mit NA-Zuordnung; verwaister Übersetzungsschlüssel (alte NA-Anmerkung) aus size.en/fr/es entfernt.

## Lastfallüberlagerung im Rechenkern — calc v0.11.31

- Beiwerte (`LF_TYPES`, `LF_PSI`, `LF_PSI_S/W/T`, `LF_GSUP`, `LF_GINF`, `LF_GQ`, `LF_GINF_CH`, `LF_XI`) und die Überlagerung liegen jetzt in `solver.js`: `lcRules({na, cat, psiCH})` baut die Regeln je Bemessungsgrundlage (DE/AT/FR wie EN, UK 6.10a/b mit ξ, ES und CH γ_G,inf 0,80, CH ψ0·Q_k ohne γ_Q, ψ0 eingegeben, leer 1,0), dazu `lcOptions`, `lcFac`, `lcAt`, `lcSample`, `lcCombine` ohne Seitenzugriff.
- calc.html behält Oberfläche, Hülle `lfRun`, Anzeige, Bericht und die alten Namen als dünne Hüllen (`lfRules(t)` liest Land, Kategorie und ψ0-Felder; `lfPsi`, `lfOptions`, `lfFac`, `lfAt`, `lfCombine`, `lfSample` rufen den Kern). `lfPsiCH` entfällt.
- `test_solver.py` jetzt 18 Prüfungen, neu u. a. Regeln je Land, Anzahl der Kombinationen, Einfeldträger mit G/Q/S gegen Handrechnung (max M = 77,34 kNm, Leiteinwirkung Schnee; min M = 31,25 kNm; max V_A = 61,88 kN) und CH-Begleiteinwirkung ohne γ_Q (71,88 kNm).

## Laschenstoß und Rechenkern solver.js — calc v0.11.30 · size v0.7.34 · ref v0.3.69

- **Laschenstoß** (Valentin: Momentaufteilung nach Steifigkeit): neuer Modus Stahl → `lasche` in „Bemessung“ (`readLS`/`validateLS`/`nachweiseLS`/`figLS`, `PA['stahl/lasche']`, Felder `ls-*`, i18n `ls001`–`ls022`). Geschraubter Universalstoß eines Walzträgers, Kategorie A, Gewinde in der Scherfuge: M_w = M·I_w/I_y, Gurte F_f = (M − M_w)/(h − t_f); Gurtschrauben ein- oder zweischnittig (Außen- bzw. Außen- und Innenlaschen, Innenlaschenbreite (b − t_w)/2 − r abgerundet auf 5 mm), Lochleibung im dünneren Teil, β_Lf für lange Verbindungen; Laschen und Zuggurt im Lochquerschnitt (0,9·A_net·f_u/γ_M2); Stegschrauben zweischnittig mit V, M_w und Versatz V·e über Σr², Lochleibung mit dem kleinsten Abstand in beiden Richtungen (sichere Seite); Steglaschen elastisch mit ρ bei V > 0,5·V_pl. Abhilfe über n₁, n_v, Schraube, Klasse, Laschendicken. Für Länder außer DE wie Stirnplatte/Anschluss nicht hinterlegt.
- Wissen: `stahlbau/verbindungen/lasche` mit Rechner `updateLasche`/`lsrRechnung` (gleiche Formeln), Skizze `skLasche`, Verweis auf „Bemessung“.
- **Rechenkern getrennt:** `solver.js` (neu, im Offline-Speicher) enthält Weggrößenverfahren und Abtastung (`frameBuildModel`, `frameSolveDSM`, `frameSample*`, `lineBuildModel`, `lineSolve`, `lineArrays`, `tempRows`, Satteldachgeometrie, `supportDOF`) und neue reine Schnittstellen `frameSolve(inp)` (Modell, Lösung, Abtastung, Lagerkräfte) und `frameIndeterminacyOf(inp)`; kein Zugriff auf die Seite, als `KragrSolver` und über `module.exports` in Node nutzbar. calc.html lädt die Datei vor dem Hauptskript; `calculateFrame` liest nur noch Eingaben, ruft `frameSolve` und zeichnet; `frameEffectiveHinges`/`frameIndeterminacy` lesen über `frameGeomInp()` und rechnen im Kern. `FRAME_SOLVE_RAW` und die Mitschnitt-Hülle um `frameSolveDSM` (Lastfälle) funktionieren unverändert. Die Harnesses `harness.js`/`harness_beam.js` laden solver.js neben der übergebenen Seite.
- Tests: `test_size_lasche.py` (15, unabhängige Handrechnung in Python), `test_wissen_lasche.py` (9), `test_solver.py` (12: Node ohne Seite, Referenzfälle DLT und eingespannter Rahmen, Unbestimmtheit, Seite = Kern).

## Wissen, Pakete Stahlbeton, Holz, Mauerwerk — ref v0.3.68

- Stufen 2 bis 4 des Wissen-Ausbaus (nach Grundbau). Rechner wie in size (gleiche Formeln und Beiwerte), je Thema Skizze und Verweis auf „Bemessung“ mit Bericht.
- Stahlbeton: `stahlbeton/bemessung/platte2` (zweiachsig gespannte Platte, Marcus; `updatePlatte2`, `skPlatte2`), `stahlbeton/bewehrung/zugkraft` (Zugkraftdeckung mit Versatzmaß a_l, Staffelung; `updateZugkraft`, `skZugkraft`), `stahlbeton/stuetzen/zweiachsig` (EN 1992-1-1, 5.8.9 mit Exponent a; `updateZweiachsig`, `skZweiachsig`).
- Holz: neues Kapitel `details` „Ausklinkungen, Durchbrüche, Sonderformen“ vor „Verbindungen“ mit `ausklinkung` (k_v Gl. 6.62), `durchbruch` (NA, NCI NA.6.7: Grenzen, F_t,90, rechteckig/rund), `sattel` (Satteldachträger: Rand k_m,α, First k_l, Querzug k_vol/k_dis), `querzug` (NA, NCI zu 8.1.4). Gemeinsame Helfer `hoDesign`, `hoSteps`.
- Mauerwerk: neues Thema `mauerwerk/bemessung/ausfach` (Ausfachungswand nach DIN EN 1996-3/NA, Tab. NA.C.1, vierseitig gehalten, wie size `nachweiseAF`; `updateAusfach`), Skizzen für Teilflächenpressung, Kellerwand, Schubwand und Ausfachung (`skTeilfl`, `skKeller`, `skSchub`, `skAusfach`), Verweise auf „Bemessung“ für Teilfläche und Schubwand.
- Übersetzungen EN/FR/ES in `lang/ref.*.js`; Verweisnamen wie die size-Modi (z. B. „Double-tapered beam“, „Infill wall“).
- Tests `test_wissen_stahlbeton2.py` (11), `test_wissen_holz2.py` (12), `test_wissen_mauerwerk2.py` (11) mit von Hand nachgerechneten Sollwerten (z. B. Ausklinkung k_v = 0,530, η = 0,851; Durchbruch F_t,90,Rd = 6,34 kN; Ausfachung A_zul = 15,09 m²); jetzt in `run_all.py`.

## Wissen, Grundbau-Paket — ref v0.3.67

- Valentin hat Wissen-Ausbau in vier Paketen gewählt (Grundbau, Stahlbeton, Holz, Mauerwerk): Themen, die „Bemessung“ rechnet, Wissen aber nicht erklärte. Stufe 1 = Grundbau.
- Neu: `grundbau/flach/auftrieb` (UPL, Rechner `updateAuftrieb`, Skizze `skAuftrieb`), Kapitel `stuetz` „Stützbauwerke und Baugruben“ mit `stuetzwand` (Winkelstützwand: Coulomb `kaCoul`, Kippen über Lage der Resultierenden, Gleiten; `updateStuetz`, `skStuetzwand`) und `spundwand` (Blum wie size `nachweiseSQ`; `updateBlum`, `skBlum`), Kapitel `pfahl` „Pfahlgründungen“ mit `axial` (R_b + R_s, γ_t 1,40 wie size; `updatePfahl`, `skPfahl`). Neue Kapitel hinter „Böschungen“, damit die bisherigen Nummern bleiben (Böschungen weiter 7.6).
- Rechner wie in size (gleiche Formeln und Beiwerte), dazu Verweise auf „Bemessung“ mit Bericht.
- Übersetzungen EN/FR/ES direkt in `lang/ref.*.js` (`ttx`), Werkzeuge im Scratchpad (Sammeln der Einheiten, Prüfen auf deutsche Reste); „EA-Pfähle“ in Übersetzungen als „German pile recommendations (EA Piles)“, damit keine Umlaute stehen bleiben.
- Test `test_wissen_grundbau2.py` (13) mit unabhängig nachgerechneten Sollwerten (z. B. Blum t_0 = 4,425 m, M_max,d = 164,9 kNm/m; Pfahl R_c,d = 2630,5 kN).

## Grundbau Spanien (Flachgründung) — calc v0.11.29 · size v0.7.33 · ref v0.3.66 · projekt v0.1.35

- Quelle: AN/UNE-EN 1997-1 (Ministerio de Transportes, frei): Nachweisverfahren 2 für Fundamente, Wände, Pfähle; γ_R,v = 2,15 (Hochbau, 1,85 sonst), γ_R,h = 1,10, γ_R,e Wände 2,0; Böschungen Verfahren 3.
- `NA_V.es`: `gRv:2.15`, `gbEN:true`; `NA_COVER.es['grund/flach'] = ['gfsohle','gfgb']`. Grundbruch-Titel und Beiwert-Überschrift bei `gbEN` „EN 1997-1, Anhang D“ mit Hinweis, dass Anhang D und DIN 4017 bei waagerechter Sohle und waagerechtem Gelände dieselben Beiwerte liefern (N_γ = 2·(N_q − 1)·tan φ ↔ N_b0). `grundbruchSteps` nimmt `o.gRv`.
- Nicht hinterlegt (Hinweis): Exzentrizität (Regel aus DIN 1054), Gleiten (EN 6.5.3: δ = φ′_cv, kragr hat nur φ′), Stützwand und übrige Grundbau-Bereiche. Neigungsbeiwerte weiter mit charakteristischen Lasten.
- Test: 2 ES-Prüfungen (R_n,d = 3379,5/2,15 = 1571,9 kN < V_d = 1936,0 kN). sw.js `statiq-2026-11-08-1`.
- Für AT/FR/UK Grundbau: SCIA-Hilfe hat Länderseiten zu EN 1997 (help.scia.net/25.0/en/national_annexes/en1997/…); Abruf braucht Valentins Freigabe des Links.

## Biegedrillknicken Frankreich, k_c Spanien — calc v0.11.28 · size v0.7.32 · ref v0.3.65 · projekt v0.1.34

- FR (`ltb:'fr'`, `bdk` jetzt in `NA_COVER.fr`): gewalzte I-Profile nach NF EN 1993-1-1/NA 6.3.2.3 — λ̄_LT,0 = 0,2 + 0,1·b/h, β = 1, α_LT = 0,4 − 0,2·(b/h)·λ̄_LT² ≥ 0; zwei unabhängige Quellen (Oasys GSA, calculpro.fr: IPE λ̄_LT,0 = 0,25, α_LT = 0,30 bei λ̄ = 1). f = 1 (sichere Seite). Interaktion (laut Oasys Anhang A) bleibt Hinweis.
- ES: Tab. AN/6 im Ministeriums-PDF enthält dieselben k_c-Werte in derselben Reihenfolge wie EN-Tab. 6.6 (1,0; 1/(1,33 − 0,33ψ); 0,94; 0,90; 0,91; 0,86; 0,77; 0,82) → f wird jetzt wie bei DE angesetzt (IPE 300, Gleichlast: f = 0,970, M_b,Rd = 112,7 kNm statt 109,4).
- Tests in `test_na_grundlage.py` angepasst (FR Biegedrillknicken: χ_LT = 0,700, M_b,Rd = 103,4 kNm). sw.js `statiq-2026-11-07-6`.

## Prüfliste nachgearbeitet: Spanien nach CTE, Deckung FR/ES bestätigt — calc v0.11.27 · size v0.7.31 · ref v0.3.64 · projekt v0.1.33

- Spanien, Schnittkräfte (Entscheidung Valentin): CTE DB-SE (2019) statt EN-Empfehlung — Gl. 4.3, Tab. 4.1 γ_G 1,35 / günstig 0,80, γ_Q 1,5; Tab. 4.2 ψ0 wie EN, ohne Lager-Kategorie (Auswahl A, B, C, D, F, H). `lfTx` nimmt bei ES Schlüssel mit Endung ES (titleES, resES, formulaES); `esNote` entfallen. Quelle: CTE DB-SE (Normatia-Abschrift des amtlichen Textes).
- Frankreich, Deckung bestätigt: LCPC-Leitfaden „Enrobage“ (Univ. Gustave Eiffel) — S4 Referenzklasse, Tab. 4.4N (X0 10, XC1 15, XC2/3 25, XC4 30, XD1/XS1 35 …), Tab. 4.3NF nur Abminderungen (außer 100 Jahre), Δc_dev Vorgabe 10 mm → kragr unverändert, sichere Seite.
- Spanien, Deckung bestätigt: Ministeriums-Leitfaden „Guía para la determinación de recubrimientos“ (2022): S4 X0 15, XC1 15, XC2 20, XC3 20, XC4 25 mm; XD/XS bleiben offen (Spalten im PDF nicht zuordenbar).
- Spanien, w_max: XC1 steht in Tab. AN/9 in beiden Zeilen; Fußnote 4: 0,4 mm nur für trockene Innenbauteile (EHE-Klasse I) → kragr nimmt 0,3 mm (sichere Seite, XC1 umfasst auch „ständig nass“).

## Bemessungsgrundlage Schweiz (Teil 1) — calc v0.11.26 · size v0.7.30 · ref v0.3.63 · projekt v0.1.32

- Die Schweiz rechnet nach SIA 260–267, nicht nach Eurocode mit NA; die SIA-Normen sind nicht frei zugänglich. Valentin hat entschieden: CH aktiv, Schnittkräfte nach SIA 260, Bemessung als Hinweis, bis Quellen da sind.
- Belegt: SIA 260 Typ 2 mit γ_G = 1,35 (günstig 0,80), γ_Q = 1,5, Begleiteinwirkungen ψ0·Q_k ohne γ_Q (SIA 260, 4.4.3.4, Gl. 16; Quellen: Beschreibung des Kombinations-Tools josija-nydegger.github.io PR #5, SOFiSTiK-Normenbeispiel „Überlagerung nach SIA 260“ mit γ_G,günstig 0,80). Für SIA 262 belegt (SIA-Vernehmlassungsentwurf prSIA 262:2024, EPFL Muttoni 2003): γ_c 1,5, γ_s 1,15, τ_cd = 0,3·√f_ck/γ_c — noch nicht verwendet.
- calc: `lfCH()`, `lfPsiCH()`; je System Eingaben `lf-psi-<t>-Q/S/W/T` (`.k-lfpsi`, nur bei CH sichtbar, statt Nutzlast-Kategorie); leer = 1,0 (sichere Seite). `lfOptions` γ_G,inf 0,80, `lfFac` Begleitlast = ψ0, `lfFormula` zeigt „0,7·Q“ statt „1,5·0,7·Q“. `lfTx` nimmt bei CH Schlüssel mit Endung CH (titleCH, resCH, formulaCH). k5 `naSet` ruft `lfCfgUI` für alle Systeme.
- k5: `NA_ON` mit `ch`, `NA_COVER.ch` leer → alle Bemessungsnachweise als Hinweis. Menü-Untertitel bei CH „Schweizer Normen (SIA)“ (`naSub()`, `naSCH`); `cCH` DE „die Schweiz“, FR „la Suisse“ (für „Für die Schweiz …“).
- Test `test_na_grundlage.py`: Menütests angepasst (alle Länder wählbar), 6 CH-Prüfungen (z. B. 1,35·15,625 + 0,7·12,5 + 1,5·12,5 = 48,59 kNm; V_min = 0,80·12,5 = 10,00 kN). sw.js `statiq-2026-11-07-4`.

## Bemessungsgrundlage Spanien (Teil 1) — calc v0.11.25 · size v0.7.29 · ref v0.3.62 · projekt v0.1.31

- Quellen: die spanischen Anejos Nacionales stehen frei beim Ministerio de Transportes (cdn.mitma.gob.es …/carreteras/normativa/AN_UNE-EN 1992-1-1.pdf, Okt. 2015; …/AN_UNE-EN 1993-1-1.pdf, Feb. 2013; …/AN_UNE-EN1990.pdf), gegengelesen mit der SCIA-Hilfe „Spain“.
- `NA_ON` um `es` erweitert; `NA_V.es` mit Kommentar aller Werte in k5.js. UK bekommt `crack:'en'`; `enF` in `rissbreiteQS` hängt jetzt an `naV('crack')`.
- Schnittkräfte: Der NA zu UNE-EN 1990 legt Anhang A1 (Hochbau) noch nicht fest („pendientes de determinación“) → Rechnung mit EN-Empfehlung (= DE-Werte), Kartentext `esNote` weist darauf hin (`lfNorm()`, `lfES()`).
- Stahlbeton (balken/platte/unterzug: deckung, biegung, querkraft, riss, riss_st):
  - c_min,dur Tab. AN/3 Klasse S4: X0/XC1 15, XC2/XC3 20, XC4 25 mm; Δc_dur,γ = 0; Δc_dev = 10 mm. XD/XS hängen am Zement (Tab. AN/4) → nicht hinterlegt (Deckung und davon abhängige Nachweise als Hinweis).
  - α_cc = 1,0; A_s,min = W/z·f_ctm,fl/f_yd mit z = 0,8·h, f_ctm,fl nach 3.1.8.
  - Querkraft: v_min = 0,075/γ_c·k^1,5·√f_ck, 0,5 ≤ cot θ ≤ 2,0 (Eingabe für ES ab 0,5 erlaubt), ρ_w,min = f_ctm/(7,5·f_yk), s_l,max nach V_Ed/V_Rd,max (≤ 1/5: 0,75·d ≤ 600; ≤ 2/3: 0,60·d ≤ 450; sonst 0,30·d ≤ 300 mm).
  - Rissbreite EN (k3 = 3,4, k4 = 0,425, h_c,ef mit (h−x)/3); w_max Tab. AN/9: X0/XC1 0,4, XC2–4 0,3, XD/XS1/XS2 0,2, XS3 0,1 mm.
- Stahl (traeger, alle Nachweise): γ_M0 = γ_M1 = 1,05 (Hochbau), γ_M2 = 1,25; Biegedrillknicken λ̄_LT,0 0,4, β 0,75, Kurve b/c; k_c-Tabelle AN/6 im PDF nicht lesbar → f = 1 (sichere Seite); Interaktion Anhang A oder B frei → Anhang B.
- Nebenbei behoben: Stahl-Querschnitt zeigte „γ_M0 = 1,0“ fest, Torsion verglich in der Anzeige mit f_y statt f_y/γ_M0 (Rechnung war richtig) — fiel erst mit γ_M0 = 1,05 auf.
- Holz: kein frei zugänglicher spanischer NA zu EN 1995-1-1 → Hinweis.
- Test `test_na_grundlage.py` um 11 ES-Prüfungen erweitert. sw.js `statiq-2026-11-07-3`.

## Bemessungsgrundlage Frankreich (Teil 1) — calc v0.11.24 · size v0.7.28 · ref v0.3.61 · projekt v0.1.30

- `NA_ON` um `fr` erweitert (k5.js, per inject in alle Seiten). Quellen: SCIA-Hilfe „National annexes → EN 1992-1-1 → France“ (NF EN 1992-1-1/NA:2007-03), SCIA „Theoretical background NA EN 1990“ (Gl. 6.10, γ und ψ = EN-Empfehlung = DE), Oasys GSA „EN 1993 National Annexes“ (γ_M0 = γ_M1 = 1,0, γ_M2 = 1,25).
- Schnittkräfte: Rechnung wie DE; Kartentext über `lfNorm()` mit „NF EN 1990/NA (FR), Gl. 6.10“.
- Stahlbeton (balken/platte/unterzug: deckung, biegung, querkraft, riss, riss_st):
  - c_min,dur nach EN Tab. 4.4N, Klasse S4 ohne Klassenänderung (sichere Seite), Δc_dev = 10 mm (SCIA: 4.4.1.2/4.4.1.3 „default EN“).
  - α_cc = 1,0, A_s,min EN; Querkraft im allgemeinen EN-Zweig (cot θ ≤ 2,5, ρ_w,min EN); s_l,max = 0,9·d bei h ≤ 250 mm (`smaxFR`).
  - Platten: v_min = 0,34/γ_c·√f_ck des NA nicht angesetzt (Balkenwert kleiner, sichere Seite), Hinweis im Rechenweg.
  - Rissbreite (`crack:'fr'`): h_c,ef = min(2,5·(h−d); h/2), k3 = 3,4·(25/c)^(2/3) für c > 25 mm, w_max X0/XC1 0,4, XC2–4 0,3, XD/XS 0,2 mm.
- Stahl (traeger: klasse, eff, qs, qv, bk, torsion, last). Biegedrillknicken (FR-eigene Formeln λ̄_LT,0 = 0,2 + 0,1·b/h, β = 1, α_LT nur aus einer Quelle) und Interaktion (Oasys: Anhang A statt B) bleiben Hinweis.
- Holz: keine belegte Quelle für NF EN 1995-1-1/NA → Hinweis. Mauerwerk, Grundbau wie bei AT/UK nicht hinterlegt.
- Test `test_na_grundlage.py` um 11 FR-Prüfungen erweitert (z. B. s_r,max = 2,717·35 + 0,8·0,5·0,425·25/0,02756 = 249 mm). sw.js `statiq-2026-11-07-2`.

## „Schnitt führen“ repariert — calc v0.11.23

- Fehler: Direkt nach dem Laden blieb der Schnitt leer (keine Linie, keine Werte), am Handy wie am Desktop. Die erste Rechnung lief, bevor der Schnitt-Block `calculateBeam`/`…Cantilever`/`…Continuous`/`…Frame` umhüllte; `MODEL[sys]` fehlte bis zur ersten Eingabeänderung. test_bewegung rechnete vorher immer selbst und sah das nicht.
- Fix: `cutToggle` holt beim Einschalten die Rechnung nach, wenn `MODEL[sys]` fehlt (`CALCFN`).
- Handy (hover:none, pointer:coarse): Hinweis „Mit dem Finger über das Tragwerk ziehen“ statt Pfeiltasten (`hintT` in DE/EN/FR/ES).
- Neuer Test `test_schnitt_mobil.py` (9): frisch geladen alle vier Systeme; Handy 390 × 844 mit echten Touch-Ereignissen: Wischen auf x = 4 m → M = 17,5·4 − 5·4²/2 − 10·1,5 = 15,00 kNm, Q = −12,50 kN, Seite scrollt nicht, kein seitliches Scrollen. sw.js `statiq-2026-11-07-1`.

## Bemessungsgrundlage UK (Teil 2): Rissbreite — size v0.7.27

- UK nutzt für 7.3.4(3) die EN-Empfehlung (SCIA): s_r,max = k3·c + k1·k2·k4·Ø/ρ_p,eff mit k3 = 3,4, k1 = 0,8 (gerippt), k2 = 0,5 (Biegung), k4 = 0,425; c = Betondeckung der Längsstäbe (Feld: c_v + Ø_w, Stütze: c_v,oben + Ø_w; Platte ohne Bügel). w_max = 0,3 mm für alle Stahlbeton-Expositionsklassen (quasi-ständig). Zwang bleibt außerhalb DE gesperrt. Die Begrenzung bei großem Stababstand (1,3·(h − x) bei s > 5(c + Ø/2)) ist nicht umgesetzt.
- `rissbreiteQS()` mit optionalem Parameter c; Rechenweg zeigt bei UK die EN-Formel und „BS EN 1992-1-1/NA“.
- UK-Holz: Die Werte der UK-NA (Tab. NA.3) gibt es frei nur als unerlaubte Kopien des Normtexts — bewusst nicht genutzt; Holz bleibt für UK Hinweis.
- Test ergänzt (s_r,max = 3,4·33 + 0,8·0,5·0,425·16/0,0327 = 195 mm). sw.js `statiq-2026-11-06-4`.

## Bemessungsgrundlage UK (Teil 1) — calc v0.11.22 · size v0.7.26 · ref v0.3.60 · projekt v0.1.29

- UK im Menü wählbar (NA_ON = de, at, uk). Werte in `NA_V.uk`, Abdeckung in `NA_COVER.uk` (k5.js). Quellen: SCIA „Theoretical background NA EN 1990 / 1992 / 1993“, Oasys GSA „EN 1993 National Annexes“, NSC 01/2009 (Kurvenzuordnung Biegedrillknicken).
- **Schnittkräfte (calc), Lastfälle:** bei UK Gl. 6.10a (1,35·G + Σ1,5·ψ0·Q) und 6.10b (ξ·1,35·G mit ξ = 0,925 + 1,5·Q_1 + Σ1,5·ψ0·Q_i), günstig 1,0·G; ψ0 Wind 0,5, Kategorie H 0,7/0/0. `lfUK()`, `LF_XI`, `lfOptions()` und `lfPsi()` angepasst, Formeltext `formulaUK` in DE/EN/FR/ES. Formel zeigt 1,249·G. Neu rechnen beim Landwechsel über `liveCalc(true)` (k5 naSet).
- **Bemessung Beton (UK):** c_min,dur nach BS 8500-1 hängt von Betonklasse und Zement ab → neues Eingabefeld `in-cmindur` (nur bei UK sichtbar, Vorgabe 15 mm, gespeichert); Δc_dev = 10 mm; Mindestfestigkeit nach BS 8500 nicht geprüft. Biegung mit α_cc = 0,85, A_s,min nach EN 9.2.1.1. Querkraft: EN (C_Rd,c, v_min), z = 0,9·d, ν1 = 0,6·(1 − f_ck/250), f_cd der Druckstrebe mit α_cc = 1,0 („other phenomena“), 1 ≤ cot θ ≤ 2,5, ρ_w,min = 0,08·√f_ck/f_yk, s_l,max = 0,75·d. Die Querkraftfunktion ist jetzt allgemein für Länder ≠ DE (Parameter cotmax, rhow, smax250, accV).
- **Bemessung Stahl Träger (UK):** γ_M0 = γ_M1 = 1,0 (γ_M2 = 1,1); Biegedrillknicken gewalzt mit Kurve b/c/d (h/b ≤ 2 / ≤ 3,1 / > 3,1), f = 1 (UK-NA 2.18 nicht belegt, sichere Seite). Durchbiegung als Hinweis.
- **Nicht für UK:** Holz (γ_M und k_cr der UK-NA nicht frei belegt), Rissbreite (UK: EN-Formel mit k3/k4, nicht umgesetzt), Mauerwerk, Grundbau, Stütze, Durchstanzen u. a.
- Test `test_na_grundlage.py` um UK erweitert (Handrechnung c_nom 25 mm, f_cd 17/20, a_sw,min 2,63, cot-Begrenzung, fehlendes c_min,dur, M_b,Rd 114,8 kNm, calc 6.10b 38,26 kNm / V_A 23,11 kN, Rückkehr zu DE). sw.js `statiq-2026-11-06-3`.

## Bemessungsgrundlage Österreich (Teil 3): Rissbreite, Holz-Auflager/Kippen/Knicken — size v0.7.25

- **Beton Rissbreite (Feld und Stütze):** SCIA nennt für ÖNORM B 1992-1-1, 7.3.4(3): k3 = 0, k4 = 1/(3,6·k1·k2) ≤ ρ_p,eff·σ_s/(3,6·k1·k2·f_ct,eff) → dieselbe s_r,max-Formel wie im DE-NA; w_max nach EN (Tab. 7.1N, Werte wie DE). Im Rechenweg steht bei AT „Tab. 7.1N“. Mit „Zwang“ (Mindestbewehrung über Gl. 7.7.1DE und f_ct,eff ≥ 3,0) bleibt der Nachweis in AT gesperrt.
- **Holz:** Auflagerpressung (k_c,90 wie EN, Beispielsammlung IHBV 2022 nutzt EN-Bild 6.2), Kippen nur Vollholz (vereinfachte EN-Formel; BSH nutzt den DE-Faktor 1,4 → gesperrt), Knicken (β_c 0,2/0,1 wie EN; gesperrt, wenn es mit BSH-Kippen zusammenwirkt). Durchbiegung weiter offen (Grenzwerte nicht belegt).
- **Nicht belegbar (frei):** Grundbau nach ÖNORM B 1997-1-1/-1-2 (Teilsicherheiten hängen u. a. von der Schadensfolgeklasse ab; keine freie Quelle mit Zahlen gefunden), Mauerwerk (ÖNORM B 1996: γ_M und f_k-Tabellen), Biegeschlankheit, Stütze (AT: A_s,min = 0,13·N_Ed/f_yd ≥ 0,0026·A_c, aber Verfahren offen), Durchstanzen (nur ν_Rd,max mit κ bekannt).
- Test `test_na_grundlage.py` ergänzt (Rissbreite Tab. 7.1N, Zwang gesperrt, Kippen VH/BSH). sw.js `statiq-2026-11-06-2`.

## Bemessungsgrundlage Österreich (Teil 2): Querkraft, Holz-Schub, Stahl-Träger — size v0.7.24

- Valentin hat keinen Zugang zu den ÖNORM-Texten; weiter mit Sekundärquellen, freigeschaltet wird nur Belegtes.
- **Beton Querkraft (AT):** `querkraft()` mit AT-Zweig nach SCIA (EN-Empfehlung): v_Rd,c = 0,18/γ_c·k·(100ρ_l f_ck)^1/3, v_min = 0,035·k^1,5·√f_ck, z = 0,9·d, ν1 = 0,6·(1 − f_ck/250), cot θ auf 1,0 … 1/0,6 begrenzt (θ ≥ 30,96°, Hinweis bei Begrenzung), ρ_w,min = 0,15·f_ctm/f_yd, s_l,max = 0,75·d ≤ 250 mm.
- **Holz Schub (AT):** f_v,k = 2,3 N/mm² (Nadelholz, alle Klassen) bzw. 2,5 (BSH) mit k_cr = 1 nach IHBV-Tabellenwerk; f_v,d in der Baustoffkarte entsprechend.
- **Stahl Träger (AT):** γ_M0 = 1,0, γ_M1 = 1,0, γ_M2 = 1,25 (EN-Empfehlung; SCIA nennt für ÖNORM B 1993-1-1 „default EN“, auch für Biegedrillknicken; Interaktion Anhang B wie DE). `applyNA()` setzt ST.gM0/gM1. Gerechnet: klasse, eff, qs, qv, bk, bdk, inter, torsion, last; Durchbiegung (Grenzwerte national) als Hinweis. Die Schubfläche mit η = 1,0 ist überall auf der sicheren Seite.
- NA_COVER in k5 entsprechend erweitert. Test `test_na_grundlage.py` um Handrechnungen ergänzt (Querkraft 160 kN, cot-Begrenzung, Holz-Schub, M_b,Rd = 118,3 kNm). sw.js `statiq-2026-11-06-1`.

## Bemessungsgrundlage, Schritt 2: Österreich (Teil 1) — size v0.7.23 · calc v0.11.21 · ref v0.3.59 · projekt v0.1.28

- AT ist im Menü wählbar (NA_ON = de, at). Grundsatz: Ein Nachweis wird für ein Land nur gerechnet, wenn alle seine national festgelegten Werte mit Quelle hinterlegt sind; sonst steht an seiner Stelle ein Hinweis („… noch nicht hinterlegt. kragr rechnet ihn deshalb nicht (kein Rückgriff auf den deutschen NA).“). Kein stiller DE-Wert.
- Ländertabelle in k5.js: `NA_V` (de/at), `NA_COVER` (Land → „Bereich/Modus“ → Nachweis-Kennungen), API `kragrNAV(k)`, `kragrNACovers(scope, id)`, `kragrNAName()`. Quellen AT: IHBV-Tabellenwerk ÖNORM EN 1995-1-1 (TU Graz, 2017: γ_M VH 1,30 / BSH 1,25, k_mod, k_def, γ_G/γ_Q, ψ wie DE, KLED); SCIA „Theoretical background National Annexes to EN 1992“ (AT: γ_c, γ_s, α_cc nach EN-Empfehlung → α_cc = 1,0; c_min,dur XC1 15, XC2–XC4 25, XD1/XD2 30, XD3 40; Δc_dur,γ = 0; Δc_dev = 5 mm; A_s,min nach EN 9.2.1.1; θ_min 30,96°; ρ_w,min = 0,15·f_ctm/f_yd).
- Für AT gerechnet: Beton Balken/Platte/Unterzug „Betondeckung und Nutzhöhe“ (Abminderung −5 mm bei höherer Betonklasse bewusst nicht angesetzt, Mindestfestigkeit nach ÖNORM B 4710-1 nicht geprüft → Karte als Info) und „Biegung“ (α_cc = 1,0, A_s,min = max(0,26·f_ctm/f_yk; 0,0013)·b_t·d); Holz Bauteil „Baustoff“ und „Biegung“ (γ_M BSH 1,25). XS-Klassen in AT: keine c_min,dur hinterlegt → Deckung und Biegung als Hinweis. Alles andere (Querkraft, Stahl, Mauerwerk, Grundbau …) für AT als Hinweis.
- size: `applyNA()` am Anfang von run() setzt SB.gc/gs/acc aus der Tabelle; `deckung()` mit AT-Zweig; `naFilter(C)` in renderOut (auch für die Abhilfe-Suche); `naScope()` = Bereich/Modus. Holz: γ_M in nachweiseHolz lokal nach Holzart. DE-Ergebnisse unverändert (alle bisherigen Tests grün).
- Wissen bei AT: Marken bleiben „NA DE“ (Inhalte nach deutschem NA), oben auf der Seite `.na-ref` „Für Österreich sind sie hier noch nicht hinterlegt“. Schnittkräfte: γ und ψ in AT gleich wie DE.
- Offen für AT: Stahl (γ_M0/γ_M1/γ_M2 frei nicht belegt), Querkraft (θ-Grenze, C_Rd,c, v_min nach EN), Holz Schub (AT: k_cr = 1 mit f_v,k 2,3 / 2,5), Durchbiegungsgrenzen, Mauerwerk, Grundbau. Schneller ginge es mit Zugang zu den ÖNORM-Texten.
- Test: `test_na_grundlage.py` um AT erweitert (Handrechnung f_cd = 20, d = 557,5, A_s,min = 2,52 cm², γ_M = 1,25 → f_m,d = 16,90, XS1, Stahl, Rückkehr zu DE, Wissen). sw.js `statiq-2026-11-05-3`.

## Bemessungsgrundlage, Schritt 1: Auswahl im Menü und Marke „NA DE“ — calc v0.11.20 · size v0.7.22 · ref v0.3.58 · projekt v0.1.27

- Wunsch Valentin: Bemessungsgrundlage je Studienland einstellbar (DACH, Frankreich, Spanien, UK), wie der Dunkelmodus. Entwurf (Menüzeile + Marke im Rechenweg) gezeigt und freigegeben.
- Plan: (1) Auswahl und Marke, nur DE aktiv — dieser Stand. (2) Österreich mit den Grundwerten (γ_G, γ_Q, ψ, γ_M, γ_C, γ_S, α_cc, k_mod), sonst Hinweis statt stillem DE-Wert. (3) UK, Frankreich, Spanien mit Quellenabgleich. Schweiz zuletzt: dort gelten bis zur Umstellung auf die Eurocodes der 2. Generation (geplant bis 2027) die SIA-Normen 260–267.
- k5.js (alle Seiten über inject.py): Menüzeile „Bemessungsgrundlage“ (#k5-na) zwischen Erscheinungsbild und Sprache, Untertitel „Nationaler Anhang: <Land>“. NA_ALL = de at ch fr es uk, NA_ON = ['de']; die anderen Knöpfe sind deaktiviert (Titel „<Land> – in Vorbereitung“). Speicher `kragr-na` (unbekannte/inaktive Werte → de), `window.kragrNA()`, `html[data-na]`.
- Marke: `markNA()` (MutationObserver auf body, gebündelt per requestAnimationFrame; calc, size, ref) sucht in Rechenwegen (`#details .steps`, `#main .steps`, `.col-out .steps`, `.ablauf .steps`, nicht im Bericht) die Größen γ_c/γ_s/γ_G/γ_Q/γ_M…/γ_R…/γ_H/γ_t/γ_φ, ψ0/1/2, α_cc/α_ct, k_mod/k_def (Lookbehind gegen Treffer in Wörtern wie „Fachwerkmodell“) und hängt an die erste Zeile je Größe und Rechenweg ein `<span class="na-t" data-sy="…">NA DE</span>` (FR/ES „AN DE“, Titel „Wert aus dem nationalen Anhang (Deutschland): γc“). In Bemessung einmal oben in den Ergebnissen `.na-hint`. Im Druck ausgeblendet.
- Die Werte selbst stehen noch an ihren Stellen im Code; das Zusammenziehen in eine Ländertabelle gehört zu Schritt 2 (sonst gäbe es zwei Quellen für denselben Wert).
- Test neu: `test_na_grundlage.py` (Menü, nur DE aktiv, Rückfall auf DE, Marken je Fach, keine Fehltreffer, Hinweis, nicht im Bericht/Druck, EN/FR/ES, Wissen, Rechenblätter). sw.js `statiq-2026-11-05-2`.

## Mauerwerk f_k aus den NA-Tabellen, Rechenblätter mit Auswahl oben — size v0.7.21 · ref v0.3.57 · projekt v0.1.26

- Wunsch Valentin: Normwerte absichern (Prüfliste) und Einheitlichkeit zu Ende bringen.
- **Mauerwerk f_k (size und ref):** statt der EN-Formel f_k = K·f_b^0,7·f_m^0,3 (bis ±15 % daneben) jetzt die Tabellen nach DIN EN 1996-3/NA:2019-12, Anhang NA.D. Gemeinsamer Block `MW_NA_T` / `MW_NA_ART` / `mwNA(art, m, fst, fm)` in beiden Dateien identisch (Test vergleicht). Quellen: mauerwerksbau-lehre.de (Anhang f_k, alle Tafeln) und KS-Verband (Tafeln 4/1–4/3, bestätigt die KS-Spalten; die Spaltenköpfe der Lehre-Seite für KS P / KS L-P waren vertauscht beschriftet, genommen ist die KS-Zuordnung).
  - Eingaben: Steinart (neu: HLzW `zw`, KS XL `kx`, Leichtbeton-Hohlblock `l2`; mit DM bedeuten z2/k1/k2 die Plansteine PHLz / KS P / KS L-P), Mörtel NM/DM, „Steinfestigkeitsklasse“ (Feld mw-fb bzw. *-fb, Zwischenwerte → nächstkleinere Tabellenklasse mit Hinweis), „Mörtelklasse M“ (Feld mw-fm bzw. *-fm; Zwischenwerte → nächstkleinere Klasse).
  - Kombination ohne NA-Wert (z. B. Porenbeton mit NM, Klasse 4 mit M 10, M < 2,5): Hinweis statt Rechnung, „f_k selbst vorgeben (Zulassung)“ bleibt.
  - Einsteinmauerwerk; Verbandsmauerwerk × 0,8 nur im Text erwähnt. f_vk0 (Tab. 3.4) und f_vlt = 0,065·f_b unverändert.
  - ref › Mauerwerk › Druckfestigkeit: Karte „f_k nach NA“ mit Auszug (Klassen 4–20, HLz/KS mit M 5/M 10, KS P und PP mit DM), EN-Formel als „Hintergrund“. Standardwerte der Rechner auf Tabellenklassen (12/16/20).
- **Rechenblätter (projekt):** Kopf als Auswahl wie in den Modulen (Variante A): klein die Anzahl (#sum), groß der Filter (#pick-t), Menü #filt mit Alle / Schnittkräfte / Bemessung und Anzahl; Knöpfe „Alle als Datei sichern“ / „Datei laden“ darunter (.top-acts). h1 bleibt für Screenreader (sr-only). Am Rechner max. 560 px breit wie die Auswahl in calc/size.
- Dunkelmodus der Wissen-Auswahl geprüft: wie bei Bemessung, keine Änderung nötig.
- Quellenabgleich ergänzt: EQU 1,10/0,90 (γ_Q 1,50; alternativ 1,35/1,15) bestätigt (mb-news 07/17); Sohlwiderstand gemischtkörnig steif d = 1 m 250 kN/m² und nichtbindig mit Setzungsbegrenzung (520/500/430) bestätigt (PBS 83T); Querzug t_ef weiter frei nicht prüfbar.
- Tests: test_size_mauerwerk und test_ref_mauerwerk auf NA-Tabellen umgestellt (Sollwerte von Hand aus den Quellen, Fälle ohne NA-Wert, Hbl mit f_k < 1,8), test_rechenblaetter (Auswahl, Menü). Sprachdateien size/ref EN/FR/ES ergänzt, alte EN-Formel-Texte aus size entfernt. sw.js `statiq-2026-11-05-1`.

## Wissen mit Auswahl oben wie Schnittkräfte und Bemessung — ref v0.3.56 · calc v0.11.19

- Wunsch Valentin: einheitliches Erscheinungsbild; oben die Auswahl-Schaltfläche mit Dropdown wie in calc/size. Außerdem in calc der Hinweis „Ergebnisse werden laufend berechnet“ entfernt.
- ref: `pickHtml()` setzt vor jede Ansicht (`render()`) eine Auswahl `#pick` mit `.pick-btn` (klein `#pick-g`, groß `#pick-t`, ▾). Thema: „Fach · Kapitel“ / Thema; Kapitelseite: Fach / Kapitel; Fachseite: Wissen / Fach; Startseite: Wissen / „Thema wählen“ (Schlüssel `pickHome`).
- Menü `#pick-menu` (`buildPick()`): Filterfeld `#pick-q` (`filterPick`, Schlüssel `pickFilter`, ohne Treffer `pickNone`), je Fach eine aufklappbare Gruppe (Akkordeon, Kürzel, Anzahl Themen bzw. aktuelles Kapitel, „DE“ bei unübersetzten Fächern), darin Kapitel mit Lehrbuchnummer (`.pick-k`, Link zur Kapitelseite) und Themen (`.pick-item`, aktives markiert). Schließen über Klick daneben, Escape, Themenwahl. Am Rechner bekommt das Filterfeld beim Öffnen den Fokus.
- Die Seitenleiste (`#sidebar`, renderSidebar, filterSidebar, toggleTree, toggleSideMenu, „☰ Alle Themen“) ist entfallen. Layout am Rechner: Inhalt + „Auf dieser Seite“ (jetzt ab 1000 px), ohne Inhaltsverzeichnis volle Breite. Startseite zeigt die Fächerkacheln jetzt auch am Rechner, der Hinweis „Links ein Fach aufklappen …“ ist weg.
- k5: Tippen auf den Seitenkopf öffnet am Handy nichts mehr (Regel in k5-pages.js und Pfeil in k5.css entfernt, per inject.py verteilt).
- calc: `.live-note` bleibt nur als unsichtbarer Anker für den Übungshinweis (`display:none`, kein Text mehr).
- Sprachdateien ref EN/FR/ES: pickHome, pickFilter, pickNone.
- Tests: `test_ref_layout.py` neu geschrieben (Auswahl, Menü, Filter, Akkordeon, Schließen, Handy), angepasst test_design_k5, test_fres, test_ref_i18n, test_wissen_allgemein, test_wissen_lehrbuch (Themenmenü statt Seitenleiste), test_calc_ux (kein Hinweis mehr). sw.js `statiq-2026-11-03-3`.

## Handy quer: Ansicht wie am Rechner — calc v0.11.18 · size v0.7.20

- Media-Query `(orientation:landscape) and (max-height:540px) and (min-width:640px) and (max-width:999px)` (`<style data-quer>` in calc und size): zwei Spalten wie am Rechner (1 : 1,15), beide `position:sticky` direkt unter der Kopfzeile, Höhe `100dvh − Kopfzeile`, `overflow-y:auto`, `overscroll-behavior:contain` — jede Spalte scrollt für sich. Kopfzeile im Querformat flacher (50 px), `--k-hdr-h` misst ein kleines Skript. Ergebnisleiste unten (`#k-bar`, `#mob-status`) entfällt. In calc steht die Systemauswahl dann in der linken Spalte (`placePick` nutzt dieselbe Query).
- Ansichtsfenster: Knopf „Zurücksetzen“ entfernt (Doppeltippen setzt zurück), Schlüssel zvReset gelöscht.
- Test: `test_quer.py` (31): 844×390, 932×430, 667×375; hochkant unverändert.

## Bemessung: Ansichtsfenster für die Skizze — size v0.7.19

- Valentin: „draufdrücken, kleines Fenster, mit zwei Fingern zoomen, mit einem Finger verschieben“. `<script data-zoomview>`: Lupe oben rechts an der Abbildungskarte (`.zv-open`) und Antippen der Skizze öffnen `#zv` (Kopie des SVG aus `#fig`, Titel aus `#fig-title`). Pointer-Events: zwei Finger zoomen um ihre Mitte (100 … 800 %), ein Finger/Maus verschiebt (Inhalt bleibt mindestens 40 px im Fenster, bei 100 % zentriert), Doppeltippen/Doppelklick 250 % bzw. zurück, Mausrad zoomt um den Zeiger, Tasten + − 0; „Zurücksetzen“, ✕, Esc, Tippen außerhalb schließt. `window.zoomView` (open, close, state, zoomAt) für Tests.
- Übersetzungsschlüssel zvOpen, zvReset, zvClose, zvHintT (Touch), zvHintM (Maus). Der Übersetzer heißt in size `tx` — im Skript als `__zvTx` gesichert, weil dort `tx` die Verschiebung ist.
- Dazu v0.7.18-Nachzug: die Kurzfassung zugeklappter Karten lässt die Bezeichnung (`*-name`) weg; test_size_ux, test_size_listen an „nur die erste Karte offen“ angepasst.
- Test: `test_zoomview.py` (19).

## Bemessung: Querschnitt oben am Handy, Eingabekarten einheitlich — size v0.7.18 (v0.7.17 verworfen)

- v0.7.17 (mitlaufende, schrumpfende Abbildung `#fd`) hat Valentin wieder verworfen: „das mit dem kleiner werden weglassen, die Stelle oben aber gut“. Jetzt `<script data-figtop>`: am Handy (Eingaben und Ergebnisse untereinander, unter 1000 px) wandert die Abbildungskarte (`#fig` mit `#reinf-line`) in `#fig-top` direkt unter die Auswahl; am Rechner zurück an `#fig-home` in der rechten Spalte. Kein Doppel, die IDs bleiben dieselben.
- `<script data-foldreset>`: nach jedem Wechsel des Nachweises (setMat, setTyp, set*Mode, auch über die Auswahl) und beim Laden ist die erste Eingabekarte offen, alle anderen zu (`foldReset()`, danach `k5refold` für die Kurzfassungen). Vorher hingen die Zustände an gespeicherten Werten je Karte — mal eine, mal drei Karten offen.
- Test: `test_figtop.py` (16) statt test_figdock.

## Bemessungsbericht im Stil von Schnittkräfte — size v0.7.16 · calc v0.11.17

- `repRB(html)` in size macht aus jedem Bericht (`buildReport()`, h1 + `.meta` + Abschnitte) das Blatt wie in calc: Schriftfeld (Wortmarke + „Bemessung“ | Position = h1 | Datum | Version), Titel wie die Auswahl („Stahlbeton · Balken“), darunter die Norm aus der `.meta`-Zeile, Abschnitte mit Überschriften in Großbuchstaben, Tabellen in Mono, Haftungshinweis und Fußzeile. Gilt für „Drucken“ (`showReport`) und für den in Rechenblätter gespeicherten Bericht (`savePos` → statiq-size-bericht); projekt.html hat denselben CSS-Block `<style data-rb-size>` und hängt den Hinweis bei solchen Berichten nicht doppelt an.
- Handy: Schriftfeld zweispaltig (size, projekt und calc), Abbildungen höchstens so breit wie das Blatt (vorher 35 px Querscrollen im size-Bericht).
- Neue Schlüssel repPosLbl, repDateLbl, repVerLbl in size (EN/FR/ES). test_rechenblatt_logo prüft das Schriftfeld in size und den Bericht am Handy.

## Bemessung: „Bericht ansehen“ aus der Leiste „Ergebnisse“ entfernt — size v0.7.15

- Valentin: das Pendant ist „Als Rechenblatt speichern“ ganz unten (der Bericht steht dann in Rechenblätter). `.det-rep` entfällt; `showReport()` bleibt für Rechenblätter und Tests. Tests klicken nicht mehr „Bericht ansehen“, sondern rufen `showReport()`.

## test_knoten: Rennen beim Verwerfen des Arbeitsstands (02.11.2026)

- Im Gesamtlauf war test_knoten einmal mit 4 Fehlern rot: das gespeicherte Rechenblatt hatte 5 Knoten (Dreigelenkrahmen) statt 4. Ursache: calc schreibt seinen Arbeitsstand `muly-calc-entwurf` beim Verlassen (pagehide). Der Test löschte ihn danach auf projekt.html — unter Last kam der Schreibvorgang der alten Seite erst nach dem Löschen an, und der Dreigelenkrahmen aus dem vorigen Testschritt war wieder da.
- Der Test wartet jetzt kurz, löscht, prüft auf der Seite calc, dass der Standard-Rahmen (4 Knoten) gilt, und löscht sonst mit `_k4Off = true` noch einmal. Für Nutzer kein Fehler: in der App löscht nur „Zurücksetzen“ in calc selbst den Stand, und das setzt `_k4Off` vorher.

## Schnittkräfte: Systemauswahl läuft nicht mehr über die Kopfzeile — calc v0.11.16

- Am Handy steht die Systemauswahl in `.nav.calc-top` (z-index 30) über der Seite; beim Scrollen schob sie sich über das Logo der mitlaufenden Kopfzeile (z-index 10). Jetzt z-index 9: unter der Kopfzeile, aber weiter über dem Inhalt (die geöffnete Auswahl liegt über den Karten).
- Test: `test_kopf_vorne.py` (11): Logo und ☰ bleiben auf calc, size, ref und Rechenblätter beim Scrollen vorne (390 und 1280 px).

## Bemessung: Karte „Ergebnis“ entfällt, „Rechenschritte“ heißt „Ergebnisse“ — size v0.7.14

- Valentin: die Karte „Ergebnis“ (Urteil, Balken je Nachweis, „Bericht ansehen“) blähte die Seite auf. Sie steht noch im DOM (`#results hidden`, `#summary`/`#chk-table` werden weiter gefüllt), ist aber ausgeblendet; „Bericht ansehen“ ist aus ihr entfernt.
- Die Leiste über den Nachweiskarten (`.det-bar`, `foldDetails`) heißt „Ergebnisse“ (Schlüssel calcSteps, EN Results, FR Résultats, ES Resultados), zeigt darunter das Gesamturteil (`.det-sum ok|bad`, aus `#summary`) und rechts „Alle aufklappen“ und „Bericht ansehen“ (`.det-rep`). Bei ungültiger Eingabe schreibt `showBad` den Hinweis in diese Leiste.
- Ergebnisleiste unten (`#mob-status`) springt zu `#details` und blendet sich aus, wenn die Ergebnisse sichtbar sind; der Übungsmodus-Hinweis steht unter der Leiste.
- Tests: `test_size_ergebnisse.py` (19); test_size_i18n, test_fres auf die neuen Wörter.

## Startseite wieder mit Menü (02.11.2026)

- Valentin: „das Burgermenü auf Index war evtl doch gar nicht so schlecht“ — der Stand vom 28.10. (Startseite ohne Menü, Umschalter `#k5-fset` oben rechts) ist per `git revert` von 946ac34 zurückgenommen. Die Startseite hat wieder das ☰-Menü mit Modulen, Erscheinungsbild und Sprache; test_design_k5 und test_dunkel prüfen wieder das Menü auf allen sechs Seiten.

## Stahlträger: „Weitere Einwirkungen“ als „Erweitert“ in den Schnittgrößen — size v0.7.13

- M_z, Torsion und Einzellast auf den Gurt (mit s_s, Lage, c) stehen nicht mehr in einer eigenen Karte, sondern als `#st-adv` („Erweitert: Biegung um z, Torsion, Einzellast auf den Gurt“) in der Karte Schnittgrößen. `kragrK5.acc` macht daraus ein Akkordeon (Schlüssel st-adv, standardmäßig zu, offen wenn Werte gesetzt); zugeklappt zeigt die Kurzfassung die gesetzten Werte.
- Neuer Übersetzungsschlüssel advT; test_size_ext klappt den Teil vor dem Ausfüllen auf. Test: `test_size_st_erweitert.py` (12).

## Bemessung Stahlträger und Holzbauteil: ohne Seitenansicht, Momentenverlauf im Stabilitätsteil — size v0.7.12

- Auf Valentins Wunsch zeigen Stahl › Träger/Stütze und Holz › Bauteil nur noch den Querschnitt; die Seitenansicht (auch die aus „Schnittkräfte“ nach dem Import) ist auf dem Bildschirm und im Bericht entfallen. Die Funktionen `figTraegerSeite`, `figHolzSeite`, `figSeiteCalc`, `seiteStahl` bleiben ungenutzt im Code.
- Die Schnittgrößen-Karten enthalten nur M, V, N. Der Momentenverlauf (Gleichlast, Einzellast in Feldmitte, konstant, linear mit ψ) steht jetzt in „Stabilität“ bzw. „Kippen und Knicken“ als „Momentenverlauf (für Kippen und Durchbiegung)“ mit Hinweis: er ändert M_Ed nicht, sondern nur C₁ bzw. l_ef und die Biegelinie. Rechnung unverändert; der Import aus calc setzt den Verlauf weiterhin.
- Übersetzungsschlüssel der Berichtsvorlagen Stahl (Seitenansicht-Abschnitt) und Holz (Platzhalter am Ende) in lang/size.{en,fr,es}.js angepasst; neue Schlüssel mvKipp, mvHint, mvHintH.
- Tests: test_size_traeger_seite (24) und test_size_import_seite neu ausgerichtet (keine Seitenansicht, C₁/l_ef unverändert, Feld im Stabilitätsteil, Übersetzung).

## „Auf dieser Seite“: Markierung bis zum letzten Abschnitt — ref v0.3.55

- `renderToc()` nutzt statt des IntersectionObservers einen Scroll-Beobachter (rAF): aktiv ist der letzte Abschnitt, dessen Anfang das obere Viertel erreicht hat; ist die Seite ganz unten, immer der letzte. Vorher blieb die Markierung bei kurzen Schlussabschnitten am vorletzten hängen. Der Beobachter wird bei jedem Seitenwechsel abgemeldet.
- Test: `test_toc_marker.py` (11).

## Geschichte als Fließtext, Geschichte der Baustatik — ref v0.3.54

- Die Geschichtsseiten der sieben Fachgebiete sind keine Zeitleisten mehr, sondern Fließtext in drei Abschnitten mit je zwei Absätzen (Personen, Jahreszahlen und Bezug zum heutigen Nachweis).
- Neu: Baustatik › 1.1 Allgemeines › Geschichte in fünf Abschnitten (Archimedes und Vitruv; Galilei, Hooke, Newton; Bernoulli, Euler, Coulomb, Young, Navier; Clapeyron, Ritter, Culmann, Maxwell, Mohr, Castigliano, Müller-Breslau; Cross, Kani, FEM). Damit verschieben sich die Kapitelnummern der Baustatik um eins.
- Texte in `statiq-tools/wissen_geschichte.py` (G, dazu LINKS für Verweise am Abschnittsende), eingelesen von `wissen_allgemein.py`. Das Skript ersetzt jetzt vorhandene Übersetzungen (Korrekturen kommen an) und ist wieder idempotent (die CONTENT-Zeile vervielfachte sich vorher bei jedem Lauf).
- test_wissen_allgemein: acht Fachgebiete mit „Allgemeines“, 19 Themen, Geschichte ohne Zeitleiste, Baustatik-Geschichte in allen Sprachen.

## Wissen als Lehrbuchseite, Wortmarke auf dem Rechenblatt — ref v0.3.53 · calc v0.11.15 · size v0.7.11

- **Wissen (Mischform, von Valentin gewählt):** jedes Thema ist ein weißes Blatt `<article class="lb-page" style="--lb-num:'4.4.3'">` statt einzelner Karten. Schrift bleibt Figtree/JetBrains Mono.
  - Nummern über `lbNum(f, k, t)` in der Reihenfolge von `FAECHER` (= Seitenleiste): Titel „4.4.3 Biegeknicken“, Oberzeile „EC3 · Stahlbau · 4.4 Nachweise“, Kapitel in der Seitenleiste mit `.lb-tn`.
  - Abschnitte (`.card` mit `.card-title`) über CSS-Zähler `lbsec`: „4.4.3.1 …“. Tafeln (`.data-table-wrap`) mit schwarzem Rahmen und Kopfzeile „Tafel 4.4.3-n“ (Zähler `lbtaf`), Formeln (`.formula-box`) gerahmt mit „(4.4.3-n)“ rechts oben (`lbeq`), Bilder „Bild 4.4.3-n“ vor `.figure-cap` (`lbbild`), Rechengänge (`.ablauf`) als Tafel mit grauem Kopf, Hinweise (`.info-banner`) als Merkkasten mit Linie links.
  - Fach- und Kapitelübersicht als Inhaltsverzeichnis (`.lb-toc`).
  - Alles in `<style data-lehrbuch>` am Ende des Kopfs; die Nummern stehen nur im CSS bzw. in `.lb-n`, nicht im übersetzten Text.
- **Rechenblatt (PDF):** oben links die Wortmarke „krag“ + r als Kragarm (`REP_MARK`) — in calc im Schriftfeld (`.rb-mark`, darunter das Modul), in size als erste Zeile des Berichts (`.rep-mark`).
- Tests: `test_wissen_lehrbuch.py` (18), `test_rechenblatt_logo.py` (8); angepasst: test_ref (Titel mit Nummer), test_design_k5 (Seitenkopf im weißen Blatt).

## Integraltafel mit Figuren — calc v0.11.14 · ref v0.3.52

- **Wissen, Koppeltafel** (`baustatik/arbeitssatz/koppeltafel`): statt Texttabelle eine Matrix wie in Schneider/Wendehorst (`kTafel()`), Kopfzeile M̄ (Rechteck, Dreieck, Dreieck Mitte, Trapez, Parabel), Kopfspalte M (zusätzlich Dreieck gegensinnig). Jede Kopfzelle mit kleiner SVG-Figur (`kFig(t, v)`, 66 × 38), Beschriftung i/k über der Ordinate, nie in der Fläche. Trapez × Trapez steht zweizeilig, damit die Tafel am Rechner ohne Querscroll passt; am Handy scrollt sie im Rahmen (Hinweis „waagerecht scrollbar“). CSS in `<style data-ktf>`. Neue Labels in lang/ref.{en,fr,es}.js.
- **Rechenweg (calc)**: vor jeder Tafelzeile ein Figurenpaar M̄ × M̄ bzw. M₀ × M̄ (`rwFig(fn, xs, labs)` tastet den echten Verlauf über 0…1 ab, positiv nach oben, je Figur auf den Größtwert skaliert; `rwFigs(a, b)`). Durchlaufträger: δ-Zeilen (Dreiecke, Wert 1), Parabel- und Einzellast-Zeilen (Dreieck mit Spitze bei a, M_F). Rahmen: je Stababschnitt in δ_ik und δ_i0. Die Zeile beginnt mit `<div class="rw-figs">` und wird ohne Hülle direkt in den Schritt gesetzt; `d0` zählt sie mit 0.
- Test: `test_integraltafel_figuren.py` (18).

## Rechenwege mit Kraftgrößenverfahren, Wissen „Allgemeines“ und Betontechnologie — calc v0.11.13 · ref v0.3.51

Valentin: Rechenwege in Schnittkräfte umfangreicher, Schritt für Schritt, vor allem bei statisch unbestimmten Systemen, mit Bezug zu den Integraltafeln. Wissen ausbauen: je Fachgebiet ein allgemeiner Teil (Geschichte, Eigenschaften des Baustoffs) und ein Teil Betontechnologie. Themen-Anzahl im Menü entfällt. Gewählt (Rückfrage): Kraftgrößenverfahren; alle sieben Werkstoff-Fachgebiete; erst Rechenwege.

**Durchlaufträger (`rwCont`):** nach „Statisch unbestimmt“ jetzt: Grundsystem (Gelenke über den Innenstützen, ggf. an der Einspannung; X = Stützmomente) · Lastzustand M₀ je Feld (A₀, B₀, max M₀) · Einheitszustände (Dreiecke) · EI₀·δ<sub>ik</sub> aus der Tafel (Dreieck × Dreieck l/3 bzw. l/6, mit k = I/I₀) · Belastungsglieder EI₀·δ<sub>i0</sub> je Last mit Tafelzeile (Gleichlast über das ganze Feld: Parabel × Dreieck l/3·f mit f = q·l²/8; Einzellast: Dreieck × Dreieck l/6·M<sub>F</sub>·(1 + a/l bzw. b/l); Teillast/Trapez/Einzelmoment: abschnittsweise integriert) · Verträglichkeit Σδ<sub>ik</sub>X<sub>k</sub> + δ<sub>i0</sub> = 0 mit Hinweis „×6 = Dreimomentengleichung“ · Lösung · Kontrolle gegen `lastCalc.cont.supportMoments` · danach wie bisher Auflagerkräfte und Feldmomente. Link zur Koppeltafel in Wissen.

**Rahmen (`rwFrameKGV`, in `rwFrame` nach den Lastresultierenden):** n = 1 … 3 ohne Federn, Setzungen und Temperatur (sonst Hinweis). Grundsystem: erste stabile Auswahl von n Lagergrößen aus [Kopfhalterung, M_B, H_B, V_B, M_A, H_A, V_A] (Prüfung mit `frameSolveDSM` am gelösten Modell). M₀ und M̄ᵢ rechnet derselbe Löser am Grundsystem (Elemente geklont, Einheitszustände ohne Streckenlast, F = 1 am gelösten Freiheitsgrad). δ je Element mit der Tafelformel Trapez × (Trapez + Parabel): l/6·[i₁(2k₁ + k₂) + i₂(k₁ + 2k₂)] + l/3·f·(i₁ + i₂), Abgleich mit Gauß (4 Punkte), bei Trapezlast „numerisch integriert“; EI₀ = EI der Stiele, Faktor EI₀/EI am Riegel. Lösung X, Überlagerung an den Stabenden, Kontrolle: X gegen `sol.R`, Momente gegen die Stabendkräfte des Lösers (Abweichung ~10⁻⁶ wegen großem EA). Neue RWT-Schlüssel (kgv*, kf*, rel*, mem*, frMethK) in 4 Sprachen. **Fallstrick:** Die Hilfsrechnungen laufen über `FRAME_SOLVE_RAW` (ungekapselter Löser), sonst schnitten die Hüllen für Schnitt und Rechenweg (`CAPM`, `RW_FRAME`) das Grundsystem mit.

**Wissen:** `statiq-tools/wissen_allgemein.py` erzeugt aus einer vierspaltigen Quelle (de/en/fr/es) den Block `<script data-allg>`/`<style data-allg>` (Daten `ALLG_DATA` deutsch, Darstellung `allgView` mit `tt()`), die Kapitel in `FAECHER` (je Fach „allgemein“ zuerst, bei Stahlbeton danach „betontechnologie“) und die `ttx`-Einträge in `lang/ref.{en,fr,es}.js` (224 Texte). Mehrfach ausführbar. 18 Themen: je Fach Geschichte (Zeitleiste) und Werkstoff/Eigenschaften (Stahlbeton: Verbundbaustoff; Grundbau: Boden als Baustoff; Wasserbau: Wasser; Bauphysik: Aufgaben), Betontechnologie: Ausgangsstoffe, Hydratation und w/z-Wert, Frischbeton und Verarbeitung, Festbeton/Prüfung/Nachbehandlung (Rechenbeispiel β<sub>cc</sub>(7) = 0,78 → f<sub>cm</sub>(7) ≈ 29,6 N/mm²). Inhalte bitte fachlich gegenlesen (Prüfliste).
- Übersicht und Kapitelliste ohne „n Themen“.
- Tests: neu `test_rechenweg_kgv.py` (22) und `test_wissen_allgemein.py` (20); OK_WORDS in test_fres/test_ref_i18n um Buchtitel und Eigennamen (Mörsch, „Der Eisenbetonbau“, Erdbaumechanik, Eisenbeton/Stahlbeton als zitierter Begriff) ergänzt.

## Weicheres Klappen, nur die eigene Spalte, Speichern unten rechts — calc v0.11.12 · size v0.7.10 · ref v0.3.49 · projekt v0.1.25 · rechtliches v0.1.17

Valentin: Speichern-Knopf an der Stelle gefällt nicht („ganz unten auf der Seite rechts?“); beim Zuklappen verschiebt sich die Seite sehr stark; am Rechner mit zwei Spalten soll sich nur die Spalte bewegen, in der geklappt wird.

- **Speichern:** `.kbl` jetzt letztes Kind des Bereichs (`#tab-…` in calc, `main.main` in size, dort über beide Rasterspalten), rechtsbündig, Namensfeld höchstens 520 px breit.
- **Klappen neu (`k5/k5.js`, `resize`):** statt Verschieben per transform (v0.11.10) gleitet die Höhe der Karte (GSAP `height`, `power2.inOut`, 0,32 … 0,62 s je nach Höhenänderung), alles darunter folgt über das Layout. Damit bewegt sich nur die eigene Spalte, und am Seitenende rückt die Seite allmählich statt mit einem Sprung nach (der Browser kürzt die Scrollhöhe Bild für Bild).
  - Zuklappen einer k5-Karte: Klasse `k5-closing` hält `.k5-body` sichtbar, bis die Höhe unten ist; der Inhalt blendet dabei aus. Fremde Klappkarten (`closed`/`k-closed`, z. B. Lasten, size-Faltkarten): die neue Klasse wird während der Bewegung entfernt und am Ende wieder gesetzt (`el._k5re`), danach Ereignis `k5refold` → calc `k2All()`/`k11Sum()`, alle Seiten `later()` (Kurzfassungen neu).
  - Eine Spalte (Handy): Kopf der angetippten Karte bleibt Bild für Bild an seiner Stelle (scrollBy), auch wenn darüber eine andere Karte der Gruppe zuklappt. Zwei Spalten (`sideBox`): kein Scrollen; liegt der Kopf danach außerhalb, gleitet die Seite sanft hin.
  - Mitlaufende Nachbarspalte (calc `.col-out` sticky): Der Spaltenbehälter hält beim Kürzerwerden seine Höhe (`min-height`, `hold`) und gibt sie beim Hochscrollen unsichtbar frei (`release`, auch am Ende jeder Bewegung, bei Fenstergröße: sofort).
  - Ohne GSAP dieselbe Höhenbewegung über die Web Animations API; ruhiger Modus: keine Bewegung.
  - Fremde Mechaniken: der Kartenkopf wird ab dem Elternteil gesucht (`h.parentNode.closest(…)`), vorher traf `div` den Kopf selbst und es glitt nur das Innenteil.
- **Tests:** `test_flip.py` neu geschrieben (26): Höhe gleitet, kein transform, Inhalt beim Zuklappen sichtbar, Kopf bleibt stehen (Handy), Seitenende ohne Sprung, dreimal schnell, Rechner: rechte bzw. linke Spalte bleibt Bild für Bild stehen, Behälter hält und gibt frei, size-Faltkarte, ruhiger Modus, ohne GSAP. Angepasst: test_rechenblaetter, test_calc_ux (Knopf ganz unten rechts).

## Wissen: Spannungsbild im Querschnitt — ref v0.3.48

Valentin: Idee aus dem three.js-Beispiel „Farbtabelle“ (Wert → Farbe mit Farbleiste). Nach der Demo: „nette Sache, das sollten wir aber bei Wissen einbauen“ (nicht in Schnittkräfte, dort fehlt der Querschnitt).

- **Ort:** `baustatik/querschnitte/spannungen`, neue Karte „Ausprobieren: Spannungsbild im Querschnitt“ direkt unter „Normalspannungen (Navier)“. Hook `updateSpBild()` im Start-Objekt der Themen, Suchbegriffe in `SEARCH_EXTRA`.
- **Eingabe:** Querschnitt (Rechteck b × h in cm oder jedes I-Profil aus `PROF`; Felder b/h nur beim Rechteck), Regler M<sub>y</sub> (−150 … 150 kNm, Start 30) und N (−600 … 600 kN, Zug positiv).
- **Rechnung** (`spbQuer`, `updateSpBild`): σ(z) = N/A + M/I·z in N und mm (`PROF`: Maße mm, A cm², I cm⁴ → ×100 bzw. ×10⁴). Nulllinie z0 = −N·I/(A·M), Text „über/unter/in der Schwerachse“, „außerhalb des Querschnitts“ bzw. „keine“ bei M = 0. Ausgabe A, I_y, σ oben/unten mit Rechenweg N/A ∓ M/W.
- **Bild:** Querschnitt als Umriss mit 60 Streifen (clipPath), Farbe `spbColor` divergierend blau (Druck) – hell – rot (Zug), Skala = größter Randwert; Spannungsverlauf daneben mit Randwerten, Nulllinie gestrichelt, Farbleiste „Druck … Zug“. Kein Regenbogen (Helligkeitssprünge). Dunkelmodus über die vorhandene Invertierung (Farbton bleibt).
- **Sprachen:** 15 neue Schlüssel in `lang/ref.{en,fr,es}.js` (`ttx`), u. a. „oben“/„unten“ als Index.
- **Tests:** `test_ref_spannungsbild.py` (15, Sollwerte von Hand im Kopf der Datei: Rechteck 20/40 mit M = 30 kNm → ∓5,63 N/mm²; mit N = +200 kN → −3,13 / 8,13 N/mm², z0 = 8,9 cm über S; IPE 240 → ∓92,51 N/mm²).

## Rechenblätter statt Projekte — calc v0.11.11 · size v0.7.9 · ref v0.3.47 · projekt v0.1.24 · rechtliches v0.1.16

Valentin: „Meine Projekte“ gefällt weder in der Umsetzung noch als Idee; Fokus auf Schnittkräfte, Bemessung, Wissen. Eine Berechnung zu einem Bericht speichern bleibt sinnvoll. Gewählt (Rückfrage): Name **„Rechenblätter“** (EN Calculation sheets, FR Notes de calcul, ES Memorias de cálculo), alte Projektdaten **verwerfen** (nicht übernehmen, aber auch nicht löschen).

- **Projektmodus entfernt:** `<style data-pm>`, `<script data-pm>`, `data-pm-early` (calc, size), `data-pm-size` (size), `#k-pmbar`, `k7Apply/k7Cancel` (calc). Die Wächter `K4_PM()`/`PM_ON()` im Hauptskript bleiben und liefern jetzt immer false (`window.kragrPM` gibt es nicht mehr). Keine Wege mehr zu `?pos=`.
- **Speichern:** gemeinsamer Baustein `k5/blatt.css` + `k5/blatt.js` → `<style data-blatt>`/`<script data-blatt>` (nur calc und size, über `k5/inject.py`). Knopf „Als Rechenblatt speichern“ am Ende der Ergebnisspalte (calc: `.col-out` jedes Bereichs; der alte „Berechnung speichern“ bleibt versteckt) bzw. neben „Bericht ansehen“ (size). Klick → Namensfeld mit Vorschlag (calc: wie bisher „Einfeldträger L=7m“; size: Bezeichnung), Enter speichert, Escape bricht ab. Gleicher Name: Knopf wird „Überschreiben?“, zweiter Klick ersetzt. Danach „Gespeichert: „…“ · Rechenblätter ansehen →“.
  - calc: `saveCalc/saveFrameCalc(…, {key, quiet:true})`, dann `name` und **`draft = k4Snap()`** (alle Eingaben) in denselben Eintrag `statiq_sdf_<Zeit>`.
  - size: `savePos()` wie bisher (`statiq-size-positionen`, Bericht `statiq-size-bericht:<Name>`).
- **Öffnen:** `calc.html#blatt=<Schlüssel>` schreibt `draft` als Arbeitsstand (`muly-calc-entwurf`) vor `k4Restore()`; ältere Einträge ohne `draft`: nur Bericht. `size.html#blatt=<Name>` → `loadPos`. Beide melden „Rechenblatt geöffnet: „…““.
- **Bericht:** calc über `calc.html#report=<Schlüssel>` (ruft jetzt `showTab('saved')` erneut, sonst schaltete der Entwurf zurück — der Bericht war vorher unsichtbar); „←“ führt dann zurück zu `projekt.html` (`window.kReportBack`). size: gespeicherter Bericht direkt in der Seite, „Drucken / PDF“.
- **projekt.html neu** (Dateiname bleibt): Kopf „Rechenblätter“ + Anzahl, Filter Alle/Schnittkräfte/Bemessung (`kragr-blatt-filter`), Karten neueste zuerst (Systembild bzw. I-Profil, Marke, Typ, Datum, M/Q bzw. erfüllt · η), „Bericht“, „Öffnen“, ⋯ (Umbenennen inline, „In „Bemessung“ übernehmen“ für calc, Löschen mit „Wirklich löschen?“), „Alle als Datei sichern“ (`kragr:'rechenblaetter'`) und „Datei laden“ (liest auch alte Projektdateien, nur Berechnungen und Nachweise). Leer: Hinweis und Links zu beiden Modulen.
- **„＋ Nachweis“ an jedem Schnittkräfte-Rechenblatt** (übernommen aus dem früheren Positions-Menü): passende Nachweise je System (`ZIELE`, `ZL`; Rahmen getrennt nach Riegel/Stiel, beim Rahmen zusätzlich je Knoten Schweißnaht an den Stabenden und Stützenfuß am gelenkigen Fußpunkt, First eingeschlossen). Link `size.html#calc=<Schlüssel>&ziel=…&part=…&ende=i-k`. size: neue Funktion `ciEnde(entry, ik)` (vorher im Block data-pm-size) übernimmt M, Q, N am Stabende, Name „<Rechenblatt> · Stab i–k“. Menü an der Karte ausgerichtet (kein seitliches Verschieben am Handy).
- **Kollision vermieden:** Die Klassen des Speicher-Bausteins heißen `kbl-*`, weil `kb-*` schon die schwarze Ergebnisleiste in calc belegt (`.kb-l` hätte die Leiste aufgebläht).
- **Reste aus data-pm in blatt.js (`legacy()`)**: `mulyAltProj()` (Prüfstände), Ordner-Symbol → projekt.html, `#k-verfoot` (Version unten am Handy).
- **Verworfen heißt:** `statiq_sdf_pos_*` und size-Einträge mit Zuordnung in `statiq-projekt` (oder Quelle `statiq_sdf_pos_*`) werden nirgends gezeigt (Liste, Startseiten-Zähler, alter calc-Speicherreiter), bleiben aber im Speicher.
- **Menü und Namen:** `kmod('proj')` und k5-Menü „Rechenblätter · Gespeichert · als PDF drucken“ (4 Sprachen), Symbol Blatt mit Eselsohr; Hinweispunkt „ungespeichert“ am Menü entfällt. k5-pages: Positions-Akkordeon entfernt. Startseite: Kachel „Rechenblätter“ mit Zähler, Fußzeile. rechtliches: Datenschutz-Satz zur Speicherung angepasst.
- **Tests:** umgestellt auf Rechenblätter: test_calc_bedienung (Menü „＋ Nachweis“ und Übergabe), test_knoten (Stabenden über `#calc=…&ende=`), test_design_k5, test_satteldach, test_rahmen_einheitlich, test_rechtliches, test_design_kragr, test_calc_ux, test_marke_kragr, test_vertrauen. Neu `test_rechenblaetter.py` (35, Sollwert von Hand: L = 7 m, F = 10 kN bei 2,5 m, q = 5 kN/m auf 0–5 m → A = 22,5 kN, max M = 40,625 kNm unter F). Entfernt: `test_projekt.py`, `test_projekt_menue.py`, `test_projekt_link.py`, `test_projektmodus.py`.

## Karten klappen weich auf (FLIP mit GSAP) — calc v0.11.10 · size v0.7.8 · ref v0.3.46 · projekt v0.1.23 · rechtliches v0.1.15

Valentin hat aus der GSAP-Demo Idee 3 gewählt (Karten gleiten beim Aufklappen). Die Zeichen-Animation der Verläufe und die Zeitleiste im Rechenweg sind noch offen.

- **GSAP 3.13.0 selbst gehostet**: `k5/gsap.min.js` (nur der Kern, ca. 72 KB). Kein CDN, damit die App offline läuft. `k5/inject.py` setzt `<script data-k5-gsap src="k5/gsap.min.js" defer></script>` vor den k5-Baustein auf alle sechs Seiten. `sw.js` speichert die Datei vor (VERSION `statiq-2026-10-27-5`). Lizenz: GSAP Standard License (kostenlos), in rechtliches.html in vier Sprachen genannt.
- **`flip()` in `k5/k5.js` neu**: `measure(els)` merkt sich Lage und Höhe der Karten und zusätzlich (`.flow`) alles, was im Fluss danach kommt (nächste Geschwister auf jeder Ebene bis `body`, ohne fixed/sticky/absolute, ohne script/style, höchstens 240). Nach der Änderung: laufende Tweens beenden, Inline-`transform`/`clip-path` löschen, neu messen. Dann gleitet jedes Element per `y` von der alten an die neue Stelle; eine gewachsene Karte wird per `clip-path: inset(… round Radius)` von oben nach unten aufgedeckt. Dauer 0,26 … 0,48 s, `power2.inOut`, `clearProps` räumt am Ende auf. Elemente, die vorher und nachher außerhalb des Bildschirms liegen, springen.
- Damit ist die offene Höhen-Animation aus der Animationsprüfung für die Karten erledigt: keine `height`-Animation mehr, also kein Layout je Bild. Ohne GSAP (`window.gsap` fehlt) läuft die alte Höhen-Animation weiter. Im ruhigen Modus (`html.k5-still`, „Bewegung reduzieren“) keine Bewegung.
- Gilt für die k5-Akkordeons und die fremden Klapp-Mechaniken (`FOREIGN`: Lasten, Lastzeilen, size-Faltkarten, Rechenschritte, ref-Seitenleiste).
- Fallstrick: Ein Element mit `transform` wird für 0,3 s Bezugsrahmen für `position:fixed` darin. Bisher liegen keine fixen Elemente in den Karten.
- `k5/inject.py` findet den Hauptordner jetzt selbst (Aufruf `python3 k5/inject.py`).
- Tests: `test_flip.py` (21) neu: GSAP auf allen Seiten geladen, Service Worker, kein CDN; mitten in der Bewegung clip-path und transform, keine Höhen-Animation; danach keine Reste und alles an der Layout-Stelle; dreimal schnell tippen; size-Faltkarte; ruhiger Modus; Rückfall ohne GSAP.

## Menü: Symbole als Fachskizzen — calc v0.11.9 · size v0.7.7 · ref v0.3.45 · projekt v0.1.22 · rechtliches v0.1.14
Valentin: Bezeichnungen im Menü ändern, Paragraf nicht verwenden („hat was von Jura“). Vier Varianten gezeigt (Fachskizzen, Formelzeichen ohne §, Leitmotiv Kragarm, ohne Symbole); gewählt: **A · Fachskizzen**.
- `k5/k5.js`, `MODS`: Symbole als SVG mit `stroke="currentColor"` (Farbe folgt dem Text, hell/dunkel/aktiv): Schnittkräfte = Einfeldträger mit zwei Auflagern und Momentenlinie, Bemessung = I-Profil, Wissen = aufgeschlagenes Buch; Projekte = Ordner (20 px). Mit `k5/inject.py` in alle sechs Seiten verteilt, deshalb überall die letzte Stelle hochgezählt.
- Die neuen Modulnamen im Menü (seit v0.11.8) erscheinen erst nach dem Neuladen der App; Valentins Handy zeigte noch den alten Stand 0.7.5 aus dem Speicher.

## Zusammenführung mit k5, Bewegung mit Lernwert (gleitende Verläufe, Biegelinie, „Schnitt führen“) — calc v0.11.8
**Ausgangslage (27.10.):** Es gab zwei parallele Linien. (1) Entwicklungslinie calc 0.11.3 → 0.11.7 (Lastfälle, Stufen, Federn, Lagerzeichen), lag nur als Zip vor, ohne die Design-Schicht k5. (2) GitHub: k5 (auf 0.11.1 als „0.11.2“ gebaut), Satteldach 0.11.3 und in einem weiteren Chat eine eigene Lastfall-Umsetzung „0.11.4“ (über ein „+“ in der System-Karte) und „0.11.5“ (Bewegung). Zusammengeführt auf Basis der Entwicklungslinie (Zip 0.11.7):
- **Lastfälle:** die Umsetzung der Entwicklungslinie bleibt (Karte in „Erweitert“, W1/W2, Bemessung nimmt die Umhüllende). Die GitHub-Variante mit „+“-Baukasten und Kürzeln an den Lastzeilen entfällt; Stufen und „Erweitert“ decken denselben Wunsch ab („das System aufbauen“).
- **k5 wieder drin** (index, calc, size, ref, projekt, rechtliches; `k5/inject.py`, Pfade beim Aufruf aus dem Repo-Ordner anpassen; Startseite `<header … k5-idx>`). **Bei jedem Upload darauf achten, dass alle sechs Seiten `data-k5` enthalten.**
- **k5 und Stufen:** vertragen sich, mit einer Ausnahme: Die Knotenkarte wurde von beiden gefaltet (doppelte Kopfzeile, ließ sich nicht mehr öffnen). Jetzt faltet nur k5 sie (`k11Fold` kehrt bei `.k-knoten` zurück, wenn `style[data-k5]` da ist); die Lastfälle-Karte (`.k-lfres`) falten weiter die Stufen (Ansichts-Chips bleiben sichtbar). Die früheren k5-Unterabschnitte im Rahmen-System entstehen nicht mehr, weil die Stufen sie ersetzen (Stufe ② „Lager und Gelenke“).
- **k5-Menü auf die neuen Modulnamen umgestellt** (`k5/k5.js`): fett „Schnittkräfte · Bemessung · Wissen · Projekte“ über `kmod`, darunter die Beschreibungen der Startseite („Rechner · Träger und Rahmen“ …), Menüknopf „Menü öffnen (Schnittkräfte)“, Versionszeile „kragr · Schnittkräfte v…“. Vorher stand dort noch „calc/size/ref“ und „Meine Projekte“ (k5 war vor der Umbenennung gebaut).
- **Ältere Tests auf k5 umgestellt** (Entscheidung Valentin: k5 behalten): Bedienung über das Menü statt über die versteckten Knöpfe der alten Kopfzeile (`#k5-burger` → `[data-mod=projekt]`, `#k5-ueb`, `#k5-theme button[data-v]`, `#k5-lang button[data-v]`) in test_calc_design2, test_calc_uebung, test_size_uebung, test_calc_ux, test_size_ux, test_projekt, test_projekt_menue, test_projektmodus, test_rechtliches, test_dunkel. Kopfzeile neu vermessen (58 px Handy / 68 px Rechner, Menüknopf 44 px, rechte Kante = Menüknopf) in test_design_kragr, test_rahmen_einheitlich, test_projekt_menue. Akkordeons von k5 vor dem Antippen öffnen (Positionen in „Projekte“: `op()` in test_projektmodus; Eingabekarten in „Bemessung“: `openfor()` in test_size_design3). Texte in zugeklappten Karten über `textContent` (test_rechtliches, test_vertrauen, test_size_schub, test_satteldach). „Wissen“ am Handy: Themenliste über den Seitenkopf (k5) statt „☰ Alle Themen“ (test_ref_layout). M/Q/N/w-Segment: weiße Fläche `.k5-pill` (test_calc_design2).
- Ungenutzte Schriften aus einem alten Designtest (DM Sans/Mono, Bebas Neue, Inter latin) aus `fonts/` entfernt; `test_design_k5.py` steht jetzt in `run_all.py`.
- **Bewegung (Wahl aus drei Demos: A und B, nicht C „Laststellungen abspielen“), Block `<style data-motion>` + `<script data-motion>` am Ende von calc.html:**
  - **A, gleitende Verläufe:** Wrapper um `renderDiagram` (nur ohne `data.target`, also nicht im Bericht). Der zuletzt sichtbare Verlauf wird an den Stellen des neuen ausgewertet (`valAt`, linear über `ts`) und in 280 ms (easeOut) überblendet, auch die zweite Grenzlinie der Umhüllenden (`mem.alt`). Nur bei gleicher Stabgeometrie, sonst sofort. Mehrere Aufrufe in einer Rechnung (Lastfälle rechnen mehrfach) laufen ohne Zwischenbild zusammen, sichtbar wird nur der Übergang vom alten zum endgültigen Bild. `kragrMotion.shown[sys]` = sichtbarer Stand.
  - **A, Biegelinie:** in den Skizzen von Einfeldträger, Kragarm und Durchlaufträger grau gestrichelt unter dem Träger, überhöht auf 10 px, aus `lastCalc[sys].plot.w`, gleitet mit; Lage über die schwarzen Träger-Rechtecke der Skizze (`blBeam`).
  - **B, Schnitt führen:** Leiste `.k-cutbar` unter Verlauf und Beschriftung, Knopf „Schnitt führen“ (Akzentblau). Ziehen/Tippen setzt den Schnitt (Rahmen: nächster Stab über `memGeo`), Pfeiltasten ±0,1 m, Einrasten (7 px) an Elementgrenzen (Lasten, Auflager, Gelenke). Freikörper links hinterlegt (Rahmen: Stäbe davor ganz). Werte exakt aus dem **mitgeschnittenen Modell** der letzten Rechnung (Wrapper um `frameSolveDSM` → `CAPM`), dadurch stimmen Federn, Setzungen, Temperatur und die angezeigte Kombination. Bei der Umhüllenden: Spanne „min … max“ aus `lastCalc[sys].plot.env` (Vorzeichen der Verläufe → Löser über `DSGN`). Sprung an Lastpunkten „links | rechts“. Vorzeichen wie die Knotentabelle. 4 Sprachen, im Übungsmodus und im Druck verborgen.
  - Ohne Bewegung (`prefers-reduced-motion`, `html.k5-still` in automatisierten Browsern) springt alles. Tests mit Bewegung über `calc.html?k5motion`.
- **Prüfung der vorhandenen Animationen (offen):** Kartenhöhe per `height` (k5, FLIP), Ausnutzungsbalken per `width` (k5), gleitende Fläche mit `width`, sechs `transition: all .15s`. Vorschlag: `clip-path`/`scaleX`, Eigenschaften einzeln nennen; Änderungen in `k5/` und mit `inject.py` verteilen.
- **Tests:** neu `test_bewegung.py` (24; Handwerte Einfeldträger mit Sprung, Pfeiltaste, Einrasten, Kragarm, Zweifeldträger über B, Setzung M_B = 9,575, Umhüllende −89,06 … −31,25, Rahmen-Referenz, Freikörper, Übungsmodus, Englisch, ohne Bewegung). Angepasst an k5 + Stufen: `test_stufen.py` (Knotenkarte über k5), `test_knoten.py` (k5-Speicher `kragr-k5-acc`), `test_design_k5.py` (Rahmen: Stufe ② statt k5-Unterabschnitte).

## Einheitliche Systemdarstellung — calc v0.11.7
Wunsch: Systeme einheitlicher, weniger Farben (grau/schwarz), Lagerzeichen wie im Lehrbuch. Vorschläge A/B/C gezeigt, gewählt: **Variante B (offen, leicht)**, Wegfeder **Zickzack**, Verläufe **auch grau**.
- **`ksSup(type, x, y, o)` (Hauptskript, vor `contSupportSVG`)** → `{svg, depth}` für alle Skizzen und Verläufe: Festlager = Dreieck als Kontur + Grundlinie mit Schraffur; Loslager = Dreieck + Gleitlinie parallel zur Unterseite + Grundlinie mit Schraffur; Einspannung = Wand/Grundlinie direkt am Stab mit Schraffur (`o.dir` down/left/right); Gelenkkreis am Knoten; Federn aus `o.sp`: c_V Zickzack zwischen Knoten und Dreieck, c_H Zickzack zur Seite mit Wand, c_φ Spirale mit Arm zur Schraffur. Helfer `ksHatch`, `ksWall`, `ksTri`, `ksZig`, `ksSpiral`, Farben `KS`.
- Verwendet in drawBeam (Beschriftung und Maßlinie rücken nach `depth`), drawCantilever (kein grauer Block mehr), drawContinuous/`contSupportSVG` (Feldbeschriftung nach `depth`, viewBox wächst), drawFrame (`kFootY` → viewBox-Höhe), renderBeamDiagram/renderCantDiagram/renderContDiagram/renderFrameDiagram (kleiner, `s` 0,7–0,8).
- **Farben:** `CLR` (Lasten) grau/schwarz, Gelenke schwarz, Knotennummern grau, Temperatur-/Federbeschriftung grau; `diagColors`/`diagFill`/Eckwerte grau/schwarz, Millimeterpapier grau (`#fcfcfd`, Linien `#eceef1`/`#dcdee3`; `repMono` kennt den neuen Hintergrund), Umschalter M/Q/N/w einheitlich dunkel. UI-Elemente (Chips, Lastzeilen-Symbole, Akzent) unverändert.
- Test neu: `test_lagerzeichen.py` (10).

## Federn, Setzungen, Temperatur — calc v0.11.6
Dritter Baustein „Schnittkraftrechner ausbauen“ (abgeschlossen: Satteldach, Lastfälle, Stufen, jetzt Federn/Setzungen/Temperatur).
- **Federn und Setzungen (`SUPX`, Hauptskript):** `SUPX[bereich] = {on, A:{cv, sv, ch, sh, cr, sr}, …}` — c in kN/m bzw. kNm/rad (leer/0 = starr), s in mm (↓ +), u in mm (→ +), φ in mrad (↺ +). Eingabe (`<script data-supx>` am Ende): Rahmen/DLT in Stufe ② (vor „Weiter“), Einfeld-/Kragträger unter „Erweitert“; Schalter „Federn und Setzungen“; Felder je Lager nach Lagerart (lotrecht immer, waagerecht nur Rahmen mit Fest-/Einspannlager, Drehung nur Einspannung). Gespeichert im Entwurf (`k4Snap().supx`, beim Start aus localStorage gelesen), im Schnappschuss `lastCalc.x.supx` (nur Lager mit Werten), SDF `system.supx`, Signatur, Bericht („Lager B: s = 10 mm ↓“), Skizze (kleine Beschriftung `.k-sxsvg`), Kopfzeilen der Stufen („Federn/Setzungen“).
- **Rechnung:** `lineBuildModel`/`frameBuildModel` → `model.springs [{d,k,s}]` (Steifigkeit auf die Diagonale, k·s als Kraft) und `model.presc {dof: Wert}` (vorgegebene Verschiebung); `frameSolveDSM` berücksichtigt beides, Federkraft = Auflagerkraft. `LF_SETF` skaliert Setzungen (Lastfälle: Setzungen gehören zu G, ggf. eigener G-Teil ohne Lasten).
- **Temperatur:** neuer Lasttyp `temp` (Einfeld/Krag: `loads.x.temp`, DLT je Feld `seg.temp`, Rahmen `frameLoads.temp` mit Stab) mit ΔT (gleichmäßig), ΔT_M = T_u − T_o bzw. innen − außen, h [cm], α_T [10⁻⁵/K], A [cm²] (0 = dehnstarr). `tempRows` → ε₀ = α·ΔT, κ₀ = α·ΔT_M/h, EA = E·A (nur wenn A > 0, je Element `e.EA`). Element: Anfangsdehnung/-krümmung als Ersatzknotenlasten in `frameElemFeq`, Biegelinie + κ₀ξ²/2 in `frameDispAt`, `frameElemK` nimmt `e.EA`. Lastzeile, Chips, Skizze, Bericht, Lastfall T (ψ = 0,6 / 0,5 / 0). Kurzfassung „ΔTₘ“ ohne Unterstrich (die Tiefstellung `data-sub` würde sonst die Kurzfassung endlos neu bauen → Seite hing).
- `rwCont`: bei Federn/Setzungen/Temperatur Hinweis statt Dreimomentengleichung. `test_calc_design2.py`: Lasten-Menü mit einem Eintrag mehr (Temperatur).
- Test neu: `test_federn.py` (19, Handwerte: Federn im Einfeldträger, Drehfeder am Kragarm, Setzung im Zweifeldträger M_B = 9,575 kNm, Temperaturkrümmung w = 2,5 mm, Zwang N = −252 kN, Zweigelenkrahmen H = 0,308 kN).

## Eingabe in Stufen — calc v0.11.5
Wunsch: Eingabe übersichtlicher, die Seite „baut sich auf“, ohne dass Funktionen verloren gehen.
- **`<style data-stufen>` + `<script data-stufen>` am Ende von calc.html** (nach data-lf). `k11Build()` ordnet die Eingabespalte um und verschiebt dabei nur vorhandene Elemente (ids, Handler, Entwurf bleiben):
  - Skizze immer oben (System-Karte mit Skizze, Chips, Tipp-Hinweis; beim Einfeld-/Kragträger auch die Länge).
  - Rahmen und Durchlaufträger: ① Abmessungen (b/h/hA/hB bzw. Felder mit I/I), ② Lager und Gelenke (Rahmentyp, Lager A/B, Gelenke, Grad n bzw. Endlager, Kragarme, Gelenke in `#cont-sup-inputs` — renderContUI schreibt dorthin, wenn vorhanden), ③ Lasten (Rahmen: die bisherige Lasten-Karte mit Nummer; DLT: Stufe um `#span-load-cards`).
  - Einfeld- und Kragträger: Lasten + Erweitert.
  - „Erweitert“ (alle): Riegelform/Satteldach und Kopfhalterung (Rahmen), Steifigkeit EI (vorher nur im w-Diagramm; dort jetzt Hinweis `#ei-hint-*` mit Knopf „Erweitert öffnen“), Lastfälle nach EC 0. Kopfzeile meldet Abweichungen vom Standard („Satteldach · EI geändert · Lastfälle an“).
  - Kopfzeilen mit Zusammenfassung („b = 5 m · h = 4 m“, „A ⊞ · B △ · n = 2“, „Dreigelenkrahmen · statisch bestimmt“, „2 Felder · L = 5 / 5 m“, „△ ○ ○ · 1 Gelenk“); „Weiter: … ›“ klappt zu und öffnet die nächste Stufe. Erster Besuch: ① offen, ② zu, ③ offen, Erweitert zu; Zustand je Bereich in `statiq-stufen`.
- **Ergebnisse gestaffelt:** Rechenweg standardmäßig zu (`statiq-rw-closed` jetzt '1'/'0', fehlt = zu), Knoten und Lastfälle als Karten mit Kopfzeile („5 Knoten · 4 Stäbe“, „max M = 39,84 kNm · 1,35·G + 1,5·Q“), standardmäßig zu (`statiq-res-fold`); bei den Lastfällen bleiben die Ansichts-Chips sichtbar.
- **Tests:** neu `test_stufen.py` (24). Ältere Tests, die Elemente in zugeklappten Stufen anklicken oder lesen, öffnen am Anfang alle Stufen und Karten über localStorage (test_calc_ui, test_calc_rechenweg, test_uebung_lernpfad (+ Wartezeit vor dem Antippen), test_calc_design2, test_knoten, test_satteldach, test_lastfaelle).

## Lastfälle und Kombinationen nach EC 0 — calc v0.11.4 · size v0.7.6
Zweiter Baustein „Schnittkraftrechner ausbauen“ (danach: Lagerfedern, Setzungen, Temperatur).
- **Eingabe:** je Bereich eine Karte „Lastfälle nach EC 0“ vor dem Berechnen-Knopf: Schalter `lf-on-<bereich>`, Nutzlast-Kategorie `lf-cat-<bereich>` (A–F, H mit ψ₀/ψ₁/ψ₂ nach DIN EN 1990/NA), beim Durchlaufträger `lf-feld-cont` (Nutzlast feldweise, Standard an). Alles Eingaben im Tab → automatisch im Entwurf. Jede Lastzeile bekommt (nur wenn eingeschaltet) die Wahl G · Q · S · W1 · W2 (`values.lf`, Standard G); Kurzfassung „· LF Q“.
- **Rechnung (`<script data-lf>` am Ende von calc.html, Hülle um alle `calculate*`):** Lauf mit allen Lasten (charakteristisch, Lastbild/Skizze fürs Speichern), dann je Teillastfall eine Einheitsrechnung (alle Lasten bleiben aktiv, nur skaliert → gleiche Elemente), Abtastung auf gemeinsamem Raster (`lfSample`), Überlagerung `lfCombine`: je Stelle und je Option (γ_G 1,35/1,0 × Leiteinwirkung) die ungünstigste Auswahl der Teillastfälle (positiv/negativ wirkende, W1/W2 ausschließend) → Grenzlinien max/min für M, Q, N, Auflager-Grenzwerte, maßgebende Kombinationen (max M, min M, max |Q|, max |N|) mit Faktoren; GZG charakteristisch (γ = 1) für die größte Verschiebung als echte Biegelinie. Zum Schluss ein Lauf mit der angezeigten Kombination (Tabellen, Knoten, Rechenweg = Bemessungswerte), Lasten zurückgesetzt, Skizze neu.
- **Ansichten (Chips in der Karte „Lastfälle und Kombinationen“):** Umhüllende (Standard; Verläufe = Grenzlinien, `mem.alt` in renderDiagram/renderFrameDiagram, Eckwerte beider Linien), max M, min M, max |Q|, max |N|, max w (GZG), je Lastfall charakteristisch. `LF_VIEW` nicht gespeichert.
- **Speichern/Bericht:** `lastCalc.x.lf` und SDF `lf` (Kategorie, Lastfälle mit Lasten und ψ, maßgebende Werte mit Stelle und Formel, Auflager-Grenzwerte, Ansicht), `plot.env` (Grenzlinien im Vorzeichen der Verläufe, Linienträger mit geschlossener Q-Linie), Rechenweg der angezeigten Kombination (`lfRw`). Bericht: Lasten mit Lastfall, Abschnitt „Lastfälle und Kombinationen“ (`lfReportBlock`), Diagramme als Umhüllende, wenn beim Speichern angezeigt. `#report=` öffnet jetzt nach DOMContentLoaded.
- **Bemessung:** `calcSchnitt` nimmt bei `plot.env` die Grenzwerte (M, V, N) — auch wenn beim Speichern ein einzelner Lastfall angezeigt war. Knoten-Übergabe: Stabendkräfte der angezeigten Kombination.
- `harness.js`/Node-Tests: LF_CAP-Zuweisungen in try/catch; `harness_beam.js` liest nur noch das Hauptskript (nicht-gieriger Ausdruck, sonst käme `<script data-lf>` mit). `test_calc_design2.py`: drei Karten in der Eingabespalte. Test neu: `test_lastfaelle.py` (29, Handwerte Einfeldträger, Zweifeldträger feldweise/nicht feldweise, Rahmen mit Schnee und Wind 1/2, Bericht, Bemessung, Entwurf, Englisch, Übungsmodus).

## Satteldachrahmen — calc v0.11.3 · size v0.7.5 · projekt v0.1.21
Erster von drei Bausteinen „Schnittkraftrechner ausbauen“ (danach: Lastfälle + EC0-Kombinationen, dann Lagerfedern/Setzungen/Temperatur).
- **Eingabe (Rahmen):** neuer Schalter „Riegelform: Gerade | Satteldach“ unter h<sub>A</sub>/h<sub>B</sub>; beim Satteldach Felder „Stich f“ (über der Verbindungslinie der Traufen) und „First x<sub>F</sub>“ (waagerecht ab Ecke links, Standard b/2, begrenzt auf 0,05…0,95·b). Zustand im versteckten Kontrollkästchen `fGable` + Eingaben `fF`, `fXF` → automatisch im Entwurf (k4Inputs). Breite ändern: ein mittiger First bleibt mittig (`gableSyncB`).
- **Rechnung:** Riegel bleibt EIN Stab `rafter` (Parameter t = x/b, Positionen weiter waagerecht), läuft aber als Polygonzug über den First; `frameGableOf/frameGable`, `frameRafY`, `frameRafLen`. `frameBuildModel(…, cfg.gable)` teilt am First (eigener Knoten `nF`), Streckenlasten v/n/h je Element, Einzellasten ⊥/∥ zum jeweiligen Riegelabschnitt (am First: Winkelhalbierende).
- **Vorlage Dreigelenkrahmen:** Gelenk im First statt in Riegelmitte.
- **Skizze:** Riegel als Polygonzug (`.k-raf`), Lastpfeile „n“/„h“ je Abschnitt, Einzellasten auf dem Riegel jetzt rechtwinklig bzw. parallel zum Riegel gezeichnet (wie gerechnet; vorher immer lotrecht), Stichmaß „f=…m“, Faser als Polygonzug, Kopflager an der richtigen Ecke (vorher immer an der höheren).
- **Verläufe/Bericht:** `memGeo(mem)` — Stäbe mit Knick (`mem.kink={t,x,y}`) in renderDiagram, renderFrameDeflection und den Rahmenecken (Riegelnormale je Abschnitt). SDF: `geometry.gable {f,xF}`, `plot.gable`, `plot.Lraf`; Signatur und Name enthalten f; Bericht-Geometrie „Satteldach: f = …, x<sub>F</sub> = …“. Theorie-Fenster (DE/EN): Formel H = q·b²/(8·(h+f)).
- **Knoten:** First als eigener Knoten (`kind:'first'`, Name „First“, ggf. „mit Gelenk“), Riegelstäbe heißen „Riegel links/rechts“ (`bar.side`). Projekte bietet am biegesteifen First die Schweißnaht an beiden Riegelenden an (`kn_first`). size nimmt als Riegellänge den Polygonzug (`P.Lraf ?? P.b`).
- `statiq-tests/harness.js` kennt die neuen Funktionen (frameGableOf …). Test neu: `test_satteldach.py` (24, Handwerte Dreigelenk-Satteldach, Firstlast, Wind ⊥ Dachfläche, Speichern, Bericht, Sprachen).

## Neue Modulnamen: Schnittkräfte · Bemessung · Wissen · Projekte — calc v0.11.2 · size v0.7.4 · ref v0.3.44 · projekt v0.1.20 · rechtliches v0.1.13

Valentin: „Die Bezeichnungen calc, ref und size gefallen mir nicht mehr … lass es uns simpel halten.“ Gewählt (Rückfrage): **Schnittkräfte · Bemessung · Wissen** und „Meine Projekte“ → **Projekte**. EN: Internal forces · Design · Reference · Projects; FR: Efforts · Dimensionnement · Référence · Projets; ES: Esfuerzos · Dimensionado · Referencia · Proyectos.

- **Unverändert (bewusst):** Dateinamen (`calc.html`, `size.html`, `ref.html`, `projekt.html`), Speicher-Schlüssel (`statiq-*`, `muly-*`, `statiq_sdf_*`), interne Bezeichner (`sys`, `'calc'` in SDF `module`, Funktionsnamen) und Code-Kommentare. In diesem Dokument heißen die Module weiter calc/size/ref.
- **Gemeinsamer Block `<script data-mod>`** (identisch in calc, size, ref, projekt, rechtliches; direkt nach `<style data-frame>`): `window.KMOD`, `kmod(m[, L])`, `kmodApply()` setzt alle `[data-mod]`-Texte und bei `<html data-kpage="calc|size">` den Seitentitel („Schnittkräfte — kragr“). Sprache: `calcLang` → `LANG` → `statiq-lang`. calc ruft `kmodApply` nach Sprachwechsel (Wrapper um `applyCalcTranslations`), projekt/rechtliches in `applyLang`/`render`.
- **Kopfzeile:** Modul-Links mit `data-mod`. Bis 760 px stehen die drei Module als eigene Zeile unter Logo und Werkzeugen (Kopfzeile 98 px statt 58 px, aktives Modul unterstrichen, Breite nach Textlänge, damit „Dimensionnement“ passt); ab 761 px einzeilig (68 px). CSS im gemeinsamen `data-frame`-Block.
- **Texte:** Fließtext nennt die Module als Namen in Anführungszeichen der Sprache („Schnittkräfte“, “Internal forces”, « Efforts », «Esfuerzos»). In size/ref sind deutsche Texte zugleich Schlüssel der Sprachdateien → Schlüssel und Werte wurden gemeinsam umgestellt (Skript im Arbeitsordner, Schlüssel immer mit deutschen Regeln). Berichte: „kragr · Schnittkräfte“ (calc, `kmod('calc')`), „kragr · Bemessung v…“ (size, `_L`-Schlüssel jetzt `kragr · {} v{}`), Fußnote „kragr · Wissen v…“ (ref). Versionszeile am Handy: „kragr · Schnittkräfte v0.11.2“.
- **Startseite:** Kacheln heißen wie die Module; kleine Zeile darüber beschreibt (z. B. „Rechner · Träger und Rahmen“, `calc_id` …). Fußzeile (versteckt): „Schnittkräfte v… · Bemessung v… · Wissen v… · Projekte v…“.
- **Projekte:** Marken an den Einträgen „System“/„Nachweis“ statt „calc“/„size“; Abschnitte „① System (Schnittkräfte)“, „② Nachweise (Bemessung)“; Knopf „System anlegen“; neue Hinweistexte (4 Sprachen); „calc geändert — neu rechnen“ → „System geändert — neu rechnen“.
- Veraltete Einträge in `lang/ref.*.js` (alte Fußnote v0.3.20, „— kragr·ref“) entfernt.
- **Tests angepasst:** test_calc_ui, test_size_import, test_size_import_seite, test_fres, test_projekt, test_projekt_menue, test_projekt_link, test_projektmodus, test_rahmen_einheitlich, test_design_kragr, test_marke_kragr.

## Bedienung: schmale Projektzeile, aufgeräumte Einträge — calc v0.11.1 · size v0.7.3 · projekt v0.1.19

Valentin: Bedienung deutlich besser, aber weiter optimieren. Gewählt (Rückfrage): „Aufgeräumte Einträge“ in „Meine Projekte“ und „Schmalere Projektzeile“ in calc/size. (Nicht gewählt: „＋ Nachweis“ in zwei Schritten, Rückmeldung nach Übernehmen, kompakter Positionskopf, aufklappbare Knotenkarte, „Neu beginnen“, einheitliche Begriffe max V/Q.)

- **Projektzeile (`data-pm`, identisch in calc/size):** eine Zeile: ✕ (Abbrechen, `aria-label`) · „Pos. N Titel“ mit kleiner Unterzeile (System aus calc / Nachweis: …) · „Übernehmen und zurück“ (am Handy ≤ 560 px nur „Übernehmen“, `.kpm-long`/`.kpm-short`, `aria-label` immer lang). `position:sticky` direkt unter der Kopfzeile; Höhe der Kopfzeile als `--k-hdr-h` (gemessen in `hh()`, auch bei `resize`). Text `okS` in 4 Sprachen.
- **Meine Projekte:** keine Auswahlliste „Zuordnen …“ mehr. Je Eintrag ein Hauptknopf (System: „System bearbeiten“; Nachweis: „Öffnen“ bzw. bei veraltetem Stand „Neu rechnen“; lose calc-Berechnung: „Bericht ansehen“) und ein ⋯-Menü (`.more`/`.morem`, `menuToggle`): „Verschieben nach“ (andere Positionen), „Neue Position“, „Aus Position lösen“, beim System „Bericht ansehen“, bei veraltetem Nachweis „Öffnen ohne neu zu rechnen“. Datum als kleine Zeile unter dem Namen. Positionskopf: ⋯ mit „Umbenennen“ und „Position löschen“ (zweimal tippen). Aktionen über `data-asg`/`data-to` bzw. `data-del` (keine Namen mehr in `onclick`). Texte `more`, `rep1`, `moveH`, `openAsIs` (4 Sprachen).
- **Tests:** `test_projektmodus.py` (+ einzeilige, mitlaufende Projektzeile, ⋯-Menüs), `test_projekt.py` (Löschen über ⋯).

## Knoten und Stabendkräfte (Stufe 1 der Knotennachweise) — calc v0.11.0 · size v0.7.2 · projekt v0.1.18

Valentin: Schnittkräfte an Knoten (Rahmenecke, First …) in Verbindungsnachweise übernehmen. Plan: Stufe 1 Knotenkräfte in calc + Übergabe über „Meine Projekte“, Stufe 2 Stahlbeton-Rahmenecke (EC2 Anhang J) und Stahl-Schubfeld (EC3-1-8, 6.2.6.1), Stufe 3 Holz-Dübelkreis und First, später ggf. geschraubte Stirnplatte (Komponentenmethode). **Stufe 1 ist umgesetzt.** calc auf 0.11.0 (neue Funktion; mittlere Stelle hochgezählt, siehe Antwort an Valentin).

**Systematik (Wunsch von Valentin, Rückfrage geklärt):** Knoten längs des Tragwerks von links nach rechts nummeriert, beim Rahmen vom Auflager A (1) über Ecke links (2), Ecke rechts, Auflager B; **Gelenke sind eigene Knoten** (Dreigelenkrahmen: 1 A · 2 Ecke · 3 Gelenk · 4 Ecke · 5 B), Kragarmenden ebenfalls. **Gilt überall** (Einfeldträger 1–2, Kragarm 1 Einspannung · 2 freies Ende, Durchlaufträger Kragende/Auflager/Gelenke). Doppelindex: M_ik = Moment im Stab i–k am Knoten i (M21 = Stütze links an der Ecke, M12 = dieselbe Stütze am Fuß). **Vorzeichen wie die Verläufe**: M > 0 Zug unten bzw. innen (gestrichelte Faser), Q und N wie dort (N > 0 Zug). Ecke: M < 0 = schließend (Zug außen), M > 0 = öffnend.

**calc**
- `kStations(sys)` (aus den Eingaben, für Skizze und Rechnung), `kEnd(elems, mem, t, side)` (Element, das am Parameter t beginnt bzw. endet → `frameForcesAt`), `kKnoten(sys, elems)` → `{nodes:[{nr,kind,lab,sup,gelenk}], bars:[{i,k,mem,ik:{M,Q,N},ki:{M,Q,N}}]}`. Aufruf am Ende von calculateBeam/Cantilever/Continuous/Frame → `lastCalc[x].knoten`, gespeichert in `sdf.results.knoten` (saveCalc und buildSDF).
- Skizze: `knrSVG(x,y,n)` (Kreis mit Nummer, `.k-knr`) in drawBeam/drawCantilever/drawContinuous/drawFrame; Rahmen zusätzlich gestrichelte Faser innen (`.k-faser`), Nummern als Sperrflächen für `placeLabels`.
- Karte „Knoten und Stabendkräfte“ (`kKnotenCard`, `.k-knoten`, Texte `K9T` in 4 Sprachen) am Ende von `#<sys>-results`: Tabelle je Stab (Stabende ik/ki, M, Q, N), Knotengleichgewicht (M21 = M23 ✓, Einspannmoment, Sprung bei Einzelmoment, schließend/öffnend). Im Übungsmodus verborgen. Ab 10 Knoten Index mit Komma (M10,11).

**projekt v0.1.18**: im Menü „＋ Nachweis“ bei Rahmen eine Gruppe je Knoten: Ecke → „Stahl · Schweißnaht am Stab 2–1 (Stütze)“ / „… 2–3 (Riegel)“, gelenkiger Fußpunkt → „Stahl · Stützenfuß am Stab 4–3“ (Link `…&ende=i-k`); die früheren pauschalen Einträge Schweißnaht/Stützenfuß unter Riegel/Stiel entfallen, wenn das System Knoten hat (ältere Systeme: wie bisher).

**size v0.7.2** (data-pm-size): `&ende=i-k` setzt nach `ciDo` die exakten Stabendkräfte ein (Schweißnaht: Stirnplatte, M = |M_ik|, V = |Q_ik|, N = N_ik; Stützenfuß: N = −N_ik, V = |Q_ik|), Hinweisleiste mit M_ik/Q_ik/N_ik, Name „… · Stab i–k“, `CI_SRC.ende` wird gespeichert und bei „neu rechnen“ wieder angewendet. Neue Texte `cibEnde`, `cibStab` (4 Sprachen). Achtung: `CI_SRC` ist `let`, nicht `window.CI_SRC`.

**Noch offen:** Satteldachrahmen mit First gibt es in calc noch nicht (Riegel ist ein gerader Stab) — für den First-Nachweis braucht es zuerst diesen Rahmentyp. Knotentabelle noch nicht im calc-Bericht und im Gesamtbericht.

**Tests:** neu `test_knoten.py` (22; Sollwerte von Hand für Einfeldträger, Kragarm, Zweifeldträger, Knotenproben am Rahmen, Übergabe an size).

## „Meine Projekte“ als eigenes Kapitel — calc v0.10.1 · size v0.7.1 · projekt v0.1.17

Valentin: „Position als roter Faden“ gefällt besser, aber calc und size sollen eigenständige Rechner sein; Kombinieren und Speichern nur in „Meine Projekte“. Entscheidungen (Rückfrage): kein direkter Weg calc → size mehr (Schnittkräfte nur über das Projekt); Zugang über Startseite **und** Ordner-Symbol in der Kopfzeile (nur Link, kein Menü); im Projektmodus schreibt erst der Knopf „Übernehmen und zurück“, „Abbrechen“ verwirft. Versionen nur in der letzten Stelle.

**Eigenständig (ohne `?pos=`)**: keine Positionsleiste, kein Positionsmenü, kein Autospeichern in Positionen. calc merkt sich den Entwurf (`muly-calc-entwurf`), size seinen Stand (`statiq-size-v1`). calc ohne „Nachweis in size“ (K5-Menü, `k4ToSize`, `k4SizeBtns` entfernt), size ohne „Aus calc übernehmen“ in den Karten (`ciButtons()` macht nichts mehr). Die alten Hash-Wege `size.html#calc=…`/`#pos=…` funktionieren noch, speichern aber nichts mehr von selbst.

**Gemeinsamer Block `data-pm`** (ersetzt `data-pos` aus v0.10.0; identisch in calc und size) + `#k-pmbar` nach der Kopfzeile + `<script data-pm-early>`:
- `window.kragrPM = { on, gone, id, pos, params, sysKey, t, proj, saveProj, assign, setTitle, back, render }`; Seite meldet sich mit `window.kragrPMPage = { label(), apply(), cancel() }`.
- Projektzeile „Projekt · Pos. N · Titel · (System aus calc | Nachweis: Name)“ mit „Abbrechen“ / „Übernehmen und zurück“ (4 Sprachen). Unbekannte Position: Hinweis mit Link.
- Ordner-Symbol `#proj-btn` → `projekt.html`; altes `#proj-panel` verborgen, `mulyAltProj()` öffnet es noch (Tests). Version am Handy unten auf der Seite (`#k-verfoot`).
- `setTitle` nur solange `auto !== false`; projekt setzt `auto=false`, sobald der Titel von Hand geändert wird.

**calc im Projektmodus** (`calc.html?pos=<id>`): Arbeitsstand `muly-calc-arbeit:<id>` (übersteht Neuladen), Start aus dem übernommenen Stand `muly-calc-entwurf:<id>` bzw. Startwerte. `k7Apply()`: System nach `statiq_sdf_pos_<id>` (unverändert → alter Zeitstempel), Stand nach `muly-calc-entwurf:<id>`, `asg['c:…']`, Titel, zurück nach `projekt.html#pos-<id>`. `k7Cancel()` verwirft den Arbeitsstand.

**size im Projektmodus** (`<script data-pm-size>`): `?pos=<id>&check=<Name>` lädt den Nachweis (`&neu=1`: mit dem aktuellen System neu gerechnet), `?pos=<id>&ziel=<Bereich.Nachweis>&part=<riegel|stiel>` legt einen neuen an (Schnittkräfte via `ciDo`, Name „Bereich · Nachweis[ · Stiel]“), ohne `ziel`: freier Nachweis. `save()`/`load()` von `statiq-size-v1` sind im Projektmodus aus. Übernehmen: eindeutiger Name, Umbenennen ersetzt den alten Eintrag (inkl. Bericht), `asg['s:<Name>']`.

**projekt v0.1.17**: je Position „① System aus calc“ (System bearbeiten / System in calc anlegen) und „② Nachweise aus size“ (Öffnen, Neu rechnen) mit „＋ Nachweis“-Menü: passende Nachweise je System (wie früher in calc, Rahmen getrennt nach Riegel/Stiel) und „Anderer Nachweis (Werte von Hand)“. Rückkehr `#pos-<id>` scrollt zur Position und hebt sie kurz hervor. Langer Titel am Handy in eigener Zeile. Marke „aktuell“ und `openPos` (v0.1.16) entfallen.

**Tests:** neu `test_projektmodus.py` (28) statt `test_positionen.py`; `test_navigation.py` entfällt (Weg calc → size gibt es nicht mehr, Kern in `test_projektmodus.py`); umgeschrieben `test_calc_bedienung.py` (Schnittkräfte über Position), `test_projekt_menue.py` (Ordner-Symbol), `test_projekt.py`, `test_calc_ux.py`, `test_size_ux.py`, `test_size_design3.py`, `test_design_kragr.py`.

## Position als roter Faden — calc v0.10.0 (in v0.10.1 abgelöst, siehe oben) · size v0.7.0 · projekt v0.1.16 (Pencil: v0.1.15)

Valentin: Navigation fühlt sich „seltsam und nicht intuitiv“ an. Gewählt (Rückfrage): **„Position als roter Faden“** — alles gehört zu einer Position, gespeichert wird automatisch. Mittlere Stelle von calc (0.10) und size (0.7) wegen des Umbaus hochgezählt (angekündigt).

**Modell**
- `statiq-projekt` = `{name?, pos:[{id, nr, title, auto}], asg:{itemId: posId|null}, cur}`. Je Position genau **ein System**: `statiq_sdf_pos_<id>` (calc). Nachweise in `statiq-size-positionen` (wie bisher, nach Name), Zuordnung über `asg['s:<Name>']` oder über `src.key` = System der Position.
- Standard-Projektname wird nicht gespeichert (folgt der Sprache); eigener Name schon.
- calc-Entwurf je Position: `muly-calc-entwurf:<id>` (alter Schlüssel `muly-calc-entwurf` wird einmalig in die erste Position übernommen, nur wenn es genau eine Position ohne System gibt).

**Gemeinsamer Block `data-pos`** (identisch in calc und size, `<style data-pos>` + `<script data-pos>`, danach `#k-posbar` als feste Zeile nach der Kopfzeile + `<script data-pos-early>`, damit nichts springt)
- `window.mulyPos`: `proj, ensure, cur, sysKey, sysOf, checks, stale, setCur, add, setTitle(id, title, auto), assign, render, toggle, open, t`.
- Die Seite arbeitet bis zum Neuladen in der Position, mit der sie geöffnet wurde (`PAGE` in `cur()`); `add()` macht die neue Position **nicht** aktuell, das passiert erst in `switchTo` nach `beforeSwitch` (sonst landete der Stand der alten Position in der neuen — Fehler im ersten Wurf).
- Kopfzeilen-Knopf `#proj-btn` zeigt „Pos. N · Titel“ (am Handy Symbol), kein Speicherpunkt mehr. Fenster `#pos-panel`: Projektname, Positionen mit Status (erfüllt / nicht erfüllt / neu rechnen), „＋ Neue Position“, „Alle Positionen in ‚Meine Projekte‘ →“, Version (`#pos-ver`).
- Leiste `#k-posbar`: „Pos. N Titel ▾ · System · Nachweise n“ (Schritte als Links calc/size).
- Altes Projekt-Fenster `#proj-panel` bleibt verborgen im HTML (`hidden`); `mulyAltProj()` öffnet es noch (für ältere Tests/Übergang). `.col-out .save-btn` ausgeblendet.
- Seiten melden sich mit `window.mulyPosPage = {type, beforeSwitch, afterSwitch}`.

**calc**
- `saveCalc(sys, opt)` / `saveFrameCalc(opt)` mit `{key, quiet}`. `k7SaveSys(now)` sichert das System 1 s nach jeder Änderung in `statiq_sdf_pos_<id>`, setzt den Positionstitel automatisch (nur solange `auto`). Unverändertes System (ohne Zeitstempel und Skizze verglichen) behält seinen Zeitstempel, sonst stünden die Nachweise grundlos auf „neu rechnen“.
- `k4ToSize` nutzt den Schlüssel der Position. Ansicht „Gespeichert“ ist aus der Navigation verschwunden (nur noch `calc.html#report=` für lose, alte Berechnungen aus „Meine Projekte“). „Neu beginnen“ = „＋ Neue Position“.

**size** (`<script data-pos-size>`, `window.mulyK8`)
- Karte `#k-poscard` „Nachweise dieser Position“ unter der Auswahl: Liste (Tipp lädt; veraltete mit `data-stale` rechnen per Tipp mit dem aktuellen System neu), „In Pos. N aufnehmen“ für Eingaben ohne Position (Name aus Bereich · Nachweis statt Beispielname „Pos. 4 — …“; Positionstitel aus dem Nachweis, solange kein System da ist), „＋ Nachweis aus dem System“ (gleiche realistische Auswahl wie in calc).
- Der geladene Nachweis wird 0,9 s nach jeder Änderung automatisch gespeichert (Umbenennen inklusive); anderer Nachweis gewählt → nicht überschreiben.
- Leere neue Position: gleicher Nachweis mit Startwerten. Nach `#calc=`/`#pos=` kein automatisches Laden des ersten Nachweises (`__k8NoAutoLoad`). Stützenfuß aus calc setzt jetzt auch `CI_SRC` (war die einzige Übernahme ohne Quelle). Hinweisleiste: „Automatisch in Pos. N gespeichert als …“.

**projekt v0.1.16** (Übersicht): aktuelle Position umrandet mit Marke „aktuell“; je Position „① System“ (calc) und „② Nachweise“ (size), `openPos(id, href)` macht sie aktuell; „Öffnen“ beim System der Position geht in calc statt in den Bericht; „veraltet“ auch bei gleichem Schlüssel und neuerem Stand; neue Hinweistexte (4 Sprachen). v0.1.15: Stift-Knopf zum Umbenennen neben Projekt- und Positionsnamen (`kRename`).

**Tests:** neu `test_positionen.py` (24); `test_projekt_menue.py` neu geschrieben für das Positions-Menü; angepasst `test_calc_bedienung.py` (Neue Position statt „Neu beginnen“, keine Kopien), `test_calc_ux.py`, `test_design_kragr.py`, `test_navigation.py` (Rahmen in eigener Position), `test_projekt.py`, `test_size_ux.py`; `test_size.py`, `test_size_stahl.py`, `test_size_ext.py`, `test_size_import.py`, `test_size_holz2.py` öffnen das alte Fenster über `mulyAltProj()`.

## Weg calc → size → Meine Projekte entschlackt — size v0.6.7 · projekt v0.1.14

Valentin: Navigation beim Übertragen der Schnittkräfte und bei „Meine Projekte“ wirkt sperrig und etwas verbuggt. Gefunden und behoben:

1. **Projekt-Fenster sprang nach „Nachweis in size“ auf** und verdeckte am Handy die Seite. Jetzt: Hinweisleiste `#ci-banner` oben in der Eingabe (unter der Auswahl) mit den übernommenen Werten und Hinweisen, schließbar (✕). `ciDo(key, part)` übernimmt und zeigt die Leiste.
2. **Nachweis landete nicht in „Meine Projekte“** (nur die calc-Berechnung), und der Name blieb der Beispielname („Pos. 4 — Deckenträger“). Jetzt: beim Weg über das Menü in calc wird der Nachweis sofort als Position gespeichert, Name „<calc-Name>[ · Riegel|Stiel] — <Bereich> · <Nachweis>“ (z. B. „Einfeldträger L=5m — Stahl · Träger / Stütze“), eindeutig über `ciUniqueName` (gleiche calc-Quelle → aktualisieren, sonst „(2)“). Leiste meldet „In „Meine Projekte“ gespeichert als …“.
3. **Gleichnamige Positionen überschrieben sich still** (Standardname je Nachweisart). Durch 2. für Übernahmen entschärft; Hand-Positionen verhalten sich wie bisher.
4. **„→ size“ im calc-Projektfenster** übernahm in den gerade offenen size-Bereich, auch Wasserbau oder Bauphysik („nichts zu übernehmen“). Jetzt: ohne `ziel` und bei unpassendem Bereich wechselt size auf Stahlbeton Balken (Rahmen-Stiel: Stahlbeton Stütze) — `ciOk()`.
5. **„Aus calc übernehmen“ in den Karten** öffnete das Projekt-Fenster mit Auswahlliste + „Übernehmen“. Jetzt: Liste der letzten 6 calc-Berechnungen direkt unter dem Knopf (`.k-cimenu`, Rahmen zweimal: Riegel / Stiel), ein Tipp übernimmt. Ohne gespeicherte Berechnung: Hinweis und „calc öffnen →“.
6. **„Meine Projekte“: calc-Berechnung und Nachweis standen getrennt unter „Ohne Position“**, obwohl der Text anderes versprach. Jetzt bündelt `grouped()` automatisch: gehört ein size-Nachweis zu einer calc-Berechnung ohne Position, entsteht eine Position mit dem calc-Namen. Ausdrücklich gelöste Zuordnungen (`asg[...] = null`, auch nach „Position löschen“) werden nicht neu gebündelt.
- Neue size-Texte `cibClose`, `cibSaved`, `cibPick`, `cibNone`, `cibCalc` (4 Sprachen).
- Tests: neu `test_navigation.py` (11); angepasst `test_projekt.py` (automatische Position), `test_size_import.py` (Projekt-Fenster vor der Auswahl öffnen), `test_size_design3.py` (Liste unter dem Knopf).

## Übungsmodus als Doktorhut in der Kopfzeile, Schweißnaht aus calc — calc v0.9.7 · size v0.6.6

Valentin: (a) Schweißnaht soll aus calc nachweisbar sein, beim Riegel und beim Stiel. (b) Der Übungsmodus-Schalter soll nicht im Feld liegen, sondern oben in der Kopfzeile wie der Hell/Dunkel-Knopf, mit Doktorhut.

- **Übungsmodus-Knopf** `#ueb-btn` (`.ueb-hdr`) in `.hdr-tools` von calc und size, zwischen Projekte und Hell/Dunkel. Gemeinsamer Baustein `<style data-ueb>` + `<script data-ueb>` im head (vor dem Hauptskript): `mulyUebClick()` ruft `cUebToggle` (calc) bzw. `uebToggle` (size), `mulyUebSync()` hält `aria-pressed`, Farbe (an = Akzentfläche, weißer Hut) und Titel/Vorlesetext („Übungsmodus: An – Zahlen verborgen …“ / „Aus – vollständige Lösung“) aktuell; Texte liefert die Seite über `window.mulyUebText` (calc `tr('uebTog'|'uebOnH'|'uebOffH')`, size `tt('Übungsmodus')`, `tx('uebOnH'|'uebOffH')`). Beobachtet `body.uebung` und `<html lang>`.
- Entfernt: der Schalter `.ueb-tog` im Ergebnisfeld von calc (`cUebApply` legt nur noch den Hinweis unter die Live-Zeile) und in der Rechenweg-Leiste von size (`foldDetails`).
- Handy 360 px: Kopfzeile bleibt einzeilig (58 px); unter 370 px schmalere Knöpfe (30 px) und Logo 22 px.
- **Schweißnaht** im Menü „Nachweis in size“: Rahmen-Riegel, Rahmen-Stiel und Kragarm (Einspannung). size `CI_ZIEL.stahl` um `schweiss` ergänzt; `calcSchnitt` liefert je Stab `Mend/Vend/Nend` am Stabende mit dem größeren Moment; `importCalc` stellt Fall „Träger an Stirnplatte“ ein und setzt `sw-M`, `sw-V`, `sw-N` (N mit Vorzeichen, Zug +). Einfeld- und Durchlaufträger bekommen die Schweißnaht nicht angeboten (an gelenkigen Auflagern nur V; bleibt Handeingabe).
- Neue size-Texte „Einspannung“ und Hinweis zur Schweißnaht in EN/FR/ES.
- Tests: `test_calc_bedienung.py` (Schweißnaht Riegel/Stiel/Kragarm, 30 Prüfungen), `test_calc_design2.py`, `test_size_design3.py`, `test_calc_uebung.py`, `test_size_uebung.py` auf den Kopfzeilen-Knopf umgestellt.

## „Nachweis in size“ mit Auswahl des Nachweises — calc v0.9.6 · size v0.6.5

Valentin: Beim Tipp auf „Nachweis in size“ soll ein kleines Menü aufgehen, in dem man den Nachweis wählt (z. B. Stahlbeton Balken oder Holz Balken, beim Rahmen den Stiel als Stütze) — nur realistische Möglichkeiten.

- calc: Der Knopf `.k-tosize` öffnet `.k-tsmenu` („Welcher Nachweis?“). Ziele je System in `K5_ZIELE`, Texte in `K5T` (4 Sprachen):
  - Einfeldträger, Durchlaufträger: Stahlbeton Balken / Unterzug (Plattenbalken) / Platte (je m Breite), Stahl Träger, Holz Träger.
  - Kragarm: wie oben ohne Unterzug.
  - Rahmen: **Riegel** → Stahlbeton Balken / Unterzug, Stahl Träger, Holz Träger; **Stiel (der stärker gedrückte)** → Stahlbeton Stütze, Stahl Stütze (Träger/Stütze mit N), Holz Stütze, Stahl Stützenfuß.
  - Bewusst nicht angeboten: Bauphysik, Wasserbau, Grundbau, Mauerwerk (size übernimmt dort keine Schnittgrößen, nur Hinweise), Stützen bei Balken-Systemen (keine Normalkraft), Verbindungen und Sonderthemen.
- Aufruf: `size.html#calc=<Schlüssel>&ziel=<beton.balken|beton.unterzug|beton.platte|beton.stuetze|stahl.traeger|stahl.fuss|holz.bauteil>&part=<riegel|stiel>`.
- size: `ciGoto(mat, mode)` stellt Bereich und Nachweis ein (nur Ziele aus `CI_ZIEL`), setzt `ci-part`, dann `importCalc` wie bisher. Hash wird nur bei `#calc=` am Anfang ausgewertet (`#pos=…&calc=…` der Projektübersicht bleibt unberührt).
- Tests: `test_calc_bedienung.py` um die Menüs und fünf Ziele erweitert (27 Prüfungen).

## Bedienung: direkter Weg nach size, Lasten in der Skizze, Entwurf — calc v0.9.5 · size v0.6.4

Aus Valentins Frage nach Optimierungen der Klick-Logik; umgesetzt die Punkte 1–3 meiner Liste (Code `K4…`/`k4…` im `if(UX_ON)`-Block, vor dem ersten `k2All()`; Aufrufe in `k2All`).

1. **„Nachweis in size“** (`.k-tosize`) direkt unter den Ergebnis-Kacheln in allen vier Bereichen: rechnet, legt die Berechnung in „Meine Projekte“, falls sie dort noch nicht liegt (`window.projSavedKey` aus dem Projekt-Adapter, sonst `navSave()`), und öffnet `size.html#calc=<Schlüssel>`. Zweimal tippen legt keine Kopie an. Im Übungsmodus ausgeblendet.
2. **Lasten in der Skizze** (Einfeldträger, Kragarm): Tipp auf eine Last (Einzellast/H-M ±12 SVG-Einheiten, Streckenlast über ihrem Bereich) oder auf ihren Chip wählt sie aus: Chip gefüllt, Markierung in der Skizze (`.k-selmark`), Bearbeitung als Lastzeile direkt unter der Skizze (`.k-edit` mit `.k-slot`, gleiche Bausteine wie in der Lasten-Karte; Änderungen ziehen über `k3RefreshAll` Liste und Chips mit). Erneuter Tipp oder ✕ schließt. Tipp auf den Träger setzt eine neue Einzellast an dieser Stelle (auf 0,25 m gerundet) und öffnet sie. Hinweis unter den Chips. Geometrie aus `drawBeam`/`drawCantilever` (x0 30/50, x1 290, bY 70) in `K4GEO`.
3. **Entwurf** (`localStorage` `muly-calc-entwurf`): alle Eingaben mit ID der vier Bereiche, `loads`, `spanData`, `contCfg`, Rahmen-Lager, -Gelenke und -Lasten sowie der aktive Bereich werden 0,6 s nach jeder Änderung und beim Verlassen gesichert und beim Öffnen wiederhergestellt (`k4Restore`, `uid` wird hochgesetzt). Im Projekt-Fenster: „Eingaben werden automatisch gesichert.“ und „Neu beginnen“ (zweistufig: „Wirklich zurücksetzen?“). Speichern in „Meine Projekte“ bleibt wie bisher (oranger Punkt = noch nicht im Projekt).
- Projekt-Fenster calc und size: Status „Noch nicht in „Meine Projekte““ statt „Noch nicht gespeichert“ (`ppNew`, 4 Sprachen), weil die Eingaben ja gesichert sind (size sichert schon immer automatisch).
- Übungsmodus ausschalten schaltet jetzt auch die nicht sichtbaren Bereiche zurück (`cUebToggle`); fiel auf, weil calc den zuletzt benutzten Bereich wieder öffnet.
- Tests: neu `test_calc_bedienung.py`; `test_calc_design2.py`: Chip öffnet die Last jetzt unter der Skizze; `test_calc_uebung.py` wechselt vor dem EN-Teil auf den Einfeldträger.
- Offen aus der Liste: (4) nur eine offene Lastzeile, (5) Karten am Handy automatisch zuklappen, (6) Ergebnis → passende Eingabe, (7) ref-Links je Rechenschritt, (8) Stepper gedrückt halten, (9) größerer Info-Knopf, (10) zuletzt benutzte Systeme oben, (11) Rückgängig für alles.

## Einheitlicher Rahmen — calc v0.9.4 · size v0.6.3 · ref v0.3.43 · projekt v0.1.13 · rechtliches v0.1.12

Valentin: „kragr mal ganz links, mal weniger links, der Darstellungsrahmen ist unterschiedlich breit.“ Gemessen: Logo bei 24 px (calc/size/ref) bzw. 114/214 px (projekt/rechtliches), Logo 24 px bzw. 20 px, Kopfzeile 58/60/68 px, Inhalt 1180/952/1100/900 px breit.

- Neuer gemeinsamer Baustein `<style data-frame>` (identisch auf calc, size, ref, projekt, rechtliches, als letzter Stilblock im head): `--k-frame: 1180px`, `--k-gut: 24px` (Handy 16 px).
  - `.app-header.k-hdr`: Kopfzeile über die ganze Breite, Innenabstand `max(gut, (100% − 1180)/2 + gut)` → Logo und Werkzeuge stehen genau an den Rahmenkanten. Höhe 68 px (Handy 58 px), Logo 24 px.
  - `.k-frame`: Inhalt höchstens 1180 px, mittig, Rand wie oben → Inhalt beginnt an der Logo-Kante und endet an der Werkzeug-Kante. Gesetzt auf calc `main.main` (alle Bereiche), size `main.main`, ref `.layout`, projekt `.wrap`, rechtliches `#content` und `footer`.
- Kopfzeile überall gleich aufgebaut: Logo · `nav.header-links` calc size ref · `.hdr-tools` Projekte, Erscheinungsbild, Sprache. ref und rechtliches: Projekte als Link `a.proj-btn.proj-go` zu projekt.html (Beschriftung je Sprache per `<script data-frame>`); projekt: `span.proj-btn.cur` (aktuelle Seite, dunkel, `aria-current`). Version in ref/projekt bleibt als verstecktes `.version` (Anker für den Theme-Knopf).
- rechtliches: Absätze höchstens 75 Zeichen breit (Lesbarkeit im breiteren Rahmen). ref: Seitenleiste + Inhalt (+ Inhaltsverzeichnis ab Breitbild) jetzt im 1180-px-Rahmen.
- Die Startseite bleibt bewusst eigenständig (großes Logo, schmale Spalte, passt auf einen Bildschirm).
- Tests: neu `test_rahmen_einheitlich.py` (Höhe, Logo-Größe und -Kante, Inhaltskanten, Kopfzeilen-Inhalt bei 390/1280/1600 px); `test_projekt.py` sucht „Meine Projekte“ jetzt als `.app-header .cur`.

## Lastzeilen überall einheitlich — calc v0.9.3

Valentin: Beim Rahmen (und Durchlaufträger) sahen die Lasten noch aus wie vorher — „bitte überall vereinheitlichen“.

- Die Lastzeilen aus v0.9.2 gelten jetzt für **alle Systeme**: Einfeldträger, Kragarm, Durchlaufträger (Einzellast, Streckenlast, Einzelmoment je Feld/Kragarm), Rahmen (Streckenlast q, Einzel-/Horizontallast P) und die **Gelenke** von Rahmen und Durchlaufträger.
- Aufbau: Anbindungen `K3A` je System (`beam`, `cant`, `cont` mit `data-seg`, `frame`, `fhinge`, `chinge`) mit `list/upd/tog/rem/render/after/len`. Die Render-Funktionen (`renderLoads`, `renderContLoads`, `renderFrameLoads`, `renderFrameHinges`, `renderContHinges`) rufen bei vorhandenem DOM `k3Rows(sys, seg, type, el)`; ohne DOM bleibt der alte Weg. Ereignisse laufen gesammelt über Daten-Attribute (`data-key`, `data-tog`, `data-del`, `.k-opt`, `.k-mode`, `.k-sel`), keine onclick-Strings mehr in den neuen Zeilen.
- Rahmen: Stab als Umschalter (Linker Stiel · Riegel · Rechter Stiel), Richtung als Auswahl (lange Texte), Position/Bereich als Schieber bis zur Stablänge; P-Zeile mit „F ⊥ Stab“ und „H ∥ Stab“ (oranges Symbol). Kurzfassung wie bisher mit Stab („… · Riegel“).
- Durchlaufträger: jede Karte „Feld n — Lasten“ wird zur Lasten-Karte (`k2MergeCont`), Zwischenüberschriften entfallen, ein Menü „+ Last hinzufügen“ mit Einzellast / Streckenlast / Einzelmoment. Moment mit lila Symbol, Stepper 1 kNm.
- Gelenke: Zeile G1 mit Kurzfassung („Riegel · x = 0,5 m“ bzw. „Feld 2 · a = 1 m“), Stab bzw. Feld als Umschalter, Position als Schieber, Löschen (auch per Wischen, mit Rückgängig).
- Tests: `test_calc_design2.py` um 9 Prüfungen erweitert (Rahmen, Durchlaufträger, Gelenke); Hilfsfunktionen `cc()` (mittig ins Bild, dann tippen) und `oeffne()`.

## size v0.6.2 — Profil-Knöpfe wieder entfernt

Valentin: Die Zeile mit den Profil-Knöpfen (IPE 240 … 360) ist überflüssig, das Profil wird über die Auswahlliste gewählt. `pills()`, die Stile `.k-pills`/`.k-pill` und der Text „Profil wählen“ sind aus `data-k3` entfernt; `test_size_design3.py` prüft jetzt, dass keine Profil-Knöpfe da sind und die Auswahlliste das Profil wählt.

## kragr-Design: Lastzeilen wie im Entwurf — calc v0.9.2

Valentin: „Konfiguration der Lasten sieht nicht so aus wie im Design.“ Jetzt für Einfeldträger und Kragarm umgesetzt (Rahmen und Durchlaufträger behalten die bisherigen Zeilen mit Feldern und Steppern).

- `renderLoads()` baut bei vorhandenem DOM (`typeof MutationObserver==='function'`) die Zeilen mit `k3Rows()`; ohne DOM (Node-Prüfstand) bleibt der alte Weg. Code oben bei `renderLoads` (`K3T`, `k3Sum`, `k3Body`, `k3Refresh`, `k3Set`, `k3Del`), Ereignisse und Wischen im `if(UX_ON)`-Block am Ende. `LOAD_OPEN` wird über `k3Open()` gelesen (entsteht erst später im Skript).
- **Zeile:** Symbol (F oranger Pfeil, q Lastsymbol im Akzent, H/M grau), Name, Kurzfassung in Mono, ▾. Offene Zeile mit 2-px-Rahmen in der Lastfarbe. Klassen `load-item cmp k-row` (compactLoads überspringt sie, `loadSummary()` liefert für sie `k3Sum`).
- **Einzellast:** Kraft F mit Stepper (1 kN, Zahl eintippbar), Position a als Schieber 0 … L (0,25 m) mit Zahl daneben, Winkel α als Schieber −90 … 90° (5°) mit Schnellwahl −45/−30/0/+30/+45, darunter F_v = F·cos α und F_h = F·sin α mit Werten. Die Konvention „α zur Senkrechten“ bleibt (Entwurf: zur Trägerachse, 90° = senkrecht; Werte sind gleichwertig, F_v/F_h stimmen mit den Kontrollwerten überein).
- **Streckenlast:** Last q mit Stepper (0,5 kN/m), Umschalter Gleichlast / Trapezlast (Trapez: q am Anfang und q am Ende, Merker `l.trap` nur in der Oberfläche), Bereich von/bis als Schieber 0 … L, Hinweis „wirkt über a – b m“.
- **H / M_e:** Stepper für H und M_e, Position als Schieber.
- **Ausblenden und Löschen** stehen unten in der aufgeklappten Zeile (Funktion bleibt, Kopfzeile ist frei). **Wischen nach links** (über 90 px) löscht, Hinweis „F1 gelöscht · Rückgängig“ (5 s, `#k-undo`) stellt die Last an alter Stelle wieder her. Am Touchgerät steht „Nach links wischen zum Löschen“ über der Liste.
- Schieber-Höchstwert folgt der Stützweite (`k3Lmax()` in `k2All`).
- Tests: `test_calc_design2.py` um 8 Prüfungen erweitert (Stepper, Schieber, F_v/F_h, Trapezlast, Wischen und Rückgängig).

## kragr-Design, Stufe 3: size — size v0.6.1

Wie in calc nur Oberfläche: `<style data-k3>` im head, `<script data-k3>` am Ende von body (MutationObserver auf `.col-in`, `window.mulyK3()` zum erneuten Anwenden). Felder, IDs und Rechnung unverändert.

- **Stepper − / +** an allen Zahlenfeldern der Eingabe (`.col-in .field > input[type=number]`, über 400 Felder). Schrittweite nach dem Wert, weil size fast überall `step="any"` hat: mit Nachkommastellen 10⁻ⁿ (6.0 → 0,1, 1.25 → 0,01), ganze Zahlen ab 100 → 10, sonst 1; ein echtes `step` gilt vorrangig. Gleiche Container-Abfrage wie calc (unter 135 px ohne Knöpfe). Knöpfe folgen `disabled`.
- ~~**Profil-Knöpfe**~~ (in v0.6.2 wieder entfernt): unter jeder Profilliste (Auswahl mit ≥ 8 Einträgen wie „IPE 300“) fünf Knöpfe mit dem gewählten Profil und seinen Nachbarn derselben Reihe; Tipp wählt das Profil (change-Ereignis), die Knöpfe rücken nach. Die Auswahlliste bleibt sichtbar und voll nutzbar.
- **„Aus calc übernehmen“** als Knopf in den Schnittgrößen-Karten (Titel z045, z084, z454, pc008, z027, pa009): öffnet das Projekt-Fenster beim Abschnitt „Schnittgrößen aus kragr·calc“.
- **Übungsmodus als Schalter** in der Rechenweg-Leiste (`.det-bar .ueb-tog.k-switch`, `role="switch"`, Texte `uebOnH`/`uebOffH` in `I18N` und den Sprachdateien), gleiches Aussehen wie calc.
- Nachweistabelle unter 420 px kompakter (Balken 20 %, kleinere Plakette): vorher bis zu 30 px Querscrollen bei Stahl und Bauphysik.
- `sd-hap` (Satteldachträger): Beschriftung jetzt über `closest('.field')` statt `previousElementSibling` gefunden, weil der Stepper das Feld umschließt.
- Ungenutzter Übersetzungstext „Übungsmodus beenden“ aus den size-Sprachdateien entfernt.
- Tests: neu `test_size_design3.py`.
- Bewusst nicht umgesetzt: Stahlsorte als Knöpfe (Auswahllisten bleiben, Tests und Tastatur bedienen sie), Schnittgrößen als einzeln hinzufügbare Zeilen (die Felder sind in size fest je Nachweis; die Listen mit „+“ gibt es weiter bei Bauteilaufbau, Bodenschichten und Pfählen).

## kragr-Design, Stufe 2: calc — calc v0.9.1

Umbau nur an der Oberfläche (`<style data-k2>` im head, Code `if(UX_ON){ … }` am Ende des Hauptskripts, `k2All()` läuft über einen MutationObserver auf den vier Rechner-Bereichen und nach `applyCalcTranslations`/`showTab`). Eingabefelder, IDs, `loads`, Rechnung und gespeicherte Daten bleiben unverändert. Texte in `K2T` (DE/EN/FR/ES). Wichtig: `k2Tx()` schreibt nur bei Änderung, sonst schaukeln sich `cmpObs` (compactLoads) und `k2Obs` gegenseitig auf.

- **Eine Lasten-Karte** (`.k-loads`) in Einfeldträger, Kragarm und Rahmen: die bisherigen Karten Einzellasten / Streckenlasten / H und M_e (Rahmen: Streckenlasten / Einzel- und H-Lasten) sind zusammengelegt, die Listen (`#beam-point-list` usw.) stehen untereinander. Die alten Hinzufügen-Knöpfe sind unverändert (onclick, data-i18n) als Einträge im Menü „+ Last hinzufügen ▾“. Kopf klappt auf/zu; zu: Kurzfassung „F1 10 kN · q1 5 kN/m“, offen: „2 Lasten“. Durchlaufträger behält seine Karten je Feld.
- **Chips unter der Skizze** (Einfeldträger, Kragarm): je Last ein Chip (F orange, q blau, H/M grau, ausgeschaltete Last durchgestrichen). Tipp öffnet die Last in der Lasten-Karte und springt hin.
- **Stepper − / +** an allen Zahlenfeldern der Eingabe (`.col-in .field > input[type=number]`, nicht in 3-/4-Spalten-Rastern). Schrittweite nach Einheit: ° 5, kN/m 0,5, kN/kNm 1, m 0,5, sonst `step`. min/max werden beachtet, `input`/`change` werden ausgelöst (Live-Rechnung folgt). Eintippen bleibt möglich, auch mit Minus. In Feldern unter 135 px (Container-Abfrage auf `.k-stp`) bleiben die Knöpfe weg.
- **Winkel α:** Vorgaben −45°, −30°, 0°, +30°, +45° unter dem Feld, Hinweis „0° = senkrecht“ (Konvention der App bleibt: α zur Senkrechten, −90 … 90; die 0–180°-Skala aus dem Entwurf wurde bewusst nicht übernommen, damit Speicherstände und Rechenweg gleich bleiben).
- **M/Q/N/w** als Segment-Umschalter (graue Leiste, aktiv weiß).
- **Übungsmodus als Schalter:** `.ueb-tog` mit `role="switch"`, `aria-checked`, Titel „Übungsmodus“, darunter „Aus – vollständige Lösung“ / „An – Zahlen verborgen, …“ (`uebOnH`/`uebOffH`), Schiebeschalter rechts. `uebEnd` wird nicht mehr angezeigt.
- **Ergebnisleiste am Handy** (`#k-bar`, unter 1000 px): Einfeldträger max M · V_A · V_B, Kragarm max M · V_A · M_A, Durchlaufträger max M · max V, Rahmen max M · max V · max N (Werte aus den Ergebnis-Kacheln, nur die Einheit). Ausgeblendet, solange die Ergebnis-Kacheln im Bild sind, im Übungsmodus und in „Gespeichert“. Tipp springt zu den Ergebnissen.
- Tests: neu `test_calc_design2.py`; angepasst `test_calc_uebung.py` (EN-Text des Schalters), `test_design_kragr.py` (Versionsprüfung 0.9.x).
- Offen für später: System-Karte zuklappbar mit Kurzfassung, Schnittgrößenbild direkt in der System-Karte (Entwurf), Wischen zum Löschen, Ziehen der Last in der Skizze.

## kragr-Design, Stufe 1: Farben, Schrift, Kopfzeile, Ergebnisleiste — calc v0.9.0 · size v0.6.0 · ref v0.3.42 · projekt v0.1.12 · rechtliches v0.1.11

Grundlage ist die Design-Übergabe vom 21.10.2026 (`kragr-design-uebergabe.md`, Entwürfe App-Calc-v2 und App-Size). Valentin hat den Plan in vier Stufen bestätigt, ebenso den Sprung auf calc 0.9.0 und size 0.6.0. Die App bleibt DE/EN/FR/ES; „bleibt Englisch“ bezieht sich nur auf die Texte im Entwurf.

- **Schrift:** Figtree (Text) und JetBrains Mono (Zahlen, Formeln, Kurzfassungen), lokal aus `@fontsource-variable` (OFL), kein Google-CDN. Figtree hat keine griechischen Buchstaben: Inter Greek ist in `fonts.css` unter dem Namen `Figtree` mit eigener `unicode-range` eingetragen. DM Sans, DM Mono, Bebas Neue und Inter Latin sind entfernt (alle Seiten, auch SVG-Texte). Lizenzen `LICENSE-Figtree.txt`, `LICENSE-JetBrainsMono.txt`, `LICENSE-Inter.txt`; Rechtsseite (4 Sprachen) angepasst. sw.js `statiq-2026-10-21-5` mit den neuen Dateien.
- **Farben (alle Seiten):** Akzent #2563eb → #5468ad (auch Logo-r, Bericht, Skizzen), Abstufungen #1d4ed8 → #45589a, #dbeafe → #dfe3f2, #eff6ff/#eef3ff → #eceff8, rgba(37,99,235) → rgba(84,104,173). Neutrale Töne: #0a0a0a → #111114, #efeff1/#f1f1f3 → #f1f2f4, #f8f8f9 → #f5f6f8 (Karte), #404040 → #3d3f45, #8a8a8a → #5c5e66 (gedämpft, besserer Kontrast). Das App-Symbol bleibt schwarz auf weiß.
- **`<style data-kragr>`** (identisch in calc und size, letzter Stilblock im head): Design-Tokens `--k-*` (accent, tint, card, ctl, text, text2, muted, line, input, point #e8590c, unsaved #f59e0b, bar #111114, ok/bad), `--accent`/`--text*`/`--card` darauf umgelegt, Eingaberahmen #d5d7dc, Fokusring im Akzent.
- **Kopfzeile calc und size:** Logo · `<nav class="header-links">` calc size ref · `<div class="hdr-tools">` Projekte, Erscheinungsbild, Sprache. Projekte-Knopf 40 px hoch, unter 1000 px nur Symbol 40 × 40 mit orangem Punkt bei „neu/geändert“ (gespeichert: kein Punkt), ab 1000 px mit Text. Modul-Links mit 44 px Trefferfläche, Handy-Kopfzeile 58 px. Die Version ist aus dem Kopf verschwunden (`.version` bleibt versteckt im DOM, Anker für den Theme-Knopf) und steht unten im Projekt-Fenster (`#pp-ver`, „kragr·calc v0.9.0“, gesetzt in `mulyProj.state`).
- **size, Ergebnisleiste am Handy (≤ 860 px):** `#mob-status` ist jetzt die schwarze Leiste aus dem Entwurf (fest unten, 10 px Rand, Radius 16): „max η“ mit Prozent und Status (erfüllt / n nicht erfüllt), „maßgebend“ mit dem Nachweis der größten Ausnutzung, Ausnutzungsbalken (Akzent, rot bei nicht erfüllt). Tippen springt weiterhin zum Ergebnis, ausgeblendet, solange das Ergebnis im Bild ist; im Übungsmodus und im Bericht aus. Neuer Schlüssel `mobGov` (maßgebend / governs / déterminant / determinante).
- Tests: neu `test_design_kragr.py` (Schriften und Farben in allen Dateien, Offline-Speicher, Kopfzeile Handy/Rechner, Punkt, Version im Fenster); angepasst `test_size_plakette.py` (Ergebnisleiste), `test_projekt_menue.py` (Knopf 40 px), `test_marke_kragr.py` (#5468ad), `test_pwa.py` (Figtree geladen), `test_rechtliches.py` (Lizenzen).
- Nächste Stufen: 2 calc (System-Karte mit Skizze, Chips, M/V/N, eine Lasten-Karte mit „+“, Winkel α, Ergebnisleiste max M · A_v · B_v, Übungsschalter), 3 size (Querschnitt-Pills, Schnittgrößen mit „+“ und „Aus calc übernehmen“, je Nachweisgruppe), 4 Desktop zweispaltig, Dunkelmodus, ref/projekt angleichen.

## Indizes wie im Lehrbuch — calc v0.8.35 · size v0.5.52 · ref v0.3.40 · projekt v0.1.10 · rechtliches v0.1.9

- Wunsch Valentin: „f_yd“ ohne Unterstrich, Index klein tiefgestellt.
- `<script data-sub>` in allen sechs Seiten (nach dem Glas-Block): wandelt im angezeigten Text `X_Y` (1–3 Zeichen Basis, Index mit „,“/„;“ z. B. f_ck,cube, f_ctk;0,05) in `X<sub>Y</sub>` um — beim Laden und für alle später erzeugten Inhalte (MutationObserver). Ersetzung in einem `<span>` (sonst zerfällt Text in Flex-Zeilen). Ausgenommen: script, style, Eingaben, `select/option`, SVG, code/pre, `.no-sub`. In `option`, `title`, `aria-label`, `placeholder` wird der Index ohne Unterstrich angehängt (s_d → sd). `window.mulySubFix(el)` für Handaufrufe.
- calc `loadSummary` liest Beschriftungen mit tiefgestelltem Index als „q_a“ (Klon, `sub` → „_“+Text).
- Quelltexte bleiben unverändert (Schlüssel, Tests, Daten); Skizzen in ref behalten `subIdx` (tspan).
- Tests: neu `test_indizes.py` (7, alle size-Modi, calc-Systeme und ref-Themen in DE und EN); `test_size_holz2.py` prüft `<sub>ap</sub>`. sw.js `statiq-2026-10-21-3`.

## Übungsmodus als Lernpfad — calc v0.8.34 · size v0.5.51

- Wunsch Valentin: Reihenfolge und zu benutzende Formeln sollen sichtbar sein, Aufklappen zeigt dann Schritt für Schritt das Vorgehen.
- Noch nicht aufgedeckte Schritte (`.st.ueb-hid`) werden nicht mehr ausgeblendet, sondern „maskiert“: Überschrift und Formeln bleiben, Zahlenwerte werden zu Lücken `<span class="ueb-gap">…</span>` (`uebMaskHTML`, `uebMaskStep`; Original in `st.dataset.orig`). Regeln: in Rechenketten (`.eq-r` ab der zweiten Zeile oder mit Dezimalzahl) alle Zahlen, sonst nur Dezimalzahlen; Indizes (`sub`/`sup`), Bezeichnungen wie F1, ganze Zahlen in Formeln und Zehnerpotenzen (10⁶) bleiben.
- Antippen einer Schrittüberschrift („Schritt zeigen“, `data-rev`) deckt bis zu diesem Schritt auf; „Nächster Schritt“ und „Lösung zeigen“ wie bisher. Prüfen sucht Zwischenwerte im Original (`uebStepText`), also auch in noch verdeckten Schritten.
- Gleicher Block in calc (`cUebShow`) und size (`uebShow`). Hinweistexte angepasst (calc `uebHint`, size per `tt`), neu `uebRevStep` (calc) bzw. „Schritt zeigen“ (size, TTX).
- f_cd und f_yd im Stahlbeton (Balken, Platte) jetzt mit Formel in Buchstaben (α_cc·f_ck/γ_c, f_yk/γ_s). Prüfung über alle size-Modi: 517 maskierte Schritte, 9 ohne erkennbare Formel (meist Info-/Bildschritte: Zugkraftdeckungsbild, Doppelbiegung k_m, Verbindung, Verbund, Pfahl, Wasserdruck) — bei Gelegenheit ergänzen.
- Tests: neu `test_uebung_lernpfad.py` (12); `test_size_uebung.py` prüft „Schritte ohne Zahlenwerte“ statt „ausgeblendet“. sw.js `statiq-2026-10-21-2`.

## Einheitliche Auswahl, Listen mit „+“ — calc v0.8.33 · size v0.5.50

- calc: Systemauswahl `#pick` steht am Rechner (ab 1000 px) wie in size oben in der Eingabespalte (`placePick()`, verschiebt das Element bei Tab-Wechsel und Breitenänderung; leere `.nav.calc-top` dann `.pick-out` ausgeblendet). Abstand oben 6 px wie size, `pick-btn` Innenabstand 14 px. Gleiche Lage, Breite (509 px bei 1440) und Höhe in beiden Apps; Ergebnisspalte beginnt gleich hoch.
- calc: Menügruppe „Meine Projekte › Gespeichert“ entfernt; „Gespeichert“ nur noch über den Knopf oben („Alle Berechnungen und Berichte“). In der Ansicht „Gespeichert“ zeigt die Auswahl „Meine Projekte · Gespeichert“.
- size: Listen mit „+“ (`mlMake`, `mlAdd`, `mlDel`, `mlRefresh`, `initLists`): Schichten als kompakte Zeilen mit Kurzfassung (Nummer, Baustoff/Boden, Dicke), Antippen klappt eine Schicht auf, „+ Schicht hinzufügen“, „×“ entfernt und rückt die folgenden Werte nach. Die Felder (`bl-*1…6`, `gs-*1…4` mit verstecktem `gs-n`, `pf-t/q1…3`) bleiben die Datenquelle; Rechnung und Speicherstände unverändert. Gilt für U-Wert, Tauwasser, Schall (Bauteilaufbau), Setzung (Bodenschichten) und Pfahl (Mantelreibung). Beim Laden einer Position folgt die Liste den Daten (`apply` umhüllt).
- Texte `mlAdd`, `mlDel`, `mlPick` (I18N + lang-Dateien), Hinweis `bpLayHint` angepasst („+“/„×“ statt „Dicke 0 oder —“).
- Tests: neu `test_size_listen.py` (17); `test_calc_ux.py` (Menü ohne Projektgruppe), `test_layout_rahmen.py` (Auswahl gleich breit, Ergebnisspalte gleich hoch), `test_size_bauph_plaus.py` (klappt Schicht 2 auf). sw.js `statiq-2026-10-21-1`.

## Neue Marke kragr — calc v0.8.30 · size v0.5.47 · ref v0.3.37 · projekt v0.1.7 · rechtliches v0.1.6

- Anlass: „Muly“ als Marke in China (Klasse 41) und als Android-App vergeben; „lastr“ als Sport-App vergeben. Valentin hat sich für **kragr** entschieden (von Kragarm). Prüfung TMview (DE/EU, Klassen 9, 41, 42), App-Stores und Domains kragr.de/.eu/.app steht noch aus; die App-Store-Suche nach „kragr“ fand nur eine ähnliche Statik-App („Balkenrechner: Statik“, schwarzes Symbol, grün-weiße Karten) — deshalb bewusst eigener Stil (Rechenblatt).
- Kragarm im Logo schmaler (calc v0.8.36 · size v0.5.53 · ref v0.3.41 · projekt v0.1.11 · rechtliches v0.1.10): Arm 45 statt 52 Einheiten, viewBox `182 12 53 80`, Breite 1,281 ex, Pfeil bei x = 223. sw.js `statiq-2026-10-21-4`.
- Logo-Höhe in ex statt em (calc v0.8.32 · size v0.5.49 · ref v0.3.39 · projekt v0.1.9 · rechtliches v0.1.8): `.logo-r` 1,45 × 1,934 ex — der Kragarm endet auf der Oberkante des g (x-Höhe + Überhang), auch wenn statt Inter eine Ersatzschrift greift (vorher in em: bei Arial zu hoch). sw.js `statiq-2026-10-20-12`.
- Logo flacher (Wunsch Valentin, calc v0.8.31 · size v0.5.48 · ref v0.3.38 · projekt v0.1.8 · rechtliches v0.1.7): Kragarm-r endet auf x-Höhe (Oberkante 0,55 em wie r/a/g), nur der Lastpfeil ragt darüber; Rechtecke ab y = 50 im viewBox, Arm 11 hoch. sw.js `statiq-2026-10-20-11`.
- Schriftzug D: „krag“ in Inter 800 + `svg.logo-r` (blaues Kragarm-r, Last an der Spitze, viewBox `182 12 60 80`, Breite .79em, Höhe 1.053em, Unterkante auf der Grundlinie). Gleich in Kopfzeilen aller Seiten, Startseite (`#headline`) und Fußzeile. CSS-Kommentar „Marke kragr“ ersetzt die alten μ-Regeln.
- App-Symbol (Wunsch Valentin): weißer Grund, schwarzes Kragarm-r mit schwarzem Pfeil. `icons/` neu erzeugt (192, 512 mit runden transparenten Ecken, maskable 512 vollflächig mit Zeichen auf 78 %, Apple 180 vollflächig, Favicon 32 mit grauem Rand). Erzeuger: Skript im Chat (Playwright rendert SVG).
- Texte: alle sichtbaren „Muly“/„muly·“ → „kragr“/„kragr·“ (Seiten, Sprachdateien, Titel, Manifest, Startbildschirm-Name, Fehler-Mail, Impressum). Platzhalter-E-Mail `kontakt@kragr.eu`. Projektdatei-Export `.kragr.json`, Import nimmt weiter `.json`, `.statiq`, `.muly`, `.kragr`.
- Unverändert (interne Namen, damit keine Daten verloren gehen): `localStorage`-Schlüssel `statiq-*`, `muly-theme`, `muly-uebung`, `muly-install-aus`, Funktionsnamen `mulyProj`, `mulyTheme…`, `mulyFehlerHref`, `MULY_LANG`, `MULY_MAIL`.
- Bericht (calc): `REP_BRAND = 'kragr'`, Symbol im Schriftfeld weiß mit schwarzem Rand.
- Test `test_marke_muly.py` → `test_marke_kragr.py` (kein sichtbares „Statiq“ oder „Muly“, Logo, Symbole); `test_pwa`, `test_projekt`, `test_size_import`, `test_calc_fres` angepasst. sw.js `VERSION = 'statiq-2026-10-20-10'`.

## Bericht als Rechenblatt — calc v0.8.29

- Wunsch Valentin: Stil „A · Rechenblatt“ für den PDF-Bericht (Entwürfe `design-richtungen.png`, `bericht-rechenblatt.png`). Arbeitsname der neuen Marke: „kragr“ (Prüfung TMview/Stores/Domains offen). Im Bericht steht die Marke in `REP_BRAND` (zurzeit 'muly'), das Symbol ist schon das Kragarm-„r“ (Variante 3a mit blauem Pfeil).
- `renderReport` neu (Klassen `.rb-*`): Schriftfeld (Logo · Position · Datum · Version), Titel, Abschnitte mit Linie in Großbuchstaben, System (Bild + Kennwerte in DM Mono), Einwirkungen, Rechenweg auf zartem Karo (`.rb-grid`, fette Ergebnisse doppelt unterstrichen), maximale Schnittgrößen doppelt unterstrichen, Auflagertabelle, Schnittgrößenverläufe, Haftungshinweis, Fußzeile.
- Rechenweg wird beim Speichern mitgenommen: `sdf.rw = rwForSave(sys)` (Schritte wie in der App, `rwBeam`/`rwCont`/`rwFrame`). Ältere Speicherungen: Abschnitt entfällt.
- `repMono()` nach dem Zeichnen: Diagramme schwarz-weiß, Flächen mit Schraffur (`pattern rbh…v/h`, Richtung aus der Bounding-Box: Stiele waagerecht), Raster und Hintergrund entfernt.
- `num()` formatiert jetzt mit Dezimalkomma je Sprache (auch Geometrie und Lasten im Bericht); Auflagertabelle ebenso.
- Test neu: `test_bericht_rechenblatt.py` (9); `runtests_report.py` erwartet „x = 1,73 m“. sw.js `VERSION = 'statiq-2026-10-20-9'`.
- Nächste Stufe: size-Bericht (`buildReport`) und Gesamtbericht in projekt im selben Stil.

## Projekt-Menü vereinheitlicht, Ergebnis-Plakette — calc v0.8.28 · size v0.5.46 · ref v0.3.36

- Wunsch Valentin: „Nur vereinheitlichen“ (Ablauf bleibt), dazu: Knopf weniger wuchtig, sichtbar machen, ob gespeichert ist.
- Gemeinsamer Block in calc und size direkt nach `<style data-glass>`: `<style data-proj>` (Knopf, Sprachwahl, Fenster `.proj-panel` mit `.pp-*`) und `<script data-proj>` mit `mulyProj.skeleton()` (Aktuelle Berechnung · Gespeichert · `#pp-extra` · Link `#pp-foot.proj-link`), `mulyProj.state(st, text)` (`none|new|changed|saved` → `#proj-btn[data-st]`, Punkt orange/grün, Titel) und `mulyProj.fmt`. Beide Blöcke müssen in calc und size gleich bleiben.
- Knopf `#proj-btn`: Ordnersymbol + „Meine Projekte“ (`.pb-tx`) + Punkt (`.pb-dot`), einzeilig 30 px; unter 561 px nur Symbol mit Punkt. Kopfzeile in calc, size, ref: Knopf · calc · size · ref · Version · Hell/Dunkel · Sprachwahl (`#lang-sel`; size/ref speichern `statiq-lang` und laden neu). Version unter 561 px ausgeblendet. Kopfzeile überall 58 px.
- size: `initUX` baut das Fenster aus `mulyProj.skeleton()` und hängt Speichern-Knopf, `#pos-msg`, `#pos-list` (Einträge `.pos-item.pp-item`, Knöpfe `.pp-btn`) und `#calc-import` (`.pp-sec`) ein. `projState()` vergleicht `snapshot()` mit der Position gleichen Namens (alle 1,2 s und nach `renderPos`); Meldung „gespeichert“ wird bei Änderung geleert. Neue Texte `ppCur`, `ppList`, `ppNew`, `ppSaved`, `ppChanged` (I18N + lang-Dateien).
- calc: Anpassung im Kopf (`<script data-proj>`, läuft bei DOMContentLoaded, nicht im Hauptskript wegen der Node-Harnesses). Signatur aus Typ, Geometrie, Lagern, Lasten, Steifigkeit, Gelenken; gleiche Signatur gespeichert → grün. `saveCalc`/`saveFrameCalc` sind umhüllt: dieselbe Berechnung wird nicht doppelt abgelegt („✓ Schon gespeichert“). Liste der letzten 6 Berechnungen mit „→ size“ (`size.html#calc=…`) und „Alle Berechnungen und Berichte“ (Ansicht „Gespeichert“). Texte `pp…` in `I18N_UI` (vier Sprachen).
- size Handy: Ergebniszeile `#mob-status` jetzt kleine Plakette unten mittig (`✓ max. 97 %` / `✕ 3 nicht erfüllt`, voller Text als Titel, Texte `mobOkS`, `mobBadS`), blendet aus, solange `#results` im Bild ist (IntersectionObserver).
- ref: Kachelraster `minmax(0,1fr)` (vorher bei 360 px 4 px zu breit).
- Tests neu: `test_projekt_menue.py` (13), `test_size_plakette.py` (8); `test_projekt.py` speichert die „neuere“ calc-Berechnung jetzt mit geänderter Steifigkeit. sw.js `VERSION = 'statiq-2026-10-20-8'`.

## Startseite auf einem Bildschirm, Glasleiste — calc v0.8.27 · size v0.5.45 · ref v0.3.35 · projekt v0.1.6 · rechtliches v0.1.5

- Startseite (`<style data-fit>` am Ende des Kopfs): ab 481 px Fensterhöhe Spaltenlayout über `100dvh`; Logo, Kacheltitel, Abstände und Fußzeile wachsen mit der Höhe (`min(…vw, …dvh, …px)`), kein Scrollen. Unter 481 px Höhe (Handy quer) bleibt das alte Layout mit Scrollen.
- Handy: Kopfzeile niedriger, Logo direkt darunter (Abstand oben ~40–64 px statt ~110 px). Fußzeile: kleines Logo entfällt (großes steht oben), Versionen (`.fm-ver`) nur ab 561 px Breite, Prüfhinweis unter 621 px Höhe ausgeblendet. Hell/Dunkel-Schalter jetzt direkt neben der Sprachwahl (vorher mittig).
- Hinweis „als App“ kompakt, mit × (`#install-x`, `localStorage['muly-install-aus']`, Text `install_x` in vier Sprachen); solange er sichtbar ist, rücken Logo und Kacheln enger (`:has`).
- Glasleiste auf allen sechs Seiten (`<style data-glass>` nach dem Theme-Block, Klasse `glass` am `<header>`): Leiste selbst transparent, `::before` mit `backdrop-filter: blur(14px) saturate(160%)`, Verlauf weiß .82 → .6 und 16 px Auslauf nach unten (Maske) — der Inhalt verschwimmt weich unter der Leiste. Startseite: `glass-flat` (ohne Auslauf, damit das Logo scharf bleibt). size: Ergebniszeile `#mob-status` haftet jetzt genau unter der Kopfzeile (`--hdr-h` per ResizeObserver; vorher bei zweizeiliger Kopfzeile 21 px darunter versteckt), ref ebenso für `#breadcrumb` (zurzeit ausgeblendet). projekt und rechtliches haften jetzt ebenfalls oben, über die ganze Breite. Druck ohne Glasfläche. Im dunklen Modus wirkt die Invertierung mit.
- Test neu: `test_startseite_glas.py` (11 Prüfungen: 9 Bildschirmgrößen × 4 Sprachen × mit/ohne App-Hinweis, Handy quer, Schalterlage, ×, Glas auf allen Seiten, Druck). sw.js `VERSION = 'statiq-2026-10-20-6'`.

## Dunkles Erscheinungsbild — calc v0.8.26 · size v0.5.44 · ref v0.3.34 · projekt v0.1.5 · rechtliches v0.1.4

- Alle sechs Seiten (auch Startseite): Schalter `#theme-btn` (Symbol Halbkreis/Sonne/Mond), Folge Automatisch → Dunkel → Hell. Auswahl in `localStorage['muly-theme']` (`auto|light|dark`), gilt seitenübergreifend; Automatisch folgt `prefers-color-scheme` (auch bei Wechsel zur Laufzeit).
- Umsetzung ohne zweite Farbpalette: `<script data-theme>` direkt nach `<head>` setzt `html.dark` vor dem ersten Zeichnen (kein Aufblitzen). `<style data-theme>`: `html.dark { filter: invert(.92) hue-rotate(180deg) }`, Bilder, Videos und `.no-invert` werden zurückgedreht (size: `#report-view` bleibt papierweiß). Druck: Filter aus, Schalter ausgeblendet.
- Einbau des Knopfs am Seitenende: `mulyThemeButton(anker, 'after'|'before')` — calc hinter `.app-header .version`, size hinter `#ver`, ref hinter `#ref-version`, projekt hinter `#ver`, Startseite vor `#langSwitcher`, rechtliches vor `#lang`. Beschriftung (title/aria-label) DE/EN/FR/ES aus `statiq-lang`.
- Wichtig: zusätzliche Skriptblöcke immer mit Attribut (`<script data-theme>`), weil die Node-Harnesses calc über `/<script>([\s\S]*)<\/script>/` lesen.
- `theme-color` für hell (#ffffff) und dunkel (#141414) in index, calc, projekt.
- Handy: size-Kopfzeile unter 440 px enger (gap 12 px), projekt unter 720 px enger und ohne Versionsnummer (vorher schon 16 px zu breit).
- Test neu: `test_dunkel.py` (14 Prüfungen, auch Handy 390 px). sw.js `VERSION = 'statiq-2026-10-20-5'`.

## Übungsmodus in calc — calc v0.8.25

- Gleicher Schalter wie size (`localStorage['muly-uebung']`): Knopf `.ueb-tog` oben in der rechten Spalte jedes Systems (unter „Ergebnisse werden laufend berechnet“).
- Verdeckt: Kennwerte (`.results-grid`), Schnittgrößenbild (`.diagram-svg-wrap`, Umschalter, Beschriftung; Knopf „Schnittgrößen zeigen“, `body.ueb-dia`) und alle Schritte des Rechenwegs (`#rw-<sys> .st.ueb-hid`, sys = beam/cant/cont/frame).
- Prüfen (`cUebCheck`): zuerst gegen die Kennwerte (Auflagerkräfte, M/Q/N max …) → „Richtig: V_A = 17,5 kN“, dann gegen jede Zahl hinter „=“ im Rechenweg → „Stimmt: Schritt k“. Toleranz 1 % bzw. 0,05, **Vorzeichen frei** (Richtungskonventionen unterscheiden sich).
- Aufdecken: „Nächster Schritt“, „Lösung zeigen“, Zähler. Neue Aufgabe (Eingaben links geändert) → wieder verdeckt.
- Code: Abschnitt „ÜBUNGSMODUS (v0.8.25)“ nach `rwSteps`, Aufruf `cUebApply(sys, card, ok)` am Ende von `rwCard`. Texte als Schlüssel `ueb…` in den vier calc-Wörterbüchern.
- Test neu: `test_calc_uebung.py` (15 Prüfungen). sw.js `VERSION = 'statiq-2026-10-20-4'`.

## Übungsmodus — size v0.5.43

- **Schalter** „Übungsmodus“ in der Leiste „Rechenschritte“ (`.det-bar .ueb-tog`, der alte Knopf heißt jetzt `.det-all`), gemerkt in `localStorage['muly-uebung']`. Gilt für alle Fächer und Modi von size.
- **Verdeckt:** Zusammenfassung, Nachweistabelle, Ergebniszeile, Handy-Statusleiste (CSS `body.uebung`), die Abbildung (Knopf „Abbildung zeigen“, `body.ueb-fig`), in jeder Karte η-Anzeige, Hinweise, Abhilfe und alle Rechenschritte (`.st.ueb-hid`).
- **Je Karte** (`.ueb-box`, nach dem Titel): Eingabe „η oder Zwischenwert“ + „Prüfen“ (nicht bei Info-Karten), „Nächster Schritt“, „Lösung zeigen“, Zähler „Schritt k von n“. Prüfen: Toleranz 1 % bzw. 0,005; Eingabe mit Komma, Punkt oder „%“. Trifft der Wert η → „Richtig … erfüllt/nicht erfüllt“ und η wird sichtbar; trifft er eine Zahl direkt hinter einem „=“ in einem Schritt → „Stimmt: Dieser Wert steht in Schritt k“.
- **Neue Aufgabe:** Ändert sich eine Eingabe links (Schlüssel aus Modus + allen Feldern von `.col-in`), werden die Schritte wieder verdeckt.
- Code: `uebApply(C)` am Ende von `renderOut`, dazu `uebToggle`, `uebCheck`, `uebStep`, `uebShow` (Abschnitt „ÜBUNGSMODUS“ vor „ABHILFE“). Texte EN/FR/ES in `lang/size.*.js`.
- Noch nicht: Übungsmodus für die Beispielrechnungen in ref.
- Test neu: `test_size_uebung.py` (16 Prüfungen); `test_size_ux.py`, `test_size_i18n.py` klicken jetzt `.det-bar .det-all`. sw.js `VERSION = 'statiq-2026-10-20-3'`.

## Ladezeit — size v0.5.42 · ref v0.3.33: Übersetzungen in eigene Dateien

- **Aufbau:** EN/FR/ES von size und ref liegen in `lang/<app>.<sprache>.js` als `window.MULY_LANG = { "i18n": {…}, "ttx": {…} };` (ein Schlüssel je Zeile, gültiges JSON zwischen den äußeren Klammern). In der Seite bleibt nur Deutsch: `const I18N = { "de": … }`, `const TTX = {}`; danach `I18N[LANG] = MULY_LANG.i18n`, `TTX[LANG] = MULY_LANG.ttx`, wenn nicht Deutsch. `TTR` (Regex-Übersetzungen für „Schicht 2“ usw.) bleibt in size.
- **Laden:** ein kleines `<script>` vor dem Hauptskript schreibt per `document.write` `<script src="lang/<app>.<l>.js">`, nur für en/fr/es. Sprachwechsel lädt die Seite neu (wie bisher), Deutsch lädt keine Datei.
- **Größen:** size.html 2,30 → 1,04 MB (gzip 682 → 300 kB), ref.html 2,89 → 0,77 MB (gzip 769 → 238 kB). Sprachdateien gzip 123–180 kB. Gedrosselter Handy-Prozessor (4×): ref DE bis DOMContentLoaded 1214 → ~360 ms.
- sw.js: die sechs Sprachdateien im Offline-Speicher, `VERSION = 'statiq-2026-10-20-2'`.
- **Neue Übersetzungen** gehören jetzt in die Sprachdateien (Schlüssel = deutscher Text, oben einfügen). Die alten Werkzeuge in `statiq-tools/` (fres-i18n, ref-i18n, size-i18n) schreiben noch in die HTML-Dateien und sind damit veraltet.
- Tests angepasst (lesen die Sprachdateien statt der Seite): `test_size_i18n.py`, `test_ref_i18n_code.py`, `test_fres.py`. Neu: `test_sprachdateien.py` (16 Prüfungen: DE lädt nichts, jede Sprache genau ihre Datei, Größenlimits, sw.js).

## Vertrauen und Seriosität — calc v0.8.24 · size v0.5.41 · ref v0.3.32 · rechtliches v0.1.3

Erster Block aus Valentins Optimierungsliste (Reihenfolge: 1 Vertrauen, 4 Handy-Eingabe, 2 Ladezeit, dann Dunkelmodus, Übungsmodus).
- **Fehler melden:** in calc (alle vier Fußnoten), size (Karte „Umfang und Grundlagen“) und ref (Fußnote jedes Themas) ein dezenter Link `.fehler-link`. `mulyFehlerHref(app, ver, extra)` (am Ende des letzten Skripts von calc/size/ref — kein eigener `<script>`-Block, sonst bricht der Node-Harness, der calc per Regex vom ersten `<script>` bis zum letzten `</script>` liest) baut eine mailto-Adresse mit Seite, Modul, Version, Sprache; size hängt `fixMode()` und `LAST.I` an (gekürzt auf 1400 Zeichen), ref den Hash des Themas. **`MULY_MAIL = 'kontakt@muly.eu'` ist ein Platzhalter**, bis Valentin die Adresse anlegt (in allen drei Dateien gleich).
- **Startseite:** Fußzeile mit aktuellen Versionen (stand noch auf calc 0.8.22 / ref 0.3.28 / size 0.5.36 / projekt 0.1.3) und neuer Zeile `#footer-check` „Jeder Rechenweg wird gegen unabhängige Nachrechnungen geprüft — derzeit über 1.500 automatische Prüfungen“ (DE/EN/FR/ES, Schlüssel `check`).
- **Impressum (rechtliches.html):** Name Valentin Maras eingetragen; Hosting GitHub, Inc. (GitHub Pages) mit Hinweis auf mögliche Übermittlung in die USA (4 Sprachen). Offen und markiert: Anschrift, E-Mail `[kontakt@muly.eu]`, USt-IdNr. `ph()` markiert nur noch Werte in eckigen Klammern.
- **Normstand:** Umfang-Karten ohne Norm ergänzt — Platte zweiachsig (DIN EN 1992-1-1 mit NA), Holz Durchbruch (DIN EN 1995-1-1 mit NA), Spundwand (DIN 1054, DIN 4085), Ausfachung (DIN EN 1996-3 mit NA, Anhang NA.C). Wasserbau-Modi nennen Verfahren (Darcy-Weisbach, Manning-Strickler …) und bleiben so.
- **Handy-Eingabe geprüft, bewusst nicht geändert:** `inputmode="decimal"` hätte auf dem iPhone keine Minustaste — viele Felder brauchen negative Werte (θ_e, Momente, N). `type="number"` bleibt. Dezimalkomma in Safari auf einem echten iPhone prüfen (Prüfliste).
- Test neu: `test_vertrauen.py` (9 Prüfungen). sw.js `VERSION = 'statiq-2026-10-20-1'`.

## size v0.5.40 · ref v0.3.31 — Baustoffe in Gruppen, 37 neue Einträge, Luftschichten

- **`BP_MAT` (gleich in size und ref) ab Index 28 erweitert** — nur angehängt, alte Indizes und Speicherstände bleiben: Leichtputz, Lehmputz, Wärmedämmputz, Calciumsulfat- und Gussasphaltestrich, gefügedichter Leichtbeton, Hochlochziegel mit Dämmstofffüllung, Leichtbeton-Hohlblock, Klinker, Sandstein, Granit, MW 040, Schaumglas, Phenolharz, VIP, Kork, Hanf/Flachs, BSH, BSP, Laubholz, Spanplatte, MDF, Sperrholz, Gipsfaser, Faserzement, Unterdeckbahn, Alu-Dampfsperre, Kunststoff-Dachabdichtung, Fliesen, Parkett, Teppich, Linoleum, Aluminiumblech, Kies; Index 62–64 Luftschichten (ruhend / schwach / stark belüftet, λ = 0 als Kennung). Werte: Anhaltswerte DIN 4108-4 / DIN EN ISO 10456 bzw. Herstellerwerte → Prüfliste.
- **`BP_GRP`**: 8 Gruppen (Putze und Estriche, Beton, Mauerwerk und Naturstein, Dämmstoffe, Holz und Plattenwerkstoffe, Bahnen und Folien, Beläge und Bekleidungen, Luftschichten). size: `<optgroup data-i18n-label="bgN">`, Übersetzer setzt `el.label`; neue Namen als Schlüssel `bm28`–`bm64` in den vier Wörterbüchern. ref: `bpSel()` baut die Gruppen, Namen über TTX.
- **Luftschichten (DIN EN ISO 6946)**: `bpLuftR(dmm, dir)` Tab. 8 (auf/hor/ab, linear, ab 300 mm gedeckelt); `bpMitLuft(L, art)` liefert gleichwertige Schichten (λ = d/R) und `W`: ruhend R aus Tab. 8; schwach belüftet R_T = ½·R_T,u + ½·R_T,v (A_v ≈ 1000 mm²/m) und gleichwertiges R der Luftschicht; stark belüftet: Luftschicht und alles außerhalb entfällt, R_se = R_si. Richtung: dach → auf, boden → ab, sonst horizontal.
- **Glaser**: `glaser(L, rse=GL.Rse)`; bei stark belüfteter Luftschicht Schichten außerhalb weg und R_se = 0,08 (DIN 4108-3, hinterlüftet). Randbedingungszeile in size mit Platzhalter für R_se, in ref eigene Hinweiszeile.
- size: λ-Feld der Luftschicht gesperrt (Platzhalter „R nach Tabelle“), `bpDStd` mit Dicken für die neuen Baustoffe (Luft 4 cm, Klinker 11,5 cm, Bahnen 0,04–0,15 cm …), Farben für Luft und neue Dämmstoffe. Schall: Luftschicht trennt die Schalen, angesetzt bleibt die schwerere.
- Test neu: `test_size_luftschicht.py` (12 Prüfungen, Sollwerte unabhängig in Python).
- sw.js `VERSION = 'statiq-2026-10-19-2'`.

## size v0.5.39 · ref v0.3.30 — Bauphysik auf Plausibilität geprüft

Anlass: Valentins Kommentare — ρ ändert im U-Wert nichts; Rohdichte steht doppelt (im Namen und in der Spalte ρ), ebenso beim Tauwasser.
- **Spalten je Modus** (`#bp-lay-card.bpm-<modus>`, Eingaben mit `data-c="d|l|u|r"`): U-Wert d, λ, ρ · Tauwasser d, λ, μ · Schall d, ρ. Hinweiszeile `#bp-lay-mode` sagt, was zählt.
- **ρ wirkt im U-Wert:** Mindestwärmeschutz mit m′ = Σρ·d; m′ < 100 kg/m² → leichtes Bauteil, R_min = max(Tab. 3; 1,75) nach DIN 4108-2, 5.1.2.2. Karte `bumin` trägt `Rmin`, `mF`. Gleiche Regel im ref-Rechner U-Wert und in der Legende der Anforderungstabelle.
- **Baustoffnamen in size ohne Rohdichte/λ/Dicke:** Optionen z211–z217, z227–z229 neu (DE/EN/FR/ES), z. B. „Kalksandstein“, „PE-Folie“. `BP_MAT` bleibt unverändert (gleich mit ref, Test). KS 2,0 (Index 6) ist `hidden`, alte Speicherstände laden weiter. Schicht hat jetzt `label` (übersetzter Optionstext) für Rechenweg und Bericht; `name` bleibt deutsch für Farben/Logik.
- **Folien:** `bpDStd()` setzt beim Wählen übliche Dicken (Folie/Dampfbremse 0,02 cm, Bitumenbahn 0,4, GK 1,25, Putz/OSB 1,5, Estrich 5, sonst 10). Vorher 10 cm → PE-Folie s_d = 50 000 m. Dicken < 1 cm im Rechenweg mit vier Stellen (`bpDm`).
- **Schall: Massegesetz nur für die massive Schale** (`bpSchale`: zusammenhängende Schichten mit ρ ≥ 300 kg/m³ um die schwerste). Dämmung und Putz auf der Dämmung (WDVS) zählen nicht, Hinweis „Nicht angesetzt …“ mit Verweis auf ΔR_w nach DIN 4109-34. Standardwand: m′ 355,8 → 333,0 kg/m². Trittschall nutzt dieselbe Masse.
- „(DIN 4109-32, einschalig massiv)“ jetzt übersetzt.
- **ref-Fehler gefunden:** U-Wert- und Glaser-Rechner zeigten in EN/FR/ES „Bitte Schicht eingeben“, weil die Vorgaben mit `tt(name)` kamen und `bpMatIdx` nur den deutschen Namen suchte → `bpMatIdx` sucht jetzt beide. Alle 132 Themen in 4 Sprachen ohne leere Rechner. „EPS WLS 032 (grau)“ in ref übersetzt.
- Ohne Befund geprüft: U-Wert (R_si/R_se, GEG-Referenz- und Bestandswerte, f_Rsi mit R_si = 0,25), Glaser-Randbedingungen, Massegesetz und Flankenformeln, Trittschall (L_n,eq, ΔL_w, K), Gebäudeklassen, Sonneneintrag (S1 Tab. 8, S2 = 0,060 − 0,231·f_WG).
- Legende der ref-Anforderungstabelle ohne `<sub>` (Textknoten-Übersetzung trFig findet sonst keinen Schlüssel).
- Test neu: `test_size_bauph_plaus.py` (16 Prüfungen).
- sw.js `VERSION = 'statiq-2026-10-19-1'`.

## size v0.5.38 — Stahlträger: eigener Querkraftnachweis und Schubbeulen

Anlass: Valentin hat den Schubnachweis bei Stahl › Träger/Stütze vermisst. Bisher steckte V_Ed/V_pl,Rd nur im η der Querschnittskarte, Schubbeulen wurde nur angekündigt, und die Grenze rechnete mit 72·ε (η = 1,0) — das war zu großzügig, richtig ist 72·ε/η mit η = 1,2.
- `nachweiseStahl`: neue Karte `id:'qv'` („Querkraft“) direkt nach `qs`. Inhalt: Schubfläche A_v,z (η = 1,0 in der Fläche, sichere Seite), V_pl,z,Rd (6.2.6), Nachweis V_Ed ≤ V_pl,z,Rd, Schlankheitsgrenze h_w/t_w ≤ 72·ε/η mit η = 1,2 für S235–S460 (sonst 1,0).
- Bei Überschreitung: Schubbeulen nach EN 1993-1-5, 5.2/5.3 mit Steifen nur an den Auflagern (k_τ = 5,34 → λ̄_w = h_w/(86,4·t_w·ε)), verformbarer Endpfosten (Tab. 5.1: χ_w = η bzw. 0,83/λ̄_w), V_bw,Rd mit γ_M1 = 1,1, Gurtanteil V_bf,Rd nicht angesetzt, V_b,Rd ≤ η·f_y·h_w·t_w/(√3·γ_M1). Interaktion M–V nach 7.1 bei η̄_3 > 0,5 und η̄_1 ≥ M_f,Rd/M_pl,Rd; M_f,Rd mit Abminderung für N.
- Hinweis im Rechenweg: V und M werden im selben Schnitt angesetzt (beide Größtwerte = sichere Seite).
- Querschnittskarte `qs`: η ohne Querkraft; die Abminderung von M_Rd für V > 0,5·V_pl,Rd bleibt dort. Alte Schubbeulen-Zeile entfernt.
- Ergebnisse der Karte zusätzlich als `C[].qv` (V, Vpl, hwt, lim, etaS, beul, lw, chi, Vbw, Vb, mv) für Tests.
- Abhilfe: `FIX_WHY['stahl:qv']`. „Nicht enthalten“: jetzt „Schubbeulen mit Zwischensteifen und Mitwirkung der Gurte“ statt „Plattenbeulen bei Schub“. Alle neuen Texte EN/FR/ES.
- Vier alte Übersetzungsschlüssel der früheren Schubbeulen-Zeile entfernt (test_size_i18n verlangt, dass jeder Schlüssel im Code vorkommt).
- Test neu: `test_size_schub.py` (19 Prüfungen, Sollwerte unabhängig in Python: IPE 300 S235, IPE 600 S460 mit und ohne Interaktion, mit N, IPE 600 S355 knapp unter der Grenze, Abhilfe, Umfang, EN/FR/ES).

## Neuer Markenname Muly — calc v0.8.23 · size v0.5.37 · ref v0.3.29 · projekt v0.1.4 · rechtliches v0.1.2

Valentin hat sich für den Namen **Muly** entschieden (DPMA-Prüfung ohne Treffer). Logo: Schriftzug „muly“ mit blauem μ als Exponent (Entwurf E2). App-Symbol: blaues Quadrat mit weißem „μ.ly“ (Entwurf D).
- **Sichtbar umbenannt:** Seitentitel, Startbildschirm-Name (`apple-mobile-web-app-title`), Manifest (`name`, `short_name`), Kopfzeilen-Logo aller Seiten (`muly<span>μ</span>`), großer Schriftzug der Startseite (`muly<span class="iq">μ</span>`), Modulnamen `muly·calc`, `muly·size`, `muly·ref`, Fußnoten und Berichtsköpfe (calc, size, ref, projekt), Installationshinweis, alle Texte in rechtliches.html (DE/EN/FR/ES), Übersetzungsschlüssel in ref/size mit umbenannt.
- **Logo-CSS:** je Seite ein `<style>` direkt vor `</head>`: `.logo span` 0,58 em, `vertical-align: .85em`; `.headline .iq` 0,44 em, `vertical-align: 1.05em` (wie Entwurf E2), `line-height: 0`, damit die Zeilenhöhe gleich bleibt.
- **App-Symbole neu** (`icons/`): 192 und 512 mit runden Ecken (transparent), maskable 512 und Apple 180 vollflächig blau (Schrift im sicheren Bereich), Favicon 32. Erzeugt mit Inter 800, Text „μ.ly“ in Weiß auf #2563eb.
- **Absichtlich unverändert**, damit nichts verloren geht: alle `localStorage`-Schlüssel (`statiq-lang`, `statiq-size-positionen`, `statiq-projekt` …), das Feld `statiq:'projekt'` in Projektdateien, der Präfix `statiq-` der Service-Worker-Speicher (alte werden beim Update gelöscht), Konstante `STATIQ_VERSION`, Ordner `statiq-tests/`, `statiq-tools/`, diese Datei. Projektdateien werden jetzt als `*.muly.json` gespeichert, alte `*.statiq.json` lassen sich weiter laden.
- Die Adresse `valentinmaras.github.io/statiq` in der calc-Berichtsfußzeile bleibt, bis das GitHub-Repository umbenannt ist.
- calc: Versionsanzeige im Kopf (`<span class="version">`) zeigte noch v0.8.22 → korrigiert; der neue Test prüft, dass sie zu `STATIQ_VERSION` passt.
- sw.js `VERSION = 'statiq-2026-10-18-2'`.
- Logo: Abstand des μ-Exponenten vergrößert (Rückmeldung Valentin): `.headline .iq` margin-left .16em, `.logo span` margin-left .12em.
- Startseite: Schriftzug „muly“ war zu eng (Rückmeldung Valentin) → `.headline` letter-spacing −0,055 em → −0,03 em.
- Tests: neu `test_marke_muly.py` (24 Prüfungen: kein sichtbares „Statiq“ in 6 Seiten × 4 Sprachen, Logo mit hochgestelltem μ, Manifest, Symbole, alte Schlüssel und Projektdateien). Angepasst: `test_pwa.py`, `test_projekt.py`, `test_size_import.py`, `test_calc_fres.py`, `test_rechtliches.py`. Stand 1473/1473 grün.

## Skizzen-Durchsicht — calc v0.8.22 · size v0.5.36 · ref v0.3.28

Alle Skizzen (ref 107, size 64 Modi, calc 4 Systeme mit Schnittgrößenlinien) als Bild gerendert und in zwei Runden geprüft.
- **Fachlich korrigiert:** ref Euler Fall 3 (Knickfigur war gespiegelt; oben jetzt seitliches Rolllager bzw. Parallelführung), ref Biegung (ε_cu2 statt ε_c2, F_cd zeigt in Druckrichtung), size Doppelbiegung (q_z/q_y in die gedrehten Achsen), Zugstab (Nettoquerschnitt an der lastnahen Lochreihe), Kellerwand (Druckbogen wölbt sich zur Erdseite), Böschung (z lotrecht wie in τ = γ·z·sinβ·cosβ), Wasserdruck (Gegendruck aus γ_w·(h_u − (L−a)·sin α)), Stirnplatte (h_r sichtbar, Momentenpaar), Schwimmen/Ponton (F_G und F_A auf der Wirkungslinie), Torsion (h in cm), Verbindung Holz (Schnitt in Kraftrichtung mit a₁).
- **Beschriftung:** Indizes werden in Skizzen automatisch tiefgestellt (`subIdx` in ref `T()`, `svgSub` in size `svgT()`); Einheiten an Maßen; Sohldruck beide Randwerte; Legenden und Bezeichnungen vereinheitlicht (G_k, Q_k,N …); Trigonometrie jetzt a gegenüber α (sin α = a/c) wie bei Pythagoras.
- **Layout:** `sv()` in ref hat 6 px Rand oben und unten; viele Überlappungen verschoben; calc Einfeld- und Durchlaufträger zeigen die Längen wieder vollständig (viewBox 128 bzw. 104).
- **calc Schnittgrößen:** Momente am Balken mit baustatischem Vorzeichen (unten gezogen positiv, `beamTxt`), alle inneren Extremwerte beschriftet (Feldmomente beim Durchlaufträger), Einheit „M [kNm]“ in der Ecke; Theorie-Fenster erklärt ā und b̄.
- Neuer Test `test_skizzen_klarheit.py`: keine Beschriftung ragt aus einer Skizze (alle ref-Themen, alle size-Modi, calc), dazu Stichproben der fachlichen Korrekturen.

## PWA — calc v0.8.21 · size v0.5.35 · ref v0.3.27 · projekt v0.1.3 · rechtliches v0.1.1

- **Installierbar:** `manifest.json` (Name „Statiq“, start_url `./index.html`, standalone, weiß), Symbole in `icons/` (Monogramm „st.“ in Inter 800, Punkt blau; erzeugt aus HTML mit Playwright). Alle sechs Seiten binden Manifest, Favicon, Apple-Symbol und Apple-Meta-Tags ein.
- **Offline:** `sw.js` legt beim ersten Besuch alle Seiten, Schriften, Symbole und das Manifest ab. HTML: zuerst Netz (Updates kommen sofort), offline aus dem Speicher; Schriften/Symbole: zuerst Speicher. **Bei geänderten Schriften oder Symbolen `VERSION` in sw.js hochzählen**; neue Dateien in `FILES` eintragen. Registrierung nur über http/https (nicht bei file://), in calc im Hauptskript (Node-Harness).
- **Startseite:** Karte „Statiq als App“ unter den Modulen: in Chrome/Edge/Android mit Knopf „Installieren“ (beforeinstallprompt), auf iPhone/iPad mit Anleitung „Teilen → Zum Home-Bildschirm“, als installierte App verborgen. DE/EN/FR/ES (`install_t/_s/_ios/_b`).
- **rechtliches.html:** Abschnitt „Offline-Nutzung und Installation“ in der Datenschutzerklärung.
- **Hosting:** Service Worker brauchen HTTPS. Hochladen: alle HTML-Dateien, `manifest.json`, `sw.js`, `fonts/`, `icons/`.
- Test: `test_pwa.py` (lokaler Server, Installierbarkeit über Chrome-CDP, offline alle Seiten, calc/size rechnen offline, Installationskarte Chrome und iPhone).

## calc v0.8.20 · size v0.5.34 · ref v0.3.26 — gleicher Rahmen, keine Pfadleiste

- size übernimmt den Rahmen von calc: ab 1000 px `max-width:1180px`, Innenabstand `6px 20px 20px`, Spalten `minmax(0,1fr) minmax(0,1.2fr)`, Abstand 20 px; am Handy Seitenrand 20 px. Kopfzeile in beiden `min-height:58px`. Die Auswahl beginnt in beiden bei 64 px, Eingabe- und Ergebnisspalte liegen pixelgleich.
- ref: Pfadleiste `#breadcrumb` ausgeblendet (Startseite und Themen); zurück zur Startseite über das Logo, am Handy über „☰ Alle Themen“.
- Tests: `test_layout_rahmen.py` neu (1100/1440/1920 px), `test_ref.py` angepasst.

## ref v0.3.25 — Startseite ohne Titel

- Titel „Nachschlagewerk“ und Untertitel (`refTitle`, `refSub`) auf der Startseite entfernt; das Suchfeld (`.home-search`) steht direkt unter dem Pfad. Themenseiten behalten ihren Titel.
- Tests: test_ref.py (Startseite über Suche/Kacheln erkannt), test_fres.py (Startseite über das übersetzte Suchfeld).

## size v0.5.33 — Kopf entfernt

- Kein Seitentitel mehr (`.page-head` ausgeblendet; `#page-title`/`#page-sub` bleiben im DOM, weil `renderOut()` die Beschreibung für die Karte „Umfang und Grundlagen“ daraus liest). Oben steht direkt die Auswahl (`#pick`).
- Kein Sprachhinweis mehr in EN/FR/ES (`showLangNotice()` kehrt sofort zurück).
- Tests: test_size_i18n, test_fres, test_size_paketA/B/C (Titel per textContent), test_rechtliches erweitert.

## size v0.5.32 — Beschreibung ans Seitenende

- Die Beschreibung unter dem Seitentitel (`.page-sub`, z. B. „Bemessung nach DIN EN 1993-1-1 …“) ist oben ausgeblendet und steht jetzt in der letzten Karte unter den Rechenschritten: „Umfang und Grundlagen“ (I18N `scopeT`) mit Beschreibung und calc-Hinweis, darunter „Nicht enthalten“. Erzeugt in `renderOut()` aus `#page-sub` und `tx('z001')`.
- Test in `test_rechtliches.py` (DE/EN).

## ref v0.3.24 · size v0.5.31 · calc v0.8.19 · projekt v0.1.2 · rechtliches v0.1.0 — Veröffentlichung vorbereitet

- **Schriften lokal:** kein Google-Fonts-Link mehr; `fonts/fonts.css` mit woff2 (Inter und DM Sans variabel, latin/latin-ext, Inter zusätzlich greek), OFL-Lizenztexte daneben. Hintergrund: Abmahnungen wegen Google Fonts (LG München I, 2022).
- **rechtliches.html (neu):** Impressum nach § 5 DDG und § 18 MStV mit Platzhaltern (`PH` oben im Skript: Name, Anschrift, E-Mail, USt-IdNr., Hosting-Anbieter), Haftungsausschluss, Normen und Quellen (keine Normtexte, Auszüge, DIN-Marke), Urheberrecht, Datenschutz (localStorage, Server-Logs, Rechte), Lizenzen. Sprache aus `statiq-lang`, Umschalter oben.
- **Fußleiste auf allen Seiten:** Haftungshinweis + Link „Impressum · Datenschutz · Hinweise“; folgt `<html lang>` per MutationObserver, im Druck ausgeblendet; `statiqDisclaimer()` liefert den Satz für Berichte (calc, size, projekt hängen ihn an). In calc steht der Code im Hauptskript (Node-Harness liest `<script>…</script>` gierig).
- **Normtabellen in ref entschärft:** EN 338 nur C16/C18/C24/C27/C30, EN 14080 nur GL24h/28h/30h/32h und GL24c/28c (Daten vollständig für die Rechner); Nutzlasten Tab. 6.1DE als Auszug (14 Kategorien); Sohlwiderstand DIN 1054 ohne Zwischenstufe 1,5 m. Elf weitere Normtabellen tragen den Hinweis „Eigene, gekürzte Darstellung nach der genannten Norm; maßgebend ist der Normtext.“
- Tests: `test_rechtliches.py` neu; `test_ref.py` an die Auszüge angepasst.

## ref v0.3.23 · size v0.5.30 · calc v0.8.18 — Prüfliste gegen frei zugängliche Quellen abgeglichen

Rund 90 Norm-/NA-Werte gegen Skripte, NCCI, Herstellerunterlagen, Fachaufsätze und Gesetzestext gehalten (Ergebnistabelle mit Quellen in der Prüfliste, Abschnitt „Quellenabgleich“). Korrigiert:
- **Stahl:** C₁/C₂ in ref auf NCCI SN003a (Gleichlast 1,13/0,45, Einzellast 1,35/0,63, linear als Tabelle `C1_LIN` wie in size; alte ENV-Formel 1,88 − 1,40ψ + 0,52ψ² war unsicher). β_w nach NA: S420 0,88, S460 0,85 (ref und size). S420-Legende: N/NL hat f_u = 520 bei 40–80 mm. Stirnplatte: Hinweis, dass 4m + 1,25e die untere Grenze von α·m ist. Kehlnaht √t_max − 0,5 als NCI des NA benannt.
- **Holz:** Kippen BSH mit E_0,05·G_0,05 × 1,4 (NA); size rechnet BSH jetzt mit der allgemeinen Formel (`itRect`, Funktionsdeklaration). KLED Kat. D = mittel (ref `QART.nD`). Durchbruch: Grenzen für **unverstärkte** Durchbrüche (h_d ≤ 0,15h, h_ro/h_ru ≥ 0,35h, a ≤ 0,4h), rund l_t,90 = 0,353h_d + 0,5h, Vorgabe h = 600 / h_d = 90 / h_ro = 255 / a = 200. Schwingung: Steifigkeitskriterium mit 2 kN Prüflast. k_shape nach A2 = min(1 + 0,05h/b; 1,3).
- **Beton:** Hinweis zur Fußnote Tab. 8.3DE (α₆ = 1,0 bei Stoßabstand ≥ 8Ø und Randabstand ≥ 4Ø). Betondeckung war richtig.
- **Grundbau:** HYD γ_G,stb = 0,95 (ref und size), ref-Tabelle A 2.1 um UPL/HYD ergänzt. Pfahl γ_t = 1,40 in allen BS, Einwirkungen jetzt nach BS (`PF_GQ`).
- **Wasserbau:** Abflussbeiwerte C_s nach DIN 1986-100:2016 Tab. 9, Vorgaben 1,0 / 0,9 / 0,2.
- **Mauerwerk:** Φ₁ = (1,6 − l_f/6)·a/t ≤ 0,9·a/t, Dachdecke 0,333·a/t (zweiachsig 0,4·a/t), ref und size. Ausfachung nach Tab. NA.C.1 (0–8 / 8–20 m, Zeile 150 mm, 115 mm nur bis 8 m, SFK ≥ 12 → 115/150 × 4/3, Auswahl `af-sfk` statt `af-halt`, keine Halbregel für dreiseitig). Ziegel-Schwinden 0. Hinweis 115-mm-Außenwand q_k ≤ 3 kN/m².
- **Lasten:** Schneeverwehung μ_w ≤ 4,0, NA begrenzt μ₂ = μ_s + μ_w auf 0,8 … 2,4. Wind Flachdach Bereich I +0,2/−0,6. Schneeüberhang k = 0,4 (NA).
- **Bauphysik:** Glaser-Verdunstung nach DIN 4108-3:2018 (p_i = p_e = 1200 Pa, 1700 Pa in der Tauwasserebene, Wand), δ₀ = 2·10⁻¹⁰ → `GL.Z` = 1,39·10⁶. Mindestwärmeschutz Wand zu unbeheiztem Raum 1,20. K_ij nach DIN 4109-2:2018 (K₁₂ = 5,7 + 15,4M² bzw. 4,7 + 5,7M², K₁₃ abschnittsweise). μ OSB 50, Gipskarton 10. F_C (2-fach, g > 0,40): innen weiß 0,70, Markise parallel 0,25, allgemein 0,50.
- **Offen:** f_k nach NA-Tafeln statt EN-Formel (Abweichung bis ±15 %); α aus Bild 6.11 für die Stirnplatte; S₄ (Dachfenster) im sommerlichen Wärmeschutz; Glaser-Verdunstung für Dächer (2000 Pa).
- **calc/size/Startseite:** Fehlt `projekt.html` auf dem Server, zeigt ein Klick auf „Meine Projekte“ einen Hinweis statt 404 (HEAD-Abfrage, nur http/https).
- **Werkzeug:** `retext(path, old, new, en, fr, es)` tauscht einen deutschen Text samt Schlüssel in TTX/FRES; Achtung, `old` darf nicht Teil von `new` sein. Kein `<`/`>` in übersetzten Formeltexten (innerHTML liefert `&gt;`).
- Tests: `test_pruefliste.py` (36) und `test_projekt_link.py` (8) neu; angepasst: test_ref_stahl, test_ref_holz, test_ref_grundbau, test_ref_lasten, test_ref_bauphysik, test_size_bauphysik, test_size_ext, test_size_mauerwerk, test_ref_mauerwerk, test_size_paketA/B/C.

## projekt v0.1.1 · calc v0.8.17 · size v0.5.29 — einheitlich „Meine Projekte“
- Überall „Meine Projekte“ (EN My projects, FR Mes projets, ES Mis proyectos): Startseite-Kachel, Navigation und Seitentitel von `projekt.html`, calc (Menügruppe `UXT.project`, Link in „Gespeichert“), size (Knopf `projBtn` oben, Link `projLink`). FR/ES für size in `fres-i18n/extra_ui.json`.
- Der Projektname auf der Seite („Mein Projekt“) bleibt Singular — er bezeichnet das einzelne Projekt.

## projekt v0.1.0 (neu) · calc v0.8.16 · size v0.5.28 — Positionsliste (Speichern, Variante C)
- Neue Seite `projekt.html`: Projektname, Positionen (Nr., Bezeichnung, Status, Vorschau des calc-Systems) mit ihren Einträgen aus calc (`statiq_sdf_*`) und size (`statiq-size-positionen`), dazu „Ohne Position“. Daten in `statiq-projekt` = { name, pos:[{id,nr,title}], asg:{'c:Schlüssel'|'s:Name': posId} }.
- Zuordnen je Eintrag über eine Auswahl (bestehende Position, „Neue Position“, „Aus Position lösen“). size-Einträge mit calc-Quelle folgen automatisch der Position dieser calc-Berechnung, solange sie nicht eigens zugeordnet sind.
- „Veraltet“: Liegt in der Position eine neuere calc-Berechnung als die Quelle des Nachweises, zeigt der Nachweis „calc geändert — neu rechnen“; ältere calc-Stände sind als „älterer Stand“ ausgegraut. „Neu rechnen“ öffnet `size.html#pos=Name&calc=Schlüssel(&part=…)`: Position laden, aus calc übernehmen, unter demselben Namen speichern.
- Gesamtbericht (Drucken/PDF): Deckblatt, Positionsübersicht, je Position das aktuelle calc-System (Skizze, Größtwerte, Auflagerkräfte) und die gespeicherten size-Berichte.
- Projekt als Datei sichern (`*.statiq.json`: Projekt, calc-Einträge, size-Positionen, Berichte) und wieder laden (fremde Dateien werden abgelehnt).
- size: Position speichert jetzt `src` (calc-Quelle, nur bei gleicher Nachweisart, `curTyp()`), `eta` (größte Ausnutzung), `label`, und den Bericht unter `statiq-size-bericht:Name`; `savePos` rechnet vorher neu. Adresse `#pos=…` öffnet eine Position. Link „Projektübersicht“ im Projekt-Menü.
- calc: Adresse `#report=Schlüssel` öffnet den Bericht; in „Gespeichert“ ersetzt ein Link zur Projektübersicht den Filter „size“ (blieb immer leer).
- Startseite: Kachel „Meine Projekte“ (EN My projects, FR Mes projets, ES Mis proyectos; vorher „Gespeichert“) → `projekt.html`, zählt Positionen und Einträge.
- Sprachen DE/EN/FR/ES (eigenes Wörterbuch `T` in projekt.html; FR/ES-Schlüssel für size in `fres-i18n/extra_ui.json`).

## size v0.5.27 — Momentenverlauf (C₁, ψ) beim Import aus calc
- `ciMomentVerlauf(D, beamMv)` leitet den Momentenverlauf für Stahlträger und Holz Träger/Stütze aus der Momentenlinie von calc ab. Abschnitt = Feld mit dem betragsgrößten Moment (bei einem Stützmoment das längere Nachbarfeld); L und L<sub>LT</sub> = Länge dieses Abschnitts.
- Regeln: ohne Querlast im Abschnitt → linear, ψ = M<sub>klein</sub>/M<sub>groß</sub> (exakt); Querlast ohne Endmomente → Gleichlast bzw. Einzellast (wie bisher aus den Lasten); Querlast mit Endmomenten (Durchlaufträger, Rahmenriegel) → konstantes Moment, C₁ = 1 als untere Grenze (sichere Seite); Kragarm → konstant (C₁ für gabelgelagerte Träger gilt nicht). Holz kennt „linear“ nicht → konstant.
- Hinweis im Import nennt Verlauf, Begründung und Abschnitt; die Seitenansicht markiert den Abschnitt („Abschnitt für den Nachweis“). Der alte Hinweis „für Stahl und Holz als Gleichlast angesetzt“ entfällt dort (`ciNoteDrop`).
- Folge: Durchlaufträger und Rahmenriegel rechnen jetzt mit C₁ = 1 statt 1,13 — Ergebnisse liegen etwas ungünstiger, dafür sicher.

## size v0.5.26 — Seitenansicht nach Übernahme aus calc
- Vorher zeigte die Seitenansicht nach „Aus calc übernehmen“ immer den schematischen Einfeldträger mit Feldmoment — falsch bei Kragarm, Durchlaufträger (Stützmoment maßgebend) und Rahmen.
- Jetzt: `ciSideSet()` merkt sich beim Import (Stahlträger, Holz Träger/Stütze) mit `ciSideData(sdf, C, part)` das echte System: Lager (Fest-/Loslager, Einspannung, Rahmenecken; beim Stiel Fuß und Kopf), Lasten (Strecken- und Einzellasten, beim Durchlaufträger je Feld, beim Stiel die Horizontallasten) und die Momentenlinie aus `sdf.plot`. `figSeiteCalc()` zeichnet sie samt gedrücktem Gurt/Rand nach Vorzeichen (unten bei Stütz- und Kragmomenten) und beschriftet Feld- und Stützmoment.
- Gilt, solange L und M den übernommenen Werten entsprechen (`ciSideOn`); nach einer Änderung wieder die schematische Ansicht. Legende des Querschnitts dann „Druck unten“, wenn das negative Moment überwiegt (`I.hog`).
- Import in den Stahlträger setzt L<sub>LT</sub> = Stützweite (vorher blieb der Startwert 3 m stehen), mit Hinweis.
- Kleinigkeit: bei ψ ≈ 0 keine doppelte Beschriftung „M₂ = 0“.

## size v0.5.25 — Seitenansicht Holzbauteil, Längsansicht Holz-Beton-Verbund
- Holz Träger/Stütze: `figHolzSeite(I, h)` nutzt `figTraegerSeite(…, {holz:true, lef, lefTxt})` — Holzbalken mit oberem/unterem Rand statt Gurten, gedrückter Rand blau, statt C₁ die wirksame Kipplänge l<sub>ef</sub> = Faktor·L<sub>K</sub> (+ 2h / − 0,5h je Lastangriff) wie im Kippnachweis. Nur bei M > 0; auch im Bericht.
- Holz-Beton-Verbund: `figVBSeite(I, res)` unter dem Querschnitt — Einfeldträger unter Gleichlast (schematisch aus M<sub>Ed</sub>, V<sub>Ed</sub>), Verbinder im Abstand s (bis 60 gezeichnet), nach |V(x)| eingefärbt (orange in den Randvierteln), M- und V-Linie, F₁ am Auflager wie im Nachweis.
- Erklärzeilen bei L<sub>LT</sub> bzw. L<sub>K</sub> = 0 ohne Hinweis zum Lastangriff (dort ohne Bedeutung).

## size v0.5.24 — Seitenansicht beim Stahlträger
- Unter dem Profil zeigt `figTraegerSeite(I, MV)` den Abschnitt zwischen den seitlichen Halterungen (L<sub>LT</sub>; bei L<sub>LT</sub> = 0 die Stützweite mit durchgehend gehaltenem Druckgurt): Gabellager, Belastung passend zum Momentenverlauf (Gleichlast/Einzellast mit Lastangriff Obergurt, Schwerpunkt oder Untergurt; konstant und linear als Endmomente M₁, M₂ = ψ·M₁ mit Drehsinn), gedrückter Gurt blau (oben bei M > 0, unten bei M < 0), Momentenlinie mit Werten und Nullpunkt, C₁ aus `mvWerte`.
- Erklärzeile je Fall (linear: keine Querlast, Endmomente aus anschließenden Bauteilen; konstant: ungünstigster Fall C₁ = 1; Last am Obergurt destabilisierend). Auch im Bericht (Abschnitt „Seitenansicht“). EN/FR/ES über `size-i18n/pc.json` bzw. `fres-i18n/extra_tri.json`.
- Nebenbei: „Zug“ in der Profil-Legende (N < 0) war in allen Fremdsprachen deutsch.

## calc v0.8.15 — Französisch und Spanisch vollständig
- Rechenweg (`RWT`) jetzt auch FR/ES; die festen Weichen `calcLang==='de' ? … : …` (Anteil links vom Schnitt, Felder, links/rechts, Hinweis k = I/I₀) laufen über `rwT()`-Schlüssel (`cutLeft`, `spans`, `left`, `right`, `kNote`, `with`) — vorher erschienen sie in FR/ES englisch; das „mit l′ = l/k“ in der Dreimomentengleichung war in allen Sprachen deutsch.
- Theorie-Fenster Rahmen: „(left part)“ und „corner“ stehen in eigenen Elementen (`mfs3lp`, `mfs3cn`) mit Schlüsseln `modalFrameLeftPart`/`modalFrameCorner` — waren in allen Sprachen englisch, auch im Deutschen.
- FR/ES-Überschriften in Satzschreibung statt englischer Großschreibung („Charges ponctuelles“, „Cargas distribuidas“, „Moment fléchissant M(x)“ …).
- Test `test_calc_fres.py`: Wörterbücher vollständig, alle Systeme samt Rechenweg, Rahmen-Voreinstellungen, Kopfhalterung, Durchlaufträger mit Gelenk/Kragarm, Speicherliste und Bericht in FR/ES ohne englische Reste.

## size v0.5.23 · ref v0.3.22 — Französisch und Spanisch (Sprachausbau Stufe 4, Abschluss)
- size und ref vollständig auf Französisch und Spanisch: size-Oberfläche (alle 1038 Schlüssel in `I18N.fr/es`), Rechenwege, Abbildungen, Berichte und Abhilfe; ref mit Navigation, Startseite, Suche und allen 132 Themen samt Rechnern. calc und Startseite hatten FR/ES schon.
- Technik: `TTX.fr`/`TTX.es` (Schlüssel = deutscher Text wie bei EN) stehen in einem eigenen Block `/*FRES*/Object.assign(TTX,{fr:…,es:…})/*/FRES*/` hinter dem EN-Wörterbuch; so bleiben die EN-Bauskripte unverändert nutzbar. size zusätzlich `TTR.fr/es` (Schicht-Nummern). ref: `REF_DONE[LANG]` statt nur EN, kein „DE“-Hinweis mehr.
- Zahlen: FR und ES behalten das Dezimalkomma (nur EN stellt auf Punkt um); Datum über `dLoc()` fr-FR/es-ES.
- Sprachhinweise neu: size FR/ES „Les vérifications suivent l’Annexe nationale allemande …“ bzw. „Las comprobaciones siguen el Anejo Nacional alemán …“; ref EN/FR/ES ohne „noch nicht übersetzt“.
- Übersetzt in 34 Paketen (rund 7900 Texte je Sprache) mit verbindlichem Glossar (`statiq-tools/fres-i18n/GLOSSAR.md`, Eurocode-Begriffe NF EN / UNE-EN), maschinell geprüft auf Platzhalter, HTML-Tags, Zahlen und deutsche Reste. Werkzeuge und alle Übersetzungen in `statiq-tools/fres-i18n/` (README).
- Abbildungen: `fitSvgText()` (size und ref, nur EN/FR/ES) verkleinert Beschriftungen, die durch längere Übersetzungen über den Rand der Zeichnung ragen (MutationObserver, je Bild-Frame einmal). Von Hand angepasst: Legende Fachwerk-Stabkräfte (Abstände nach Textlänge), „Lastpfad“ über den Stützweiten, Querkraft-Fachwerkmodell (zweite Legendenzeile). Prüfwerkzeug `statiq-tools/fres-i18n/overlap.py`: 0 Stellen.
- Nebenbei im Englischen behoben (vorher von den Tests nicht erkannt): „Zug“ in Vorzeichen-Skizze, Holz-Festigkeiten, Stoßtabelle und Querschnittswiderständen; Schichtzeilen in Spannungen/Erddruck geschichtet (ref); „Schicht“ im Bericht der Zeitsetzung (size).

## ref v0.3.21 — Englisch: alle übrigen Fächer (Sprachausbau Stufe 3, Abschluss)
- Übersetzt: Stahlbeton, Stahlbau, Holzbau, Mauerwerk, Grundbau, Wasserbau, Bauphysik, Mathematik — damit alle 10 Fächer (132 Themen) samt Rechnern, Rechenwegen, Skizzen und Tabellen. `REF_EN_DONE` enthält alle Fächer; Hinweis „DE“ in der Seitenleiste und `notYet` erscheinen nicht mehr.
- Code-Reste nachgezogen: unmarkierte Zweigtexte mit `tt()` umschlossen (Verbund „guter“, plastische/elastische Biegetragfähigkeit, Plastizität nach w<sub>L</sub>, freies/gespanntes Grundwasser, „freistehend: GK 1“, KLED im Holz-Rechenweg); Rechenweg-Zeilen „§Baustoff …“, „§Querschnitt …“ (Holz) und „§Nachweis (…)“ (Flankenübertragung) jetzt `_L`. Mehrzahl ohne angehängte Endung: „Nutzungseinheit/Nutzungseinheiten“, „Scherfuge/Scherfugen“ als ganze Wörter.
- Auch Texte, die mit Standardwerten nie erscheinen (rund 140 Fehlermeldungen „Bitte … eingeben“, Grenzfälle, Warnhinweise), haben jetzt eine Übersetzung; geprüft statisch über alle `tt('…')` und kurzen `_L`-Vorlagen im Code (`test_ref_i18n_code.py`).
- Begriffe: Bügel → links, mäßiger Verbund → poor bond, Gebäudeklasse → building class (BC), Nutzungsklasse → service class (SC), KLED → load duration, BSH → glulam, schießend → supercritical. Deutsche NA-Hinweise bleiben.
- Werkzeuge und alle Übersetzungsdateien in `statiq-tools/ref-i18n/` (je Fach `todo_<fach>.json` + `<fach>_eN.py`; Code-Texte direkt in `ttx_ref.json`).

## size v0.5.22 — Paket C: acht größere Themen
Mit Valentin neu abgestimmt (die ursprüngliche Liste war beim Zusammenfassen des Verlaufs verloren gegangen). Alle über die Registry `PA`:
- **Stahlbeton**: *Stütze zweiachsig* (5.8.9: M<sub>Rd,y</sub>/M<sub>Rd,z</sub> mit `stuetzeQS` bei N<sub>Ed</sub>, je Richtung zwei Lagen mit n Stäben, Seitenstäbe vernachlässigt, Exponent a linear über N<sub>Ed</sub>/N<sub>Rd</sub>; Interaktionsbild). *Platte zweiachsig* (allseitig gelenkig, Lastaufteilung und Abminderung nach Marcus, Bemessung je Richtung mit ω = 1 − √(1 − 2μ), μ ≤ 0,296, Mindestbewehrung).
- **Stahl**: *Stirnplattenstoß* bündig, eine Zugreihe (T-Stummel Modus 1–3 mit l<sub>eff</sub> = min(2πm; 4m + 1,25e), Steg auf Zug, Flansch auf Druck, M<sub>j,Rd</sub> = F<sub>Rd</sub>·h<sub>r</sub>, Querkraft in den Druckschrauben). Profilauswahl aus `PROFILE`.
- **Holz**: *Holz-Beton-Verbund* (γ-Verfahren Anhang B, E<sub>cm</sub> und E<sub>0,mean</sub>, Holz Zug+Biegung, Beton Druck, Schub, Verbinderkraft; Vergleich mit starrem Verbund).
- **Grundbau**: *Spundwand nach Blum* (Rankine, Teilsicherheiten BS-P/T, t<sub>0</sub> aus Momentengleichgewicht um den Fußpunkt, t = 1,2·t<sub>0</sub>, M<sub>max</sub> im Querkraftnullpunkt, W-Nachweis). *Pfahl axial* (q<sub>b,k</sub>, q<sub>s,k</sub> je Schicht, γ<sub>t</sub> 1,40/1,30/1,20).
- **Wasserbau**: *Brunnen* (Grundwasserabsenkung, Brunnen auf einem Kreis, Dupuit-Thiem-Überlagerung, Reichweite nach Sichardt gedämpft iteriert, Fassungsvermögen, erforderliche Entnahme).
- **Bauphysik**: *Sommerlicher Wärmeschutz* (S<sub>vorh</sub> gegen S<sub>zul</sub> = S<sub>1</sub> … S<sub>6</sub> für Wohngebäude; Tabellenwerte als Anhaltswerte gekennzeichnet).
- Werte aus dem Gedächtnis (S<sub>1</sub>-Tabelle, F<sub>C</sub>, γ<sub>t</sub>, Stirnplatten-Vereinfachungen) stehen in der Prüfliste.

## size v0.5.21 — Paket B: acht Prüfungsklassiker
Acht weitere Nachweise über dieselbe Registry `PA` (Rechenweg, Abbildung, Bericht, Abhilfe, Englisch):
- **Stahlbeton**: *Brandschutz* nach Tabellen (EN 1992-1-2: Balken statisch bestimmt Tab. 5.5 mit linearer Interpolation und a + 10 mm für Eckstäbe bei einlagiger Bewehrung; Platten einachsig Tab. 5.8; a aus Verlegemaß der Expositionsklasse oder vorgegeben). *Zugkraftdeckung* am Durchlaufträger (Gleichstreckenlast + Stützmomente, Versatzmaß a<sub>l</sub> = z·cot θ/2, verschobene Zugkraftlinie, Staffelung mit l<sub>bd</sub>, Länge der Stützbewehrung, ≥ 25 % bis über die Auflager; Abbildung mit Zugkraft- und Deckungslinie).
- **Stahl**: *Zugstab* mit Lochschwächung (N<sub>pl,Rd</sub>, N<sub>u,Rd</sub> = 0,9·A<sub>net</sub>·f<sub>u</sub>/γ<sub>M2</sub>, Blockversagen V<sub>eff,1,Rd</sub> als Minimum aus Block innen und Randstreifen, Abstände Tab. 3.3). *Stumpfnaht* durchgeschweißt (Blechquerschnitt, σ am Rand bzw. σ<sub>v</sub> in der Mitte) und nicht durchgeschweißt (richtungsbezogen mit β<sub>w</sub>).
- **Holz**: *Querzug* am Queranschluss (NA-Formel k<sub>s</sub>·k<sub>r</sub>·(6,5 + 18α²)·(t<sub>ef</sub>·h)<sup>0,8</sup>·f<sub>t,90,d</sub>, k<sub>r</sub> = 1, kein Nachweis bei α > 0,7, EN-Formel 8.4 zum Vergleich), *Durchbruch* (NA NCI NA.6.7: F<sub>t,V,d</sub> + F<sub>t,M,d</sub> gegen 0,5·l<sub>t,90</sub>·b·k<sub>t,90</sub>·f<sub>t,90,d</sub>, Grenzen, Schub und Biegung im Restquerschnitt), *Doppelbiegung* einer gekippten Pfette (k<sub>m</sub> = 0,7, k<sub>h</sub> je Achse, Schub quadratisch).
- **Mauerwerk**: *Ausfachungswand* (zulässige Fläche nach Dicke 115/175/240/≥ 300 mm, ε linear 1 … 2, Höhe über Gelände, dreiseitig halber Wert). Karte „Mauerwerk“ dort ausgeblendet.
- Verteiler: `runStahl` und `runMauer` fragen jetzt auch `PA`; Seitentitel-Schlüssel um Stahl und Mauerwerk ergänzt; Positionen speichern Stahl-Modi als `stahl_<modus>`.
- Werte aus dem Gedächtnis (Tabellen EN 1992-1-2, NA-Formeln Querzug/Durchbruch, Ausfachungstabelle) stehen in der Prüfliste als „hoch“.

## size v0.5.20 — Paket A: elf neue Nachweise
Elf Nachweise, deren Formeln schon in statiq·ref stehen, sind jetzt eigene Modi mit Rechenweg, Abbildung, Bericht, Abhilfe und Englisch:
- **Stahlbeton** (Bauteil-Knöpfe): *Torsion* — Ersatzhohlkasten (t<sub>ef</sub> = max(A/u; 2c), c aus Betondeckung), Druckstreben quadratisch mit V<sub>Rd,max</sub> (NA, ν = 0,525·ν<sub>2</sub>), Bügel je Schenkel a<sub>sw,T</sub> + a<sub>sw,V</sub>/2 (z = 0,9d), A<sub>sl</sub>, Regeln 9.2.3 (s ≤ u<sub>k</sub>/8, Längsstäbe ≤ 350 mm). *Übergreifungsstoß* — f<sub>bd</sub>, l<sub>b,rqd</sub>, α<sub>1</sub> (Haken 0,7), α<sub>6</sub> nach Tab. 8.3DE, l<sub>0,min</sub>, Zuschlag a − 4Ø, Querbewehrung bei Ø ≥ 20 und > 25 % gestoßen (ΣA<sub>st</sub> = ⌊l<sub>0</sub>/s⌋·A).
- **Holz**: *Abbrand* (EN 1995-1-2, reduzierter Querschnitt, β<sub>n</sub> 0,8/0,7, k<sub>0</sub>, k<sub>fi</sub>, Biegung und Schub mit k<sub>cr</sub>) und *Schwingung* (f<sub>1</sub> = π/(2ℓ²)·√(EI/m), w(1 kN) mit b<sub>ef</sub> aus dem Estrich, Deckenklassen I: 8 Hz/0,5 mm, II: 6 Hz/1,0 mm). Material aus der gemeinsamen Karte `#ho-x`; Nutzungsklasse/KLED dort ausgeblendet.
- **Grundbau**: *Hydraulischer Grundbruch* (HYD, Sickerweg vereinfacht L = Δh + 2t oder eigener Wert, erforderliches t), *Zeitsetzung* (Terzaghi-Reihe, Restsetzung nach Nutzungsbeginn, Wartezeit, t<sub>50</sub>/t<sub>90</sub>), *Böschungsbruch* (unendliche Böschung, GEO-3, trocken/hangparallel, steilste Neigung — erste Überschreitung von μ = 1, weil μ mit c′ bei sehr steilen Neigungen wieder fällt). Karte „Baugrund“ bei HYD und Zeitsetzung ausgeblendet.
- **Wasserbau**: *Druckstoß* (a, T<sub>r</sub>, Joukowsky bzw. Michaud, p<sub>max</sub> gegen PN, nötige Schließzeit), *Pumpe* (H<sub>A</sub>, Leistung, NPSH<sub>A</sub> mit Dampfdruck nach Temperatur, Zuschlag 0,5 m, zulässige Saughöhe), *Teilfüllung* (Kreisabschnitt, Manning-Strickler, h/D iterativ, Druckabfluss über Q<sub>max</sub> ≈ 1,076·Q<sub>v</sub>, Mindestgeschwindigkeit).
- **Bauphysik**: *Gebäudeklasse* (MBO § 2, `gebaeudeklasse`/`GK_ANF` wie ref) und Feuerwiderstand tragender Wände/Stützen gegen die Anforderung; Hochhaus > 22 m außerhalb.
- Technik: Registry `PA['bereich/modus'] = { rd, va, na, fg, line, nicht, title, norm, rows, ref, pre }`, gemeinsam `runPA()` und `buildReportPA()`; die vorhandenen Verteiler (`runBeton`, `runHX`, `runGrund`, `runWasser`, `runBauph`, `buildReport`) rufen zuerst `PA`. Seitentitel aus `PA_HEAD`. Abhilfe über `Object.assign(FIX_LEVERS/FIX_WHY, …)`. `fixSearch` prüft nach dem Runden zusätzlich einen Rasterschritt näher am Ausgangswert (vorher konnte ein Vorschlag eine Stufe zu groß sein).
- Englisch: Wörterbuch-Ergänzungen in `statiq-tools/size-i18n/pa.json`; nebenbei behoben: der Baustoff-Hinweis „mindestens …“ unter den Betonklassen war im Englischen deutsch.
- „Nicht enthalten“ in Stahlbeton, Holz, Setzung und Rohrleitung verweist jetzt auf die neuen Modi.

## size v0.5.19 — Abhilfe: warum ein Nachweis nicht erfüllt ist und wie er erfüllt wird
- Unter jedem nicht erfüllten Nachweis erscheint ein Kasten: **Warum nicht erfüllt?** (Ursache in einem Satz aus `FIX_WHY`, Schlüssel „Bereich:id“, dazu η) und **So wird der Nachweis erfüllt** mit berechneten Werten, z. B. „Höhe h [mm]: 290 (statt 220) · damit sind alle Nachweise erfüllt [Übernehmen]“.
- Rechenweg: Je Modus listet `FIX_LEVERS` die Stellschrauben (Abmessungen, Baustoff, Profil, Abstände; keine Lasten). `computeFix` probiert sie einzeln durch: Zahlen werden vergrößert (bzw. verkleinert) bis der Nachweis erfüllt ist, dann halbiert und auf das Raster gerundet; Auswahllisten werden in Listenreihenfolge durchlaufen. Gerechnet wird mit den echten Rechenkernen: `PROBE` lässt `renderOut`/`showBad` nur die Nachweise merken. Danach werden alle Eingaben, `LAST` und Hinweise wiederhergestellt. Ausgeblendete oder gesperrte Felder (z. B. Bewehrung bei „automatisch“) werden nicht angefasst; Zeitgrenze 2,5 s.
- „Übernehmen“ setzt den Wert und rechnet neu. Im Bericht steht die Abhilfe unter dem Nachweis (`fixRep`). Englisch über `TTX`/I18N.
- Findet keine einzelne Stellschraube eine Lösung, sagt der Kasten das (mehrere Größen zugleich ändern oder Einwirkungen prüfen).

## ref v0.3.20 — Englisch: Navigation, Baustatik und Lastannahmen (Sprachausbau Stufe 3, Teil 1)
- Navigation vollständig englisch: Titel von Fach, Kapitel und Thema werden beim Laden aus `TTX.en` ersetzt (Schlüssel/Adressen bleiben deutsch), dazu Startseite, Seitenleiste, „On this page“, Vor/Zurück, Suche (Index aus übersetzten Inhalten), `<html lang>`.
- Inhalte: Code-Texte wie in size mit `tt()`/`_L` (einmalig per AST markiert; CONTENT, FAECHER, SEARCH_EXTRA, I18N ausgenommen). Seiteninhalte werden nach dem Aufbau übersetzt: `trRef(root)` zerlegt in Inline-Läufe (`refUnits`: zusammenhängender Text mit sub/b/br/a … innerhalb eines Elements) und schlägt deren normalisiertes HTML in `TTX.en` nach; sonst einzelne Textstücke, im Englischen Dezimalpunkt. Ein `MutationObserver` auf `#main` übersetzt nachträglich geänderte Rechnerausgaben (eigene Änderungen werden mit `takeRecords` verworfen, Übersetzung = Schlüssel wird übersprungen).
- Übersetzt: Baustatik (16 Themen) und Lastannahmen (7 Themen) samt Rechnern, Rechenwegen und Skizzen. `REF_EN_DONE` listet die fertigen Fächer; die übrigen tragen in der Seitenleiste „DE“ und auf ihren Seiten den Hinweis `notYet`.
- Werkzeuge für die nächsten Fächer: `statiq-tools/ref-i18n/` (README: sammeln → Pakete → übersetzen → einbauen → prüfen).
- Nächste Fächer in dieser Reihenfolge: Stahlbeton, Stahlbau, Holzbau, Mauerwerk, Grundbau, Wasserbau, Bauphysik, Mathematik.

## size v0.5.18 — Rechenwege, Abbildungen und Berichte auf Englisch (Sprachausbau Stufe 2)
- Alle Texte im Code sind markiert (einmalig per AST-Skript, Deutsch bleibt Zeichen für Zeichen gleich): feste Texte `tt('…')`, Texte mit Werten als Tagged Template `_L\`… ${x} …\``. Schlüssel = deutscher Text, bei `_L` mit `{}` an den Stellen der Werte; die Übersetzung darf `{0}`, `{1}` … zum Umstellen nutzen (z. B. Mehrzahl „Schicht{}“ → „layer(s)“).
- Wörterbuch `TTX.en` (rund 1630 Einträge) direkt nach `applyI18n`. Werte, die `_L` einsetzt, laufen auch durch `tt` — so werden Tabellennamen (KLED, Bodenarten, Bauteile nach DIN 4109-1, BP_RS/BP_ANF) übersetzt, ohne die mit ref geteilten Tabellen zu ändern.
- `trFig(html)`: übersetzt in Abbildungen, Rechenwegen, Ergebnistabelle, Ergebniszeile und Bericht einzelne Textknoten und setzt im Englischen den Dezimalpunkt auch in festen Formeltexten (Attribute wie SVG-Koordinaten bleiben unberührt). `deNum`, `dk` und die Glaser-Werte geben im Englischen Punkt aus; Datum im Bericht über `dLoc()`.
- Neue deutsche Texte im Code bitte gleich mit `tt()`/`_L` schreiben und in `TTX.en` eintragen — `test_size_i18n.py` meldet sonst deutsche Reste in allen 31 Nachweisen und im Bericht.
- Hinweis auf Englisch: alles englisch, Nachweise nach deutschem NA, deutsche Normverweise bleiben.

## size v0.5.17 — Oberfläche auf Englisch (Sprachausbau Stufe 1)
Plan (mit Valentin abgestimmt): 1. size-Oberfläche EN · 2. size-Rechenwege und Berichte EN · 3. ref EN (erst Navigation/Titel, dann Fach für Fach) · 4. FR/ES. Begriffe: englische Eurocode-Begriffe, deutsche NA-Hinweise bleiben.
- Statische Texte: 476 Elemente und 15 Textstellen tragen `data-i18n="zNNN"` bzw. sprechende Schlüssel; `I18N.de` hat 687 Schlüssel, `I18N.en` alle davon. Deutscher HTML-Text = `I18N.de` (Test), Deutsch bleibt dadurch unverändert.
- Dynamische Texte: `tx(key, …)` mit {0}-Platzhaltern für Meldungen mit Zahlen (Zusammenfassung, Mobilstatus, Kennzeichen erfüllt/nicht erf./Info, „Nicht enthalten“, Rechenschritte-Leiste, Positionen, calc-Import, „n Themen“).
- Feste Texte aus dem Code (Seitentitel/Untertitel/Abbildungstitel aus `showMat`, wechselnde Feldbeschriftungen, Expositionsklassen, System für l/d, `TYP_NAME`, Eingabefehler aus `validate*`, calc-Import-Hinweise, Beispielnamen): `tt(deText)` schlägt in `TTX[LANG]` nach (deutscher Text = Schlüssel), Regeln in `TTR` für „Schicht n“. Ohne Eintrag bleibt der Text deutsch.
- `applyI18n` setzt außerdem `<html lang>`, übersetzt `aria-label`/`title` in der Eingabespalte und unveränderte Beispielnamen; Datum in Positionen und calc-Auswahl über `dLoc()` (en-GB usw.).
- Noch deutsch (Stufe 2): Nachweistitel, Rechenschritte, Ergebniszeile (`reinf-line`), „Nicht enthalten“-Texte, Abbildungsbeschriftungen, Bericht; Zahlen weiter mit Dezimalkomma. Der EN-Hinweis (`langNotice`) sagt das.
- Werkzeuge im Arbeitsordner: `i18n/audit_en2.py` (alle Modi, alle Auswahlfelder durchschalten, deutsche Reste suchen).

## ref v0.3.19 und size v0.5.16 — Flankenübertragung nach DIN 4109-2
- Kern (ref und size gleich): `kStoss(art, m⊥, mi)` (starre Kreuz-/T-Stöße, DIN 4109-32), `flankenR({mD, S, d, RDdPlus, F})` — R<sub>Dd</sub> plus je Flanke Ff/Df/Fd, K<sub>ij</sub> ≥ K<sub>ij,min</sub> (S<sub>f</sub> = l<sub>f</sub> · Raumtiefe), energetische Summe über 13 Wege, Anteile je Weg; `kTritt(mDecke, mfm)` = 0,6 + 5,5·lg(m′/m′<sub>f,m</sub>) ≥ 0
- ref: neues Thema „Flankenübertragung (DIN 4109-2)“ mit Wege-Skizze `skFlanken`, Rechner `updateFL` (Tabelle aller Flanken, größter Flankenweg); Trittschall-Rechner berechnet K aus m′<sub>f,m</sub> (0 = K von Hand)
- size: Schallschutz mit Auswahl `bs-fl` genau (Standard) / pauschal; Felder `bf-S`, `bf-d`, `bf-dR`, `bf-m/l/a1…4`; im genauen Modus K für Trittschall aus dem Mittel der vier Flanken

## ref v0.3.18 und size v0.5.15 — Bauphysik (neues Fach)
- Gemeinsame Rechenkerne in ref und size (identisch, der Test vergleicht sie): `BP_MAT` (28 Baustoffe mit λ, μ, ρ), `BP_RS` (R<sub>si</sub>/R<sub>se</sub>), `BP_ANF` (DIN 4108-2 R<sub>min</sub>, GEG-Referenz- und Bestandswerte), `bpWaerme`, `bpTemperaturen`, `psat`/`taupunkt` (Magnus nach DIN 4108-3), `glaser` (untere konvexe Hülle `bpHull` = Tangentenkonstruktion; Tauperiode 2160 h 20/50 % und −5/80 %, Verdunstung 2160 h 20/50 % und 12/70 %, Z = 1,5·10⁶), `rwMasse` (DIN 4109-32), `f0Zweischalig`, `lnEq`, `dLwEstrich`, `BP_SCHALL` (DIN 4109-1), `gebaeudeklasse` + `GK_ANF` (MBO)
- ref: Fach `bauphysik` (Tag BPh, vor Mathematik) mit Wärmeschutz (Kennwerte mit Filtertabelle, U-Wert-Rechner `updateUW` mit Skizze `skBauteil`, Anforderungen und Wärmebrücken), Feuchteschutz (Taupunkt `updateTP`, Glaser `updateGL` mit Diagramm `skGlaser`), Schallschutz (Grundlagen, Luftschall `updateLS` mit f<sub>0</sub>, Trittschall `updateTS`), Brandschutz (Klassen, Gebäudeklassen `updateGK`). Schichteingabe `bpSchichtFelder`/`bpLesen`, CSS `.bp-row`
- size: Bereich `bauph` mit `BPMODE` uwert / glaser / schall; gemeinsame Schichtkarte (Felder `bl-m/d/l/u/r1…6`, λ μ ρ überschreibbar, `bpPick`), Nachweise `nachweiseBU/BG/BS`, Bilder `figBU/BG/BS`, Bericht `buildReportBauph`, Speichern/Positionen/Menü eingebunden. Schall vereinfacht: R′<sub>w</sub> ≈ R<sub>w</sub> − Flankenabschlag (Eingabe), dazu u<sub>prog</sub>
- Startseite: Beschreibungen und Schlagworte um Bauphysik ergänzt (alle vier Sprachen)

## ref v0.3.17 — Lastannahmen ausgebaut (Stufe 7c, Abschluss Stufe 7)
- Schnee: Lastanordnungen und Sonderfälle (Satteldach, Überhang, Schneefanggitter), Verwehung am Höhensprung `hoehensprung`/`updateHS` mit Skizze `skHoehensprung` (μ<sub>w</sub> ≤ γh/s<sub>k</sub>, 0,8 ≤ μ<sub>w</sub> ≤ 2,4 nach NA — Konstante `SN_MUW_MAX`, μ<sub>s</sub>, l<sub>s</sub> = 2h in 5 … 15 m); nutzt die vorhandenen `schneeSk`, `schneeMu1`
- Wind: Flachdach F/G/H/I, c<sub>pe,1</sub>/c<sub>pe,10</sub>-Interpolation, Innendruck; Rechner Windbereiche `windZonen`, `cpeWand` (Interpolation in h/d), `updateWB` mit Draufsicht `skWindZonen`
- Neues Thema Lastweiterleitung (`lastAbtrag`, `updateLW`, `skLastabtrag`): Innenwand unter Zweifelddecken mit/ohne Durchlaufwirkung, Summe über n Geschosse, GZT mit Nutzlast bzw. Schnee führend
- Formatierer `dL` (echtes Minus) im Lasten-Block

## ref v0.3.16 — Baustatik ausgebaut (Stufe 7b)
- Durchlaufträger: Dreimomentengleichung `dltRechnung(n, loads, L)` (Thomas-Algorithmus), Laststellungen durchprobiert `dltExtrem(n)`, Beiwerttabellen für 2–5 Felder (Volllast und Extremwerte, `dltTabelle`), Bemessungsrechner g + q mit Skizze (`updateDLT`, `skDLT`); das Feldmoment wird für den echten Lastfall berechnet, die Beiwertsumme nur als Vergleich
- Neue Themen: Einflusslinien (`updateEL`, `skEL`), Fachwerke mit Ritterschnitt (Parallelträger, `fachwerk`, `updateFW`, Skizze `skFW` — Achtung: `skFachwerk` ist das Stahlbeton-Fachwerkmodell), Dreigelenkrahmen und -bogen (`dreigelenk`, `updateDGR`, `skDreigelenk` mit Momentenlinie), Kraftgrößenverfahren (Zweifeldträger mit Koppeltafel, `kgvZweifeld`, `updateKGV`)
- Querschnittswerte: Steiner-Rechner für bis zu 4 Rechtecke (`steinerRechnung`, `updateSteiner`, `skSteiner`), Tabelle um Halbkreis, dünnwandiges Rohr und Trapez ergänzt
- Formatierer `dS` (echtes Minuszeichen) für den Baustatik-Block; Test prüft jetzt auch, dass keine Funktion doppelt definiert ist

## ref v0.3.15 — Mauerwerk als neues Fach (Stufe 7a)
- Neues Fach `mauerwerk` (Tag EC6) zwischen Holzbau und Grundbau: Baustoffe (Steine und Formate mit Skizze `skMWFormat`, f<sub>st</sub> = 1,25 · SFK; Maßordnung mit Rechner `updateMass`; Mörtel und Verband; Druckfestigkeit f<sub>k</sub> nach EN-Formel mit K-Tabelle, Rechenwerte K<sub>E</sub>/φ/ε/α<sub>t</sub> `MWR_RW`, Rechner `updateFk`) und Bemessung (Knicklänge ρ<sub>2</sub>/ρ<sub>3</sub>/ρ<sub>4</sub> mit 15t/30t-Grenze `mwRhoN`, `updateHef`, Skizze `skMWHalt`; Wand unter Druck `updateMWD` mit Skizze `skMWAuflager`; Teilflächenpressung `updateMWT`; Kellerwand `updateMWK`; Schubwand `updateMWS`)
- Rechenkerne identisch mit statiq·size (`MWR_K`/`MWR_ART` = `MW_K`/`MW_ART`; γ<sub>M</sub> = 1,5, ζ = 0,85, kurze Wand f<sub>d</sub> · 0,8) — der Test vergleicht ref, Python und size

## ref v0.3.14 — Wasserbau als Nachschlagewerk (Stufe 6)
- Neue Kapitel: Grundlagen (Stoffwerte von Wasser 0–100 °C `WASSER`/`wasserBei`, Kennzahlen Re/Fr/We/Eu/St mit Rechner `updateKZ`), Grundwasser (Brunnen Dupuit-Thiem, Sichardt, `updateBrunnen`), Hydrologie (Regenabfluss mit ψ-Tabelle `PSI`, `updateRegen`); neue Themen Pumpen (`updatePumpe`, NPSH mit Dampfdruck aus der Stoffwertetabelle), Druckstoß (`updateDruckstoss`, Joukowsky, Reflexionszeit, Michaud), Wechselsprung (`updateSprung`, Skizze `skSprung`), Teilgefülltes Kreisrohr (`kreisTeil`, `updateTeil`, Skizze `skTeil` mit Teilfüllungskurven)
- Rohrreibung: `lamColebrook`, `lamSwamee`, Temperatur und Σζ als Eingabe, Moody-Diagramm `skMoody` mit Betriebspunkt, erweiterte ζ-Tabelle; h<sub>v,R</sub> jetzt mit 3 Nachkommastellen
- Ausfluss: Rechner mit Entleerungszeit (`updateAusfl`); Grenztiefe: Rechner Rechteck/Trapez (`grenztiefe`, `updateGrenz`)
- `updateManning`, `updateRohrR`, `updatePoleni` geben den Rechenweg mit `ablauf()` aus

## ref v0.3.13 — Grundbau als Nachschlagewerk (Stufe 5)
- Neue Kapitelstruktur: Boden (Kennwerte, Bodengruppen und Plastizität, Bodenphysik, Scherfestigkeit, Grundwasser) · Spannungen und Setzungen (Spannungen, Setzungen — Pfad jetzt `grundbau/verformung/setzung`, Konsolidation) · Erddruck (Beiwerte, Coulomb und geschichteter Boden) · Flachgründungen (Sohldruck, Grundbruch, Sohlwiderstand) · Böschungen
- Rechner mit Rechenweg: `updatePhasen` (w, ρ, n, e, S<sub>r</sub>, Wichten, I<sub>D</sub>, I<sub>C</sub>), `updatePlast` (A-Linie, Skizze Plastizitätsdiagramm), `updateMohr` (c′, φ′ aus zwei Triaxialversuchen, Mohrkreise), `updateDarcy` (Darcy + HYD), `updateSpann` (σ, u, σ′ geschichtet, Skizze), `updateSetz` (Steinbrenner Mittelpunkt, Grenztiefe 20 %, Tabelle), `updateKons` (Terzaghi-Reihe, t<sub>50</sub>/t<sub>90</sub>), `updateCoulomb` (K<sub>agh</sub>, K<sub>pgh</sub>, K<sub>ach</sub>), `updateErdS` (geschichtet mit GW, Skizze), `updateSohldruck`, `updateGB` (DIN 4017 wie size: `gb4017`), `updateBoesch` (unendliche Böschung, GEO-3)
- γ<sub>w</sub> = 10 kN/m³ in Spannungen, Erddruck, Darcy, Böschung (`GW_W`); in der Bodenphysik γ = ρ · 9,81

## ref v0.3.12 — Stahlbeton als Nachschlagewerk (Stufe 4)
- Alle neun bisherigen Rechner (Deckung, Biegung, Querkraft, Verankerung, Biegeschlankheit, Plattenbalken, Durchstanzen, Rissbreite, Stütze) geben jetzt den Rechenweg mit `ablauf()` aus; die Rechenkerne (`biegeAusMu`, `querkraft`, `durchstanzen`, `rissbreite`, `stuetzeBerechne` …) sind unverändert
- Neu: „Kriechen und Schwinden“ (`kriechen`, `updateKS`, Anhang B mit Zementart, k<sub>h</sub> interpoliert), „kd-Verfahren“ (`kdTafel` für C20–C50 aus dem Parabel-Rechteck-Diagramm, `updateKD`), „Torsion“ (`updateTor`, Ersatzhohlkasten, ν = 0,525·ν<sub>2</sub>, quadratische Interaktion mit Querkraft), „Matten, Biegerollen, Übergreifung“ (Lagermatten, Tab. 8.1DE, α<sub>6</sub>)
- Betonseite: hochfester Beton C55–C90 (`HOCHFEST`, Werte aus Tab. 3.1, Grenzdehnungen aus den Formeln)

## ref v0.3.11 — Holzbau als Nachschlagewerk (Stufe 3)
- **Baustoffe:** neue Themen „Querschnittswerte Vollholz, KVH, BSH“ (`QS_VH` 75 Kanthölzer mit KVH-Vorzugsmaßen •, `QS_BSH` 232 BSH-Querschnitte, Auswahl der Breite per Chip, `qsTable`, `rectProps`; I<sub>t</sub> exakt per Saint-Venant-Reihe `itRect`) und „Beiwerte“ (k<sub>h</sub>, k<sub>cr</sub> nach NA, k<sub>c,90</sub>, k<sub>m</sub>, β<sub>c</sub>, k<sub>sys</sub>, k<sub>shape</sub>, k<sub>fi</sub>, Abbrandraten)
- **Nachweise mit Rechenweg:** `updateHEF` Einfeldträger komplett (maßgebende LK über q<sub>d</sub>/k<sub>mod</sub>, Biegung mit k<sub>h</sub>, Schub mit k<sub>cr</sub>, Auflagerpressung mit l<sub>ef</sub> = l + 30 mm, w<sub>inst</sub>/w<sub>fin</sub>/w<sub>net,fin</sub> mit k<sub>def</sub> und ψ<sub>2</sub>); `updateHKN` Knicken mit Biegung (6.23/6.24); `updateHKI` Kippen (VH vereinfachte Formel 6.32, BSH allgemein mit G<sub>0,05</sub> = 540); `updateHWI` Druck unter Winkel (6.16); `updateHBR` Abbrand (EN 1995-1-2, reduzierter Querschnitt)
- Gemeinsam: `holzMat(cls)`, `khOf`, `kcrOf`, `selHolz`, `selNkl`, `selKled`, `QART` (Nutzlast/Schnee/Wind mit KLED und ψ)
- Offen im Holzbau: Laubholz-Klassen (EN 338 D), Querzug, Durchbrüche, Schwingungsnachweis nach NA, Verbindungen weiter ausbauen

## ref v0.3.10 und size v0.5.14 — Beispielrechnungen, Gleiten, Schwimmkörper
- **ref, Lastannahmen › Kombinationsregeln:** Beispiel 1 Stütze mit G, Nutzlast, Schnee, Wind (`kombiRechnung`, `KB`): jede veränderliche Last einmal führend, GZG charakteristisch/häufig/quasi-ständig; Beispiel 2 Träger mit Kragarm (`kragRechnung`, `KR`): max Feldmoment, Stützmoment, Abheben (EQU). Skizzen `skKombiStuetze`, `skKrag`
- **ref, Stahlbau › Querschnittsklassen:** Rechner für geschweißte I-Querschnitte mit ungleichen Gurten (`zqGeom`, `zqKlasse`, `updateZQ`, Skizze `skZQ` maßstäblich mit elastischer und plastischer Nulllinie); c bis Nahtfuß (√2·a), α aus plastischer NL, ψ aus elastischer
- **ref, Mathematik › Gleichungen:** Beispiel quadratische Gleichung (Druckzonenhöhe Zustand II, Parabelskizze), Cramer 2×2 (Fachwerkknoten, Skizze), Gauß 3×3 mit eigenen Werten, Zeilentausch, Determinante, Probe (`gaussSchritte`, `updateGauss`)
- **size, Grundbau › Gleiten (neuer Modus):** `readGL`/`nachweiseGL`/`figGL`/`runGL`/`buildReportGL`, BS-P/T/A (`GL_F`), Ortbeton δ = φ′ bzw. Fertigteil 2/3 φ′ (δ ≤ 35°), dräniert/undräniert (c<sub>u</sub>, Hinweis 0,4·V), Erdwiderstand wahlweise 50 % mit γ<sub>R,e</sub>
- **size, Wasserbau › Schwimmen:** fünf Formen (`WS_FORM`): Quader, Trapezprisma (auch Keil), stehender und liegender Zylinder, Kugel. `wsGeo` liefert V(T), z<sub>B</sub>(T), I<sub>W</sub>(T); Tiefgang per Bisektion; Untergang wird erkannt; Beispielwerte beim Formwechsel (`wsPreset`)

## ref v0.3.9 — Stahlbau als Nachschlagewerk (Stufe 2)
- **Profildaten:** nur noch Nennmaße im Code (`I_DIMS` IPE/HEA/HEB/HEM bis 1000, `UPN_DIMS`, `UPE_DIMS`, `L_DIMS`, `SHS_DIMS`, `RHS_DIMS`, `CHS_DIMS`); alle Werte werden berechnet und liegen in `PROF[name]` (volle Genauigkeit, Einheiten cm). `PROFILE` (alte 16-Spalten-Form, gerundet) und `I_EXT` werden daraus erzeugt
  - I-Profile: Herstellerformeln (`iProps`) inkl. A_vz, I_t, I_w
  - U und L: Polygon mit Ausrundungen (`roundPoly`) + Gauß-Integration (`polyProps`), W_pl per Halbierungslinie (`wplY`). UPN: Neigung 8 % mit t_f in b/2 (h ≤ 300), 5 % mit t_f in (b+s)/2 (h > 300)
  - Hohlprofile EN 10210: `rhsProps` (r_o = 1,5t, r_i = t), `chsProps`
- **Themen:** Profiltabellen (I, U, Winkel, Hohlprofile, Tabellen mit festem Kopf und Filter), Querschnittsklassen, Querschnittswiderstände, Biegeknicken, Biegedrillknicken, Biegung und Druck (Anhang B), Durchbiegung, Schrauben, Schweißnähte
- **Rechner mit Rechenweg** (`ablauf`): `updateSteckbrief`, `updateQK`, `updateQN`, `updateKnick`, `updateBDK`, `updateNMI`, `updateDurchb`, `updateSchraube`, `updateKehl`; gemeinsame Bausteine `klassifiziere`, `knickLinie(name, achse, stahl)` (Tab. 6.2 inkl. S460, t_f > 40), `chiOf`, `mcrOf`, `chiLT` (6.3.2.3 mit f)
- `STAHL` um S420 ergänzt; f_y je nach Flanschdicke (`stFy`)
- size-Tests (`test_size_stahl`, `test_size_ext`) lesen die Profiltabelle jetzt aus size.html; `run_all.py` wertet abgebrochene Testdateien als Fehler
- Offen im Stahlbau: IPN, T-Profile, ungleichschenklige Winkel, kaltgefertigte Hohlprofile; Biegedrillknicken nur für doppeltsymmetrische I-Profile mit Gabellagerung

## ref v0.3.8 — Startseite
- Ab 1000 px (Themenbaum sichtbar) zeigt die Startseite nur Titel, Suche und einen kurzen Hinweis; die Fach-Kacheln (`.home-tiles`) erscheinen nur noch am Handy, wo der Themenbaum eingeklappt ist

## ref v0.3.7 — neues Layout (Stufe 1 des Ausbaus zum Nachschlagewerk)
- Drei Spalten ab 1000 px: Themenbaum links (Filterfeld `#side-q`, offene Fächer in `localStorage['statiq-ref-open']`), Inhalt, ab 1300 px „Auf dieser Seite“ (`renderToc`, Karten bekommen ids `s-…`, IntersectionObserver markiert den sichtbaren Abschnitt)
- Unter 1000 px: Knopf „☰ Alle Themen“ öffnet den Themenbaum als Überlagerung (`toggleSideMenu`)
- Themenseiten mit Vor/Zurück-Leiste `.topic-pager`; alter Pager ausgeblendet
- Bausteine für die folgenden Stufen: `ablauf(titel, ['§Schritt', '!Hinweis', 'Formelkette …'])` setzt Nachweise Schritt für Schritt (Formelketten über `eqLine` zeilenweise, „=“ untereinander); `filterBox(id, platzhalter)` + `tableFind` filtern lange Tabellen; `.data-table-wrap.tall` mit festem Tabellenkopf
- `eqLine` (in calc, size, ref gleich): „ · Name“ vor einem „=“ gilt nur noch als neue Zuweisung, wenn danach ein reines Formelzeichen steht („q · l² / 8“ ist jetzt eine Rechenkette)
- Plan der Stufen: Stahlbau → Holzbau → Stahlbeton → Grundbau → Wasserbau → Mauerwerk/Baustatik/Lasten — mit v0.3.17 alle sieben Stufen umgesetzt

---

## Tests (`statiq-tests/`)
Alles auf einmal: `python3 statiq-tests/run_all.py` (braucht Node, Python 3 und numpy).
- `harness.js` — Rahmen: extrahiert die Solver-Funktionen aus calc.html, führt `calculateFrame()` in Node aus
- `harness_beam.js` — **neu**: Einfeldträger/Kragarm/DLT, führt das ganze Skript mit DOM-Stub aus
- `fem.py` — unabhängige 2D-FEM für den Rahmen; `beamfem.py` — **neu**: unabhängige 1D-FEM für Balken
- `runtests.py` (60), `runtests2.py` (15), `runtests3.py` (14) — Rahmen wie in v0.7
- `runtests_beam.py` (15) — 9 Fälle M/Q/N/w an allen Stützstellen gegen FEM (inkl. schräge Last, Moment, Trapez, ungleiche Felder, 3 Felder) und 4 Prüfungen der Anzeige (Auflagerkräfte, max M, Stützmomente)
- `runtests4.py` (14) — **neu in v0.8.1**: Gelenke an Lagern/Ecken, echter Mechanismus weiter erkannt, Positionshinweise, abgeschnittene Streckenlasten, Kragarm M max, Fehlermeldung statt Pop-up
- `test_calc_ui.py` (12) — **neu in v0.8.5**, Rahmentypen und Theorie-Fenster im Browser
- `fuzz_frame.py`, `fuzz_beam.py` — Zufallsprüfung gegen FEM (separat aufrufen)
- `runtests_report.py` (27) — **neu in v0.8.2**, im echten Browser (Playwright, sonst SKIP): je System speichern → Bericht öffnen ohne Fehler, Inhalte, Diagramme am Tragwerk, gespeichert = Stand der Berechnung, Verformung = Berechnung, Systembild; alte Speicherung öffnet mit Hinweis
- Die Harnesses stubben Meldungen und Schnappschuss: `calcError` wirft weiterhin (→ `err`), Hinweise landen in `warns` bzw. `msgs`

- `test_ref_skizzen.py` (22) — **neu in ref v0.3.6** (ab v0.3.14 Rohr mit ν(10 °C) = 1,306·10⁻⁶ und 3 Nachkommastellen): 21 Themen mit Skizzen ohne NaN/Fehler, mobil ohne Querscrollen; Momentenlinien der Balkentafel-Kacheln und der Durchlaufträger gegen unabhängiges Kraftgrößenverfahren (numpy); Eulerfall 3 (tan kL = kL); Flächenformeln per Integration

- `test_size_holz2.py` (37) — **neu in size v0.5.13**: Ausklinkung (k_v, 6 Fälle), Satteldach/Pultdach (Maximum per scipy, k_m,α, k_l, k_p, k_vol, Schub), Versatz (f_c,α aus Kraft/Fläche, t_v-Grenze, Vorholz), Bericht, Positionen, Speichern, Menü, mobil

- `test_ref_stahl.py` (27) — **neu in ref v0.3.9**: alle 90 I-Profile, 68 Hohlprofile und 22 Winkel gegen unabhängige shapely-Geometrie mit eigener Flächenintegration (A, I, W_pl, Hauptachsen); Stichproben gegen veröffentlichte Tabellenwerte (auch UPN/UPE, I_t, I_w); alle Rechner gegen Python (Klasse mit α/ψ, M–V–N, χ, M_cr auch gegen klassische Kippformel, Anhang B, Schrauben ein-/zweischnittig, Kehlnaht); 13 Seiten mobil
- `test_ref_beispiele.py` (17) — **neu in ref v0.3.10**: Lastkombinationen, Kragarm (numerisch), vier geschweißte Querschnitte gegen shapely + unabhängige Klassifizierung, Zustand II (numpy.roots), Cramer, Gauß (3 Systeme inkl. Zeilentausch, Determinante, singulär)
- `test_size_gleit_schwimm.py` (27) — **neu in size v0.5.14**: Gleiten in 6 Fällen gegen Python; Schwimmen 8 Körper gegen shapely-Querschnitte bzw. Scheibenintegration (brentq), Metazentrum im Mittelpunkt bei Kreis/Kugel, Untergang, Speichern, Bericht
- `test_ref_holz.py` (28) — **neu in ref v0.3.11**: 307 Rechteckquerschnitte (I<sub>t</sub> gegen Reihenlösung und Tabellen-β), Einfeldträger in 4 Varianten, Knicken 3, Kippen 4, Druck unter Winkel 4, Abbrand 3 — alles gegen Python
- `test_ref_stahlbeton.py` (14) — **neu in ref v0.3.12**: hochfester Beton gegen Tab. 3.1, kd-Tafel gegen numerische Integration, Kriechen/Schwinden in 4 Fällen + Nomogramm-Plausibilität, Torsion, Rechenweg in allen 12 Rechnern
- `test_ref_grundbau.py` (21) — **neu in ref v0.3.13**: Steinbrenner gegen Boussinesq-Doppelintegral, Coulomb-K<sub>agh</sub> gegen Gleitkeil-Optimierung (5 Fälle), Mohr-Gerade tangiert beide Kreise, geschichteter Erddruck per Integration, Grundbruch DIN 4017 unabhängig, Konsolidation, Bodenphysik, Plastizität (6 Böden), Sohldruck, Böschung
- `test_ref_wasserbau.py` (39) — **neu in ref v0.3.14**: Stoffwerte gegen Tanaka (ρ), Vogel (μ), Buck (p<sub>D</sub>); Colebrook an 36 Punkten gegen brentq, Swamee-Jain im Gültigkeitsbereich; Pumpe/NPSH, Joukowsky, Entleerung gegen ODE, Grenztiefe = Minimum E(h), Wechselsprung per Stützkraft, Teilfüllung per numerischer Integration, Dupuit, Regen; 17 Seiten Desktop + mobil
- `test_ref_mauerwerk.py` (16) — **neu in ref v0.3.15**: f<sub>k</sub> in 36 Kombinationen, Maßordnung, Knicklänge in 10 Fällen, Wand/Teilfläche/Keller/Schub jeweils gegen Python **und** gegen die Rechenkerne von size; 9 Seiten Desktop + mobil
- `test_ref_baustatik.py` (13) — **neu in ref v0.3.16**: Dreimomentengleichung gegen eigene Balken-FEM (12 Träger), exakte Beiwerte, Laststellungen per Durchprobieren, Bemessung g + q, Steiner gegen shapely und Streifenintegration, Fachwerk gegen Knotengleichgewicht (lstsq), Dreigelenkrahmen gegen Starrkörpergleichgewicht, Kraftgrößenverfahren gegen FEM, Einflusslinien gegen wandernde Last; doppelte Funktionsnamen
- `test_ref_lasten.py` (7) — **neu in ref v0.3.17**: Höhensprung mit allen Begrenzungen, c<sub>pe</sub>-Interpolation (25 Werte), Windbereiche flächentreu, Lastweiterleitung gegen Verträglichkeit der Durchbiegung
- `test_ref_bauphysik.py` (18) — **neu in ref v0.3.18**, ab v0.3.19 mit Flankenübertragung (3 Trennwände gegen Python, Monotonie) und Trittschall-K: U-Wert 4 Bauteile, Temperaturen, Magnus gegen DIN-Tabelle, Taupunkt, Glaser in 5 Aufbauten gegen scipy-ConvexHull (200 Punkte je Schicht) und Verdunstung, Massegesetz, f<sub>0</sub>, Trittschall, Gebäudeklassen
- `test_size_bauphysik.py` (23) — **neu in size v0.5.15**, ab v0.5.16 genauer Flankennachweis = ref: Kerne identisch mit ref, U-Wert (auch überschriebenes λ), Glaser 4 Aufbauten gegen scipy, Luft- und Trittschall, Bericht, Speichern/Laden, Handy
- `test_size_paketC.py` (43) — **neu in size v0.5.22**: alle 8 Modi gegen unabhängige Python-Rechnung (Stütze zweiachsig mit eigener Dehnungsebenen-Iteration, Marcus inkl. Vergleich mit Czerny, Stirnplatte, γ-Verfahren inkl. Grenzfall starr, Blum, Pfahl, Brunnen, Sommer), Abhilfe je Modus, Bericht, Positionen, Englisch
- `test_size_paketB.py` (43) — **neu in size v0.5.21**: alle 8 Modi gegen unabhängige Python-Handrechnung (Brandschutz 5 Fälle, Zugkraftdeckung 2 + Mindestbewehrung, Zugstab 2, Stumpfnaht 2, Querzug 3, Durchbruch 3, Doppelbiegung 2, Ausfachung 5 Fälle), Abhilfe je Modus mit „Übernehmen“, Bericht, Positionen, Englisch
- `test_size_paketA.py` (61) — **neu in size v0.5.20**: alle 11 neuen Modi gegen unabhängige Python-Handrechnung (Torsion 2 Fälle, Stoß 8 Varianten + Querbewehrung, Abbrand 3, Schwingung 2, HYD 3, Zeitsetzung 2 + T<sub>90</sub>, Böschung 3, Druckstoß 2, Pumpe 2, Teilfüllung 3, GK 7 Fälle + Anforderungen), Kernfunktionen identisch mit ref, Abhilfe je Modus mit erwartetem Wert und „Übernehmen“, Bericht, Positionen, Englisch
- `test_size_abhilfe.py` (48) — **neu in size v0.5.19**: 8 Fälle aus allen Bereichen, Eingaben und Ergebnis nach der Suche unverändert, Vorschläge gegen Handrechnung (Holz h/b aus σ = 6M/(bh²), Stahl IPE 360 aus W_pl), „Übernehmen“ erfüllt den Nachweis, Bericht, Englisch, Laufzeit < 3 s
- `test_ref_i18n.py` (21) — seit ref v0.3.20, erweitert in v0.3.21: DE unverändert, Seitenleiste mit allen 132 Themen englisch, alle 10 Fächer ohne deutsche Reste (auch nach Eingaben), kein „DE“-Hinweis mehr, Dezimalpunkt, englische Suche
- `test_ref_i18n_code.py` (8) — **neu in ref v0.3.21**: jeder `tt('…')`-Text und jede kurze `_L`-Vorlage im Code hat eine Übersetzung, Platzhalterzahl stimmt; Stichproben DE/EN (Gebäudeklasse Ein-/Mehrzahl, Holz-Druckstab, Fehlermeldung)
- `test_fres.py` — **neu in size v0.5.23 / ref v0.3.22**: I18N.fr/es vollständig, TTX.fr/es decken TTX.en ab (size und ref), alle 58 size-Nachweise (Oberfläche, Rechenweg, Bericht) und alle 132 ref-Themen (auch nach Eingaben) in EN, FR und ES ohne deutsche Reste (strengeres Wortmuster als die EN-Tests), Dezimalzeichen je Sprache, Suche, DE/EN unverändert
- `test_calc_fres.py` (10) — **neu in calc v0.8.15**: RWT/MSG/Oberfläche FR/ES vollständig, Rechenweg Durchlaufträger ohne deutsche Wörter, alle calc-Systeme, Rechenweg, Theorie-Fenster und Bericht in FR/ES ohne englische Reste, DE-Theoriefenster Rahmen ohne Englisch
- `test_size_traeger_seite.py` (36) — seit size v0.5.24: Seitenansicht Stahlträger je Momentenverlauf (gedrückter Gurt, Nullpunkt, Endmomente, Lastangriff, C₁, L_LT = 0); v0.5.25: Holzbauteil (l_ef wie im Kippnachweis, L_K = 0, ohne M keine Ansicht) und Holz-Beton-Verbund (Verbinderzahl, Einfärbung, F₁); Berichte, EN/FR/ES
- `test_size_import_seite.py` (26) — seit size v0.5.26; v0.5.27: Momentenverlauf aus calc (Einfeld → Gleichlast, Kragarm/Durchlaufträger/Riegel → konstant, Stiel → linear mit ψ, Regeln an Beispielsystemen), Abschnitt markiert; Seitenansicht nach Import aus calc (Einfeldträger, Kragarm, Durchlaufträger, Rahmen-Riegel und -Stiel, Holz), Lager, Lasten, Feld-/Stützmoment, gedrückter Gurt nach Vorzeichen, L_LT = Stützweite, Rückfall nach Änderung, EN/FR/ES
- `test_projekt.py` (32) — seit projekt v0.1.0, v0.1.1: einheitlich „Meine Projekte“ (Startseite, Projektseite, calc, size, EN/FR/ES); Zuordnen, size folgt calc-Quelle, andere Nachweisart ohne Quelle, veraltet/älterer Stand, Neu rechnen über size, Gesamtbericht, Projektdatei, Sprünge calc/size, Löschen, Startseite, EN/FR/ES
- `test_size_i18n.py` (28) — **neu in size v0.5.17**, ab v0.5.18 auch Rechenwege, Abbildungen und Berichte ohne Deutsch, Dezimalpunkt, Berichtsdatum en-GB; I18N.en vollständig, Platzhalter gleich, HTML-Text = I18N.de, TTX ohne Altlasten, alle 58 Nachweise auf Englisch ohne deutsche Reste in der Oberfläche, Fehler-/Positions-/Importmeldungen englisch, DE unverändert
- `test_ref_layout.py` — **neu in ref v0.3.7**, seit v0.3.56 neu geschrieben: Auswahl oben wie calc/size, Themenmenü mit Filter und Akkordeon, „Auf dieser Seite“, Handy, Bausteine `ablauf()` und `eqLine()`

- `test_pruefliste.py` (36) — **neu in ref v0.3.23 / size v0.5.30**: korrigierte Norm-/NA-Werte aus dem Quellenabgleich (C₁ SN003a, β_w, Kippen BSH × 1,4, KLED D, Schnee μ₂, Wind I, Φ₁ mit a/t, Glaser 4108-3:2018, K_ij, Mindestwärmeschutz, Abflussbeiwerte, Durchbruch, Schwingung 2 kN, Pfahl, HYD, Ausfachung NA.C.1, F_C) unabhängig in Python
- `test_rechtliches.py` — neu in v0.3.24/v0.5.31: Rechtsseite DE/EN/FR/ES, Haftungshinweis und Link auf allen Seiten, Hinweis im Bericht, Schriften lokal ohne fremde Anfragen, Normtabellen als Auszug
- `test_projekt_link.py` (8) — neu: „Meine Projekte“ über einen lokalen Webserver mit und ohne projekt.html (Navigation bzw. Hinweis statt 404, DE/EN)

Stand: **2791 Prüfungen** (size v0.7.59: test_pdf und betroffene Tests grün, kein neuer Gesamtlauf; davor: 2788/2788, ref v0.3.88; Gesamtlauf vollständig grün; davor: 2768/2768, ref v0.3.87; Gesamtlauf grün, test_rechenblaetter im zweiten Anlauf; davor: 2764/2764, ref v0.3.86; Gesamtlauf vollständig grün; davor: 2757/2757; calc v0.11.58 · size v0.7.58; Gesamtlauf 2721/2730 mit neun veralteten Erwartungen (Dezimalpunkt) und zwei dadurch abgebrochenen Dateien, danach angepasst und diese sechs Dateien einzeln grün; davor: calc v0.11.57; 2736/2736; Gesamtlauf vollständig grün; davor: calc v0.11.56; 2730/2730; davor: k5/pdf.js · projekt v0.1.47; 2712/2712; Gesamtlauf grün, test_size_i18n und test_stufen erst im zweiten Anlauf (Sprachwechsel bzw. Lager-Kurzfassung unter Last zu früh), einzeln grün — test_stufen einzeln einmal mit der Lager-Kurzfassung zu früh, danach grün; davor: size v0.7.57; 2710/2710; Gesamtlauf vollständig grün; davor: calc v0.11.55 · size v0.7.56; 2684/2684: Gesamtlauf 2680/2684, danach test_design_k5 und test_undo um das Speichern-Symbol in der Kopfzeile ergänzt und einzeln grün; davor: calc v0.11.54 · size v0.7.55; 2682/2682; davor: calc v0.11.53 · size v0.7.54 · ref v0.3.85 · projekt v0.1.46 · rechtliches v0.1.23; Gesamtlauf 2675/2678, danach drei Tests an den Pfad in der Kopfzeile angepasst und einzeln grün; davor: calc v0.11.52 · size v0.7.53 · ref v0.3.84 · projekt v0.1.45 · rechtliches v0.1.22; Gesamtlauf vollständig grün; davor: calc v0.11.51 · size v0.7.52 · ref v0.3.83 · projekt v0.1.44 · rechtliches v0.1.21; Gesamtlauf 2663/2664, danach Reihenfolge der Skript-Tags berichtigt, test_flip und test_menue_baum einzeln grün; davor: calc v0.11.50 · size v0.7.51 · ref v0.3.82 · projekt v0.1.43 · rechtliches v0.1.20; Gesamtlauf vollständig grün; davor: calc v0.11.49; Gesamtlauf vollständig grün; davor: calc v0.11.48 · size v0.7.50 · ref v0.3.81 · projekt v0.1.42; test_design_k5 erst im zweiten Anlauf grün, danach zweimal einzeln grün; davor: calc v0.11.47 · size v0.7.49 · ref v0.3.80 · projekt v0.1.41 · rechtliches v0.1.19; Gesamtlauf vollständig grün; davor: calc v0.11.46 · size v0.7.48; Gesamtlauf vollständig grün; davor: calc v0.11.45 · size v0.7.47; Gesamtlauf 2549/2550, danach test_calc_ux an die eigenständigen Spalten angepasst und einzeln grün; davor: calc v0.11.44 · size v0.7.46; test_rechtliches erst im zweiten Anlauf grün (FR-Prüfung unter Last); davor: size v0.7.45; Gesamtlauf vollständig grün; davor: size v0.7.44; Gesamtlauf vollständig grün; davor: calc v0.11.43; Gesamtlauf vollständig grün; davor: calc v0.11.42 · k5/pdf.js; Gesamtlauf vollständig grün; davor: calc v0.11.41 · projekt v0.1.40; Gesamtlauf vollständig grün; davor: calc v0.11.40 · size v0.7.43 · test_rechenblaetter (Filter nach Neuladen) erst im zweiten Anlauf grün; davor: calc v0.11.39 · Gesamtlauf mit dem strengeren run_all vollständig grün, kein zweiter Anlauf nötig; davor: size v0.7.42 · ref v0.3.79 · projekt v0.1.39; inklusive `test_pdf.py` 10; im Gesamtlauf fiel test_size_stahl einmal mit 3 Prüfungen (Biegeknicken/Interaktion, Werte noch nicht aktualisiert), einzeln zweimal grün; davor: Gesamtlauf vollständig grün; davor: die Läufe vom 10.11. mit 2358–2367 liefen ohne shapely/scipy, dabei übersprang run_all vier Dateien (test_ref_stahl, test_ref_beispiele, test_size_gleit_schwimm, test_ref_baustatik, zusammen 83 Prüfungen) stillschweigend — vor dem Gesamtlauf `pip install --break-system-packages shapely scipy` prüfen; test_calc_ux klappt Balken nur noch auf, wenn er zu ist; davor: Gesamtlauf vollständig grün; davor: inklusive `test_handy_durchklick.py` jetzt 28; davor: Gesamtlauf vollständig grün; davor: im Gesamtlauf fiel test_size_beton2 (2 Ø 20 oben) einmal: das Feld n stand gelegentlich auf „55“, weil direkt nach dem Abwählen von „automatisch“ getippt wurde — der Test prüft und setzt n jetzt nach, danach sechsmal einzeln grün; davor: test_wissen_allgemein eine Prüfung weniger (Kacheln entfallen); davor: inklusive `test_handy_durchklick.py` 24; davor: im Gesamtlauf fiel nur test_size_i18n wegen eines verwaisten Übersetzungsschlüssels (alte NA-Anmerkung), nach dem Entfernen einzeln grün; davor: inklusive `test_solver.py` jetzt 18; im Gesamtlauf waren test_size_beton2 (2 Ø 20 oben) und test_rechtliches (projekt.html FR) unter Last je einmal zu früh, einzeln je zweimal grün; davor: inklusive `test_size_lasche.py` 15, `test_wissen_lasche.py` 9, `test_solver.py` 12; `test_size_ux.py` zählt jetzt 59 Nachweise (2 Prüfungen nach dem neuen Modus angepasst, einzeln grün); davor: inklusive `test_wissen_stahlbeton2.py` 11, `test_wissen_holz2.py` 12, `test_wissen_mauerwerk2.py` 11; `test_sprachdateien.py`: Größengrenze für ref.html auf 1,1 MB angehoben (1 003 851 Byte, Inhalt gewachsen, Übersetzungen weiter ausgelagert); davor: `test_wissen_grundbau2.py` 13, Gesamtlauf vollständig grün; davor: `test_na_grundlage.py` 83; im Gesamtlauf waren test_rechtliches (Rechenblatt-Bericht) und test_vertrauen (Startseite noch englisch) unter Last je einmal zu früh, einzeln je zweimal grün; davor: im Gesamtlauf war test_vertrauen (Startseite noch englisch) einmal zu früh, einzeln zweimal grün; davor: `test_na_grundlage.py` 78 mit allen sechs Ländern; im Gesamtlauf waren test_dunkel (Rechenblätter-Seite) und test_rechenblaetter (Knopf noch nicht da, Datei abgebrochen) unter Last je einmal zu früh, einzeln je zweimal grün; frühere Läufe: im Gesamtlauf waren test_rechtliches (Startseite FR) und test_rechenblaetter (Filter nach Neuladen) unter Last je einmal zu früh, einzeln je dreimal grün; inklusive `test_schnitt_mobil.py` 9; im Gesamtlauf waren test_dunkel, test_calc_bedienung und test_rechenblaetter (EN) unter Last je einmal zu früh, einzeln grün; inklusive `test_na_grundlage.py` 50 mit Österreich und UK; im Gesamtlauf waren test_calc_bedienung (Übergabe calc → size, 2 Prüfungen) und test_rechenblaetter (Sprache ES) unter Last einmal zu früh, einzeln zweimal grün; test_dunkel war im Gesamtlauf einmal auf der Startseite zu früh, einzeln zweimal grün; Mauerwerk-Tests auf NA-Tabellen umgestellt; `test_ref_layout.py` neu geschrieben; test_flip war im Gesamtlauf unter Last einmal 3 px daneben, einzeln grün; inklusive `test_figtop.py` 16, `test_zoomview.py` 19, `test_quer.py` 31; test_rechenblaetter setzt die Sprache der Startseite jetzt auf der Seite selbst; test_knoten verwirft den Arbeitsstand jetzt sicher (siehe unten), Gesamtlauf danach vollständig grün; test_size wartet jetzt wie test_size_stahl auf run(); test_rechtliches war im Gesamtlauf einmal beim Sprachwechsel auf ES zu früh, einzeln zweimal grün; inklusive `test_size_st_erweitert.py` 12; test_size_stahl wartet jetzt nach jeder Eingabe auf run(), unter Last war es zweimal ein Bild zu früh; inklusive `test_toc_marker.py` 11, `test_wissen_allgemein.py` jetzt 26, `test_wissen_lehrbuch.py` 18, `test_rechenblatt_logo.py` 8, `test_integraltafel_figuren.py` 18, `test_rechenweg_kgv.py` 22, `test_wissen_allgemein.py` 20; test_stufen wartet beim Gelenk jetzt bis zu 3 s auf die Kurzfassung, test_ref_wasserbau zählt ohne „Allgemeines“; `test_flip.py` 26 neu geschrieben, `test_ref_spannungsbild.py` 15, `test_rechenblaetter.py` 35, `test_flip.py` 21; die vier Projekt-Testdateien sind entfallen; `test_bewegung.py` 24, `test_design_k5.py`, `test_lagerzeichen.py` 10, `test_federn.py` 19, `test_stufen.py` 24, `test_lastfaelle.py` 29, `test_satteldach.py` 24, `test_knoten.py` 22, `test_projektmodus.py` 33, `test_calc_bedienung.py` 26, `test_rahmen_einheitlich.py` 21, `test_size_design3.py` 12, `test_calc_design2.py` 41, `test_design_kragr.py` 20, `test_bericht_rechenblatt.py` 9, `test_projekt_menue.py` 8, `test_size_plakette.py` 9, `test_startseite_glas.py` 11, `test_dunkel.py` 14, `test_calc_uebung.py` 15, `test_size_uebung.py` 16, `test_sprachdateien.py` 16, `test_skizzen_klarheit.py` 16, `test_marke_muly.py` 24, `test_size_schub.py` 19, `test_size_bauph_plaus.py` 16, `test_size_luftschicht.py` 12 und `test_vertrauen.py` 9 Prüfungen).
Referenzfälle: Rahmen fix/fix h=4 b=5 q=10 → Kopf −14.88, Fuß +7.44, Feld +16.37 · DLT 2×5 m q=10 → 18.75 / 62.5 / 18.75 kN, M_B = −31.25 kNm

---

## Noch offen
1. ~~Bericht nur auf Deutsch~~ erledigt (Bericht in calc folgt der App-Sprache). Bleibt: Balken-Lasten erst ab 0.8.2 gespeichert, ältere Balken-Berichte zeigen „—“ bei den Einwirkungen
2. ~~Mehrsprachigkeit in calc~~ erledigt in v0.8.9 (Schlüssel, Bericht, Sprachwahl). size: vollständig EN seit v0.5.18; ref: vollständig EN seit v0.3.21; size und ref FR/ES seit v0.5.23 / v0.3.22 (Stufe 4 abgeschlossen)
3. ~~Modul-Struktur~~ erledigt in calc v0.11.30/v0.11.31: Rechenkern samt Lastfallüberlagerung in `solver.js`. Bleibt: Rechenweg (Schritt-für-Schritt-Text) und Knotengleichgewicht liegen noch in calc.html
4. ~~Neue Möglichkeiten beim Durchlaufträger~~ erledigt in calc v0.8.6 (Gelenke/EI je Feld beim Einfeldträger wären noch möglich)
5. ~~Riegel-Streckenlast horizontal~~ erledigt in calc v0.8.10 (`rdir` n/h)
7. **ref:** Bodenkennwerte und Sohlwiderstand (halbfest/fest, Ton) gegen Norm prüfen; Stahlbeton weiter: Durchstanzen als Thema (size kann es schon), schiefe Biegung bei Stützen, Kriechen (K_φ); Torsion als size-Modus seit v0.5.20
6. ~~Unbestimmtheits-Info und Meldungen in FR/ES nur Englisch~~ erledigt in calc v0.8.15 (dazu Rechenweg FR/ES)
8. ~~Schweißverbindungen~~ erledigt in size v0.7.0 (Kehlnähte), Stumpfnaht als eigener Modus, Laschenstoß (geschraubt) seit size v0.7.34; Übersetzung von size/ref erledigt.
