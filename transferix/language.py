from flask import request
from markupsafe import escape, Markup

CODES = {
    '[p]': '</p><p>',
    '[em]': '<em>',
    '[/em]': '</em>',
}


def codes(text: str) -> str:
    out = str(escape(text))
    for code, html in CODES.items():
        out = out.replace(code, html)
    return Markup(out)


def get_lang() -> str:
    selected = request.accept_languages.best_match(TRANS.keys())
    if selected:
        return selected
    return 'en'


def _(msg: str) -> str:
    return TRANS[get_lang()].get(msg, msg)


TRANS = {
    'en': {
        'already revealed': 'This secret has already been '
                            'revealed.[p]If you are the recipient '
                            'of this secret, but haven\'t revealed it, '
                            'you should inform the creator of the '
                            'secret about a potential security '
                            'breach.',
        'already stored': 'The secret has already been stored.[p]'
                          'If you did not store it, but you are '
                          'supposed to store it, you should inform the '
                          'creator of the link about potential malicious '
                          'secret data.',
        'autoreload': 'Auto reload every 5s',
        'clip': 'Copy to clipboard',
        'create link': 'Create link',
        'download?': 'Download this secret?',
        'download!': 'Download the secret',
        'download done': 'File retrieved',
        'empty secret': 'The secret is empty. Please insert the desired secret data.',
        'error': 'Error',
        'filename not printable': 'Non-printable characters in filename.',
        'footer desc': 'This service is intended for the one-time transfer of confidential information,'
                       ' such as passwords, API keys, or configuration files containing sensitive data.'
                       ' Entered data is stored encrypted on the server and can [em]only[/em] be'
                       ' retrieved [em]once[/em] using the key provided in the link.'
                       ' The data is deleted immediately upon retrieval.',
        'go to receive': 'Receive the secret',
        'invalid key': 'Invalid key',
        'invalid parameters': 'Your request contains invalid parameters or parameter combinations.',
        'invalid secret token': 'Invalid token',
        'invalid sid': 'Invalid secret ID',
        'new secret': 'Check and correct the key. '
                      'Alternatively you can create a new secret and send the new link to the other side.',
        'no secret stored': 'The request seems to be valid, but there is no secret available.',
        'only once': 'You can only do this once.',
        'or': 'or',
        'request': 'Request a secret',
        'request desc': 'Give the Request-Link (validity 7 days) below to someone you want '
                        'to retrieve a secret from. Afterwards push "Receive the secret" to wait for the secret.',
        'request secret stored': 'Secret stored',
        'request secret stored desc': 'The requested secret can now be revealed on the other side.',
        'reveal!': 'Reveal the secret',
        'reveal?': 'Reveal this secret?',
        'secret': 'Secret',
        'share new secret': 'Share a new secret',
        'share new file': 'Share a new file',
        'share this': 'Share this link',
        'share this desc': 'Send this link to someone else. [em]It will '
                           'be valid for 7 days.[/em]',
        'source code': 'Link to source code',
        'title': 'Share a secret',
        'unauthenticated': 'Authentication required.',
        'unknown error': 'Unknown error.',
        'waiting for secret': 'Waiting for secret',
        'waiting for secret desc': 'The other side has not entered the secret yet.',
        'welcome alternative': 'Alternatively, you can',
        'welcome alternative file': 'upload a file',
        'welcome alternative text': 'use plain text',
        'welcome desc': 'Enter your text into the box below. Once you '
                        'hit the button, you will get a link that you '
                        'can send to someone else. That link can only '
                        'be used once.',
        'welcome maybe request': 'request a secret',
        'welcome file': 'Select the file to upload below. Once you hit '
                        'the button, you will get a link that you can '
                        'send to someone else. That link can only be '
                        'used once.',
        'welcome file max': 'Maximum allowed size',
        'writing file failed': 'Failed to write file.',
        'wrong key': 'Wrong key. Secret has been destroyed.',
        'wrong state': 'Your request is in the wrong state.',
        'your secret': 'Here’s your secret. It is no longer accessible '
                       'through the link, so copy it [em]now[/em].',
    },
    'de': {
        'already revealed': 'Die vertraulichen Daten wurden bereits '
                            'abgerufen.[p]Falls Sie Empfänger*in '
                            'der Daten sind, diese aber nicht selbst '
                            'abgerufen haben, sollten Sie die '
                            'Versender*in über die potentielle '
                            'Kompromittierung informieren.',
        'already stored': 'Die vertraulichen Daten wurden bereits '
                          'gespeichert.[p]Falls Sie die Daten nicht '
                          'gespeichert haben, dies jedoch hätten tun sollen, '
                          'informieren Sie die Ersteller*in des Links '
                          'über möglicherweise schadhafte vertrauliche Daten.',
        'autoreload': 'Automatisch alle 5s neu laden',
        'clip': 'In die Zwischenablage kopieren',
        'create link': 'Link erzeugen',
        'download?': 'Vertrauliche Daten herunterladen?',
        'download!': 'Vertrauliche Daten herunterladen',
        'download done': 'Bereits heruntergeladen',
        'empty secret': 'Keine vertraulichen Daten erfasst. Bitte geben Sie die gewünschten vertraulichen Daten ein.',
        'error': 'Fehler',
        'filename not printable': 'Der Dateiname enthält ungültige Zeichen.',
        'footer desc': 'Dieser Dienst ist zur einmaligen Übertragung von vertraulichen Informationen gedacht,'
                       ' wie beispielsweise Passwörter, API-Schlüssel oder Konfigurationsdateien, die sensible'
                       ' Daten enthalten. Eingegebene Daten sind auf dem Server verschlüsselt gespeichert und können'
                       ' [em]nur[/em] mit dem im Link enthaltenen Schlüssel und [em]einmalig[/em] abgerufen werden.'
                       ' Bei Abruf werden die Daten sofort gelöscht.',
        'go to receive': 'Vertrauliche Daten erhalten',
        'invalid key': 'Ungültiger Schlüssel',
        'invalid parameters': 'Ihre Anfrage enthält ungültige Parameter oder Parameterkombinationen.',
        'invalid secret token': 'Ungültiger Token',
        'invalid sid': 'Ungültige Secret ID',
        'new secret': 'Bitte prüfen Sie den Schlüssel. '
                      'Alternativ können Sie ein neues Geheimnis für vertrauliche Daten generieren '
                      'und den neuen Link an die andere Seite senden.',
        'no secret stored': 'Ihre Anfrage erscheint gültig, aber es sind keine vertraulichen Daten dafür verfügbar.',
        'only once': 'Sie können diesen Vorgang nur [em]einmalig[/em] '
                     'durchführen.',
        'or': 'oder',
        'request': 'Vertrauliche Daten anfordern',
        'request desc': 'Geben Sie den untenstehenden Request-Link (7 Tage gültig) an die Person weiter,'
                        ' von der sie vertrauliche Daten erhalten möchten.'
                        ' Drücken Sie danach auf "Vertrauliche Daten erhalten".',
        'request secret stored': 'Vertrauliche Daten gespeichert',
        'request secret stored desc': 'Die vertraulichen Daten können nun auf der anderen Seite abgerufen werden.',
        'reveal!': 'Vertrauliche Daten anzeigen',
        'reveal?': 'Vertrauliche Daten anzeigen?',
        'secret': 'Vertrauliche Daten',
        'share new secret': 'Neue vertrauliche Daten',
        'share new file': 'Neue vertrauliche Datei hochladen',
        'share this': 'Geben Sie diesen Link weiter',
        'share this desc': 'Geben Sie den folgenden Link weiter. [em]Er '
                           'ist nur für 7 Tage gültig.[/em]',
        'source code': 'Link zum Quellcode',
        'title': 'Vertrauliche Daten weitergeben',
        'unauthenticated': 'Authentifizierung erforderlich.',
        'unknown error': 'Unbekannter Fehler.',
        'waiting for secret': 'Warte auf vertrauliche Informationen',
        'waiting for secret desc': 'Bisher wurden auf der anderen Seite noch keine vertraulichen Informationen eingegeben.',
        'welcome alternative': 'Alternativ können Sie',
        'welcome alternative file': 'eine Datei hochladen',
        'welcome alternative text': 'einfachen Text verwenden',
        'welcome desc': 'Geben Sie Ihre vertraulichen Daten in die '
                        'Textbox unten ein. Sobald Sie den Knopf '
                        'betätigen, erhalten Sie einen Link, den Sie '
                        'weitergeben können. Dieser Link kann nur ein '
                        'einziges Mal abgerufen werden.',
        'welcome maybe request': 'vertrauliche Daten anfordern',
        'welcome file': 'Wählen Sie die hochzuladende Datei aus. Sobald '
                        'Sie den Knopf betätigen, erhalten Sie einen '
                        'Link, den Sie weitergeben können. Dieser Link '
                        'kann nur ein einziges Mal abgerufen werden.',
        'welcome file max': 'Maximal erlaubte Größe',
        'writing file failed': 'Schreiben der Datei fehlgeschlagen.',
        'wrong key': 'Falscher Schlüssel. Daten wurden gelöscht.',
        'wrong state': 'Ihre Anfrage befindet sich im falschen Status.',
        'your secret': 'Untenstehend finden Sie die angefragten '
                       'vertraulichen Daten. Von nun an ist es nicht '
                       'mehr möglich, diesen Link zu verwenden. Sie '
                       'sollten die Daten also [em]jetzt[/em] sichern.',
    },
}
