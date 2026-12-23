# Erzeugt die HTML-Seiten mit gemeinsamem Kopf und Fuß.
STAND = "23. Dezember 2026"
MAIL = "mindo.app@web.de"
NAV = '<nav><a href="index.html">Start</a><a href="support.html">Hilfe</a><a href="datenschutz.html">Datenschutz</a><a href="nutzungsbedingungen.html">Nutzungsbedingungen</a><a href="impressum.html">Impressum</a></nav>'

def page(name, title, body):
    html = f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} – MINDO</title>
<link rel="stylesheet" href="style.css"></head>
<body><main>
<header><strong>MINDO</strong>{NAV}</header>
{body}
<footer>MINDO · Mathias Georg Weiglein · <a href="mailto:{MAIL}">{MAIL}</a></footer>
</main></body></html>
"""
    open(name, "w", encoding="utf-8").write(html)

page("index.html", "Start", f"""
<h1>MINDO</h1>
<p>Dein Assistent für den Alltag mit ADHS: Aufgaben, Einkäufe, Erinnerungen und Fokus – einfach per Chat oder Sprache.</p>
<p>Fragen? Schreib uns: <a href="mailto:{MAIL}">{MAIL}</a></p>
""")

page("support.html", "Hilfe", f"""
<h1>Hilfe &amp; Kontakt</h1>
<p>Du hast eine Frage, ein Problem oder eine Idee? Schreib uns eine E-Mail an <a href="mailto:{MAIL}">{MAIL}</a>. Wir antworten in der Regel innerhalb von zwei Werktagen.</p>
<h2>Wie kündige ich mein Abo?</h2>
<p>Abos laufen über Apple. Öffne auf deinem iPhone <em>Einstellungen → [dein Name] → Abonnements → MINDO</em> und tippe auf „Abo kündigen“. Du kannst MINDO bis zum Ende des bezahlten Zeitraums weiter nutzen.</p>
<h2>Neues iPhone – wie bekomme ich mein Abo zurück?</h2>
<p>Öffne in MINDO <em>Profil → Abo</em> und tippe auf „Käufe wiederherstellen“. Melde dich dafür mit derselben Apple-ID an, mit der du gekauft hast.</p>
<h2>Kostet die Probezeit etwas?</h2>
<p>Nein. Die 14 Tage Probezeit sind kostenlos und enden von selbst. Es wird nichts automatisch abgebucht. Ein Abo beginnt nur, wenn du es selbst abschließt.</p>
<h2>Wo liegen meine Daten?</h2>
<p>Deine Aufgaben, Listen, Orte und Notizen liegen nur auf deinem iPhone. Mehr dazu in der <a href="datenschutz.html">Datenschutzerklärung</a>.</p>
<h2>Rückerstattung</h2>
<p>Rückerstattungen für Käufe im App Store bearbeitet Apple: <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</p>
""")

page("impressum.html", "Impressum", f"""
<h1>Impressum</h1>
<p class="muted">Angaben gemäß § 5 Digitale-Dienste-Gesetz (DDG)</p>
<p>Mathias Georg Weiglein<br>Rheindorfer Str. 107<br>53225 Bonn<br>Deutschland</p>
<h2>Kontakt</h2>
<p>E-Mail: <a href="mailto:{MAIL}">{MAIL}</a></p>
<h2>Verantwortlich für den Inhalt</h2>
<p>Mathias Georg Weiglein, Anschrift wie oben.</p>
<h2>Verbraucherstreitbeilegung</h2>
<p>Wir sind nicht bereit und nicht verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>
""")

page("datenschutz.html", "Datenschutzerklärung", f"""
<h1>Datenschutzerklärung</h1>
<p class="muted">Stand: {STAND}</p>
<p>Uns ist wichtig, dass du verstehst, was mit deinen Daten passiert. Kurz gesagt: <strong>Deine Aufgaben, Listen, Orte und Notizen bleiben auf deinem iPhone.</strong> Nur was du MINDO im Chat schreibst oder als Foto schickst, geht kurz an unseren Server und an eine KI, damit du eine Antwort bekommst. Wir zeigen <strong>keine</strong> Werbung und verkaufen <strong>keine</strong> Daten.</p>

<h2>1. Verantwortlicher</h2>
<p>Mathias Georg Weiglein, Rheindorfer Str. 107, 53225 Bonn, Deutschland<br>E-Mail: <a href="mailto:{MAIL}">{MAIL}</a></p>

<h2>2. Daten, die nur auf deinem iPhone liegen</h2>
<p>Aufgaben, Termine, Einkaufs- und andere Listen, gespeicherte Orte, Routinen, Rezepte, Vorräte, Verträge, Geburtstage und Einstellungen werden nur lokal auf deinem Gerät gespeichert. Das gilt auch für dein <strong>Essenstagebuch</strong> (Mahlzeiten, kcal, Eiweiß), deine <strong>getrunkene Wassermenge</strong>, dein <strong>Körpergewicht</strong> und die Angaben für dein Trinkziel (Gewicht, Alter, Bewegung) sowie deinen <strong>Trainingsfortschritt</strong>. Diese Angaben können Gesundheitsdaten sein; sie verlassen dein iPhone nicht. Wir haben darauf keinen Zugriff. Wenn du die App löschst, sind diese Daten weg.</p>
<p>Wenn du in der App eine <strong>Datensicherung</strong> erstellst, entsteht eine Datei mit diesen Einträgen. Wohin du sie speicherst oder schickst, entscheidest du selbst.</p>

<h2>3. Chat und KI-Funktionen</h2>
<p>Wenn du MINDO etwas schreibst oder sagst, schickt die App deine Nachricht zusammen mit dem nötigen Zusammenhang (z. B. den bisherigen Nachrichten dieses Gesprächs, deiner Einkaufsliste, offenen Aufgaben, Namen deiner gespeicherten Orte, Datum und Uhrzeit) an unseren Server. Der Server leitet sie an den KI-Dienst von OpenAI weiter und schickt die Antwort zurück. Dasselbe gilt für Fotos von Briefen oder Rechnungen, für Fokus-Schritte, Lern- und Trainingspläne.</p>
<p><strong>Essen &amp; Trinken:</strong> Wenn du bei einem Essen auf „Nährwerte nachschauen“ tippst, schickt die App nur den eingegebenen Text (z. B. „3 Eier“) an unseren Server und an OpenAI, um kcal und Eiweiß zu schätzen. Wenn du dein Essen fotografierst, wird das Foto auf demselben Weg geschickt, um das Gericht zu erkennen. Mehr nicht: Dein Gewicht, dein Essenstagebuch und deine Wassermenge werden dabei nicht übertragen.</p>
<p>Wir speichern deine Nachrichten und Fotos auf unserem Server nicht. OpenAI verarbeitet sie in unserem Auftrag, nutzt sie laut eigenen Angaben nicht zum Training seiner Modelle und speichert sie höchstens bis zu 30 Tage zur Missbrauchserkennung.</p>
<p>Bitte schreib MINDO keine besonders sensiblen Angaben, die für deine Frage nicht nötig sind (z. B. Gesundheitsdaten, Passwörter, Kontonummern). Wenn du es doch tust, verarbeiten wir sie nur, um dir zu antworten.</p>
<p>Rechtsgrundlage: Art. 6 Abs. 1 lit. b DSGVO (Erfüllung des Nutzungsvertrags).</p>

<h2>4. Anonymes Konto und Nutzungszähler</h2>
<p>Beim ersten Start legt die App automatisch ein anonymes Konto an – ohne Name, E-Mail oder Telefonnummer. Es besteht aus einer zufälligen Kennung. Damit zählt unser Server, wie viele KI-Anfragen pro Tag gestellt werden (für die Tagesgrenzen der Abo-Stufen und zum Schutz vor Missbrauch), und erkennt, ob ein Abo oder eine Freischaltung besteht. Die Zähler löschen wir nach 30 Tagen. Wie bei jedem Server werden technisch auch die IP-Adresse und der Zeitpunkt der Anfrage verarbeitet.</p>
<p>Dienstleister: Supabase Inc. (Server und Datenbank), Die Datenbank liegt in der EU (Irland). Die Server-Funktion, die Anfragen weiterleitet, kann in einem Rechenzentrum in der Nähe deines Standorts ausgeführt werden.</p>
<p>Rechtsgrundlage: Art. 6 Abs. 1 lit. b und f DSGVO (Vertrag, berechtigtes Interesse an einem sicheren und bezahlbaren Betrieb).</p>

<h2>5. Abos und Käufe</h2>
<p>Abos kaufst du über den App Store von Apple. Die Zahlung wickelt Apple ab; wir erhalten keine Zahlungsdaten. Damit die App und unser Server wissen, welches Abo du hast, nutzen wir RevenueCat Inc. (USA). RevenueCat erhält dafür die anonyme Kennung deines Kontos sowie Kaufinformationen von Apple (z. B. gekauftes Produkt, Laufzeit, Land, Preis) und Geräteangaben wie Modell und Systemversion.</p>
<p>Rechtsgrundlage: Art. 6 Abs. 1 lit. b DSGVO.</p>

<h2>6. Berechtigungen auf dem iPhone</h2>
<ul>
<li><strong>Standort:</strong> für Orts-Erinnerungen und die Supermarkt-Erinnerung. Die Auswertung passiert auf deinem iPhone; dein Standort wird nicht an uns geschickt. Für die Suche nach Supermärkten in der Nähe nutzt die App den Kartendienst von Apple.</li>
<li><strong>Mikrofon und Spracherkennung:</strong> damit du mit MINDO sprechen kannst. Die Umwandlung von Sprache in Text übernimmt Apple. Der erkannte Text wird wie eine Chat-Nachricht behandelt (siehe 3).</li>
<li><strong>Kamera und Fotos:</strong> nur wenn du einen Brief, eine Rechnung oder dein Essen fotografierst oder ein Foto auswählst (siehe 3).</li>
<li><strong>Mitteilungen:</strong> für deine Erinnerungen. Sie werden auf deinem iPhone geplant.</li>
</ul>
<p>Alle Berechtigungen kannst du jederzeit in den iPhone-Einstellungen ändern.</p>

<h2>7. Übungsbilder</h2>
<p>Bilder zu Übungen im Trainingsplan lädt die App von GitHub (GitHub Inc., USA). Dabei wird technisch deine IP-Adresse übertragen. Rechtsgrundlage: Art. 6 Abs. 1 lit. f DSGVO.</p>

<h2>8. Absturzberichte</h2>
<p>Wenn die App abstürzt oder ein technischer Fehler auftritt, schickt sie automatisch einen Fehlerbericht an Sentry (Functional Software Inc., USA). Die Daten werden in der EU (Frankfurt) gespeichert. Der Bericht enthält nur technische Angaben: Art des Fehlers, Stelle im Programmcode, die zuletzt geöffneten Bildschirme der App, Gerätemodell, iOS-Version, App-Version und eine zufällige Kennung der Installation. Deine IP-Adresse und dein Standort werden <strong>nicht</strong> gespeichert. Es werden <strong>keine</strong> Bildschirmfotos und <strong>keine</strong> Inhalte wie Nachrichten, Aufgaben oder Listen übertragen.</p>
<p>Zweck: Fehler finden und beheben, damit MINDO zuverlässig läuft. Rechtsgrundlage: Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse an einer stabilen App). Die Berichte werden nach spätestens 90 Tagen gelöscht.</p>

<h2>9. Übermittlung in die USA</h2>
<p>OpenAI, RevenueCat, Supabase, Sentry und GitHub haben ihren Sitz in den USA. Die Übermittlung stützt sich auf das EU-US Data Privacy Framework, soweit der Anbieter daran teilnimmt, und/oder auf die Standardvertragsklauseln der EU-Kommission (Art. 46 DSGVO).</p>

<h2>10. Kein Tracking, keine Werbung</h2>
<p>MINDO enthält <strong>keine</strong> Werbung und <strong>keine</strong> Analyse- oder Tracking-Werkzeuge (die Absturzberichte aus Punkt 8 dienen nur der Fehlerbehebung). Wir erstellen <strong>keine</strong> Profile und verkaufen <strong>keine</strong> Daten.</p>

<h2>11. Deine Rechte</h2>
<p>Du hast das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch (Art. 15–21 DSGVO). Schreib uns dafür an <a href="mailto:{MAIL}">{MAIL}</a>. Weil wir dein anonymes Konto keiner Person zuordnen können, hilft uns dabei deine Nutzer-ID. Du findest sie in der App unter <em>Profil → Abo</em> ganz unten: Tippe auf „Nutzer-ID kopieren“ und füge sie in deine E-Mail ein.</p>
<p>Du kannst dein Konto und alle Daten auch selbst löschen: in der App unter <em>Profil → Daten &amp; Hilfe → Konto &amp; Daten löschen</em>. Dabei werden dein anonymes Konto und dein Nutzungszähler auf unserem Server sowie alle Daten auf deinem iPhone gelöscht. Ein Abo kündigst du getrennt davon in den Einstellungen deines iPhones.</p>
<p>Du kannst dich außerdem bei einer Datenschutz-Aufsichtsbehörde beschweren, z. B. bei der Landesbeauftragten für Datenschutz und Informationsfreiheit Nordrhein-Westfalen.</p>

<h2>12. Kinder</h2>
<p>MINDO richtet sich an Menschen ab 16 Jahren.</p>

<h2>13. Änderungen</h2>
<p>Wenn sich die App ändert, passen wir diese Erklärung an. Es gilt die hier veröffentlichte Fassung.</p>
""")

page("nutzungsbedingungen.html", "Nutzungsbedingungen", f"""
<h1>Nutzungsbedingungen</h1>
<p class="muted">Stand: {STAND}</p>

<h2>1. Anbieter</h2>
<p>MINDO wird angeboten von Mathias Georg Weiglein, Rheindorfer Str. 107, 53225 Bonn (siehe <a href="impressum.html">Impressum</a>). Ergänzend gilt der Endbenutzer-Lizenzvertrag von Apple (<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Standard EULA</a>).</p>

<h2>2. Was MINDO ist – und was nicht</h2>
<p>MINDO ist ein digitaler Alltags-Assistent, der beim Organisieren hilft. MINDO ist <strong>kein Medizinprodukt</strong> und ersetzt keine ärztliche, psychotherapeutische, rechtliche oder finanzielle Beratung. Antworten der KI können unvollständig oder falsch sein. Prüfe wichtige Angaben (z. B. Fristen aus Briefen, Termine, Beträge) bitte selbst.</p>

<h2>3. Probezeit</h2>
<p>Neue Nutzer können MINDO 14 Tage lang kostenlos mit allen Premium-Funktionen testen. Die Probezeit endet automatisch. Es entstehen keine Kosten und es wird nichts automatisch abgebucht. Danach kannst du MINDO kostenlos in der Gratis-Stufe weiter nutzen oder ein Abo abschließen.</p>

<h2>4. Abos</h2>
<p>MINDO Plus und MINDO Premium gibt es als Monats- oder Jahresabo. Der Kauf erfolgt über den App Store; es gelten die Bedingungen von Apple. Das Abo verlängert sich automatisch um die gleiche Laufzeit, wenn du es nicht mindestens 24 Stunden vor Ablauf in den Einstellungen deines iPhones kündigst (<em>Einstellungen → [dein Name] → Abonnements</em>). Die Zahlung wird bei Bestätigung des Kaufs über deine Apple-ID abgerechnet. Rückerstattungen bearbeitet Apple.</p>

<h2>5. Faire Nutzung</h2>
<p>Die Zahl der KI-Nachrichten pro Tag ist je nach Stufe begrenzt (Gratis 5, Plus 15, Premium bis zu 300). Bitte nutze MINDO nur für dich persönlich und nicht automatisiert. Bei Missbrauch dürfen wir den Zugang einschränken.</p>

<h2>6. Deine Daten</h2>
<p>Deine Einträge liegen nur auf deinem iPhone (siehe <a href="datenschutz.html">Datenschutzerklärung</a>). Wenn du die App löschst oder das Gerät verlierst, können sie verloren gehen.</p>

<h2>7. Haftung</h2>
<p>Wir haften unbeschränkt bei Vorsatz und grober Fahrlässigkeit sowie bei Verletzung von Leben, Körper oder Gesundheit. Bei leichter Fahrlässigkeit haften wir nur bei Verletzung wesentlicher Vertragspflichten und begrenzt auf den typischen, vorhersehbaren Schaden. Die Haftung nach dem Produkthaftungsgesetz bleibt unberührt.</p>

<h2>8. Änderungen</h2>
<p>Wir können diese Bedingungen anpassen, wenn sich die App oder die Rechtslage ändert. Über wesentliche Änderungen informieren wir in der App.</p>

<h2>9. Schlussbestimmungen</h2>
<p>Es gilt deutsches Recht. Zwingende Verbraucherschutzvorschriften deines Wohnsitzlandes bleiben unberührt.</p>
""")
print("fertig")
