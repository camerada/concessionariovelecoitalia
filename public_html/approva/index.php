<?php
/**
 * Pagina di conferma delle proposte dell'agente SEO.
 *
 * Non collegata da nessuna parte, noindex. Due passi:
 *   1. GET  — rimostra la proposta e mostra i due pulsanti, si' e no. Non scrive niente,
 *             perche' i programmi di posta aprono i link da soli: un clic solo non deve
 *             approvare nulla. La scelta si fa qui, non nell'indirizzo dell'email.
 *   2. POST — registra la risposta, e il gettone diventa inutilizzabile.
 *
 * Il gettone in chiaro non e' mai salvato: i file si chiamano con il suo sha256.
 * Il verbale va fuori da public_html; dentro resta solo il segnale che l'agente rilegge.
 */
declare(strict_types=1);

header('X-Robots-Tag: noindex, nofollow', true);
header('Content-Type: text/html; charset=utf-8');
header('Referrer-Policy: no-referrer');

const CARTELLA_APERTE = __DIR__ . '/aperte';
const CARTELLA_ESITI  = __DIR__ . '/esiti';
// fuori dal sito: public_html/approva -> public_html -> domains/<dominio>/approvazioni
const CARTELLA_VERBALI = __DIR__ . '/../../approvazioni';

/** Scappa per l'HTML: tutto quello che arriva da fuori passa di qui. */
function e(?string $t): string {
    return htmlspecialchars((string)$t, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
}

function pagina(string $titolo, string $corpo, int $codice = 200): void {
    http_response_code($codice);
    echo '<!doctype html><html lang="it"><head><meta charset="utf-8">',
         '<meta name="viewport" content="width=device-width,initial-scale=1">',
         '<meta name="robots" content="noindex,nofollow">',
         '<title>', e($titolo), '</title><style>',
         'body{margin:0;background:#f4f6f5;color:#1b2b28;',
         'font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;}',
         '.f{max-width:640px;margin:0 auto;padding:28px 16px;}',
         '.c{background:#fff;border:1px solid #dfe5e3;border-radius:10px;padding:22px;}',
         'h1{font-size:22px;margin:0 0 14px;}',
         '.q{background:#f4f6f5;border-left:3px solid #1b6b4f;border-radius:0 6px 6px 0;',
         'padding:12px 14px;font-size:17px;line-height:1.6;margin:0 0 16px;}',
         '.m{font-size:13px;color:#5b6b67;line-height:1.6;}',
         'button{font:inherit;font-size:16px;font-weight:600;color:#fff;border:0;',
         'border-radius:8px;padding:14px 26px;cursor:pointer;margin:0 10px 10px 0;}',
         '.si{background:#1b6b4f;} .no{background:#5b6b67;}',
         'code{font-size:12px;word-break:break-all;}',
         '</style></head><body><div class="f"><div class="c">', $corpo, '</div></div></body></html>';
    exit;
}

/** La proposta aperta che corrisponde a questo gettone, o null. */
function proposta_aperta(string $gettone): ?array {
    if ($gettone === '' || !preg_match('/^[a-f0-9]{8,64}$/', $gettone)) {
        return null;
    }
    $impronta = hash('sha256', $gettone);
    $file = CARTELLA_APERTE . '/' . $impronta . '.json';
    if (!is_file($file)) {
        return null;
    }
    $dati = json_decode((string)file_get_contents($file), true);
    if (!is_array($dati)) {
        return null;
    }
    $dati['_impronta_gettone'] = $impronta;
    $dati['_file'] = $file;
    return $dati;
}

function scaduta(array $p): bool {
    return isset($p['scadenza']) && date('Y-m-d') > (string)$p['scadenza'];
}

$gettone = isset($_REQUEST['g']) ? (string)$_REQUEST['g'] : '';

$p = proposta_aperta($gettone);
if ($p === null) {
    pagina('Proposta non piu\' aperta',
        '<h1>Questa proposta non &egrave; pi&ugrave; aperta</h1>'
        . '<p class="m">Il collegamento &egrave; gi&agrave; stato usato, oppure &egrave; '
        . 'scaduto, oppure non &egrave; valido. Non &egrave; stato cambiato niente. '
        . 'La prossima email ti riporter&agrave; le proposte ancora in piedi.</p>', 410);
}
if (scaduta($p)) {
    pagina('Proposta scaduta',
        '<h1>Questa proposta &egrave; scaduta</h1>'
        . '<p class="m">Era valida fino al ' . e((string)$p['scadenza'])
        . '. Non &egrave; stato cambiato niente: se ti serve ancora, te la ripropongo.</p>', 410);
}

// -------------------------------------------------- passo 2: la conferma vera
$scelta = ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['r']))
    ? (string)$_POST['r'] : '';
// vale solo 'si' o 'no' esatti: se la scelta manca non si scrive niente e si rimostra la pagina
if ($scelta === 'si' || $scelta === 'no') {
    $risposta = $scelta;
    $quando = date('c');
    $verbale = [
        'ident'     => (string)($p['ident'] ?? ''),
        'impronta'  => (string)($p['impronta'] ?? ''),
        'risposta'  => $risposta,
        'quando'    => $quando,
        'scadenza'  => (string)($p['scadenza'] ?? ''),
        'query'     => (string)($p['query'] ?? ''),
        'pagina'    => (string)($p['pagina'] ?? ''),
        'testo'     => (string)($p['testo'] ?? ''),
        'da'        => (string)($_SERVER['REMOTE_ADDR'] ?? ''),
        'programma' => substr((string)($_SERVER['HTTP_USER_AGENT'] ?? ''), 0, 200),
    ];

    // il verbale completo, fuori dal sito: non e' raggiungibile dal web
    @mkdir(CARTELLA_VERBALI, 0750, true);
    @file_put_contents(
        CARTELLA_VERBALI . '/' . preg_replace('/[^A-Za-z0-9._-]/', '', (string)$p['ident'])
            . '-' . date('Ymd-His') . '.json',
        json_encode($verbale, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES)
    );

    // il segnale che l'agente rilegge: solo quello che gli serve, senza il gettone
    $segnale = [
        'ident'    => $verbale['ident'],
        'impronta' => $verbale['impronta'],
        'risposta' => $risposta,
        'quando'   => substr($quando, 0, 10),
    ];
    @file_put_contents(
        CARTELLA_ESITI . '/' . $p['_impronta_gettone'] . '.json',
        json_encode($segnale, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES)
    );

    // il gettone e' usa-e-getta: tolto il file, il collegamento non vale piu'
    @unlink($p['_file']);

    if ($risposta === 'si') {
        pagina('Approvata', '<h1>Approvata</h1><p class="m">La metto online al prossimo giro, '
            . 'domattina alle 7. Poi avviso i motori di ricerca e te lo scrivo nel resoconto. '
            . 'Se nel frattempo la pagina &egrave; stata cambiata a mano, non la sovrascrivo e '
            . 'te lo dico.</p>');
    }
    pagina('Scartata', '<h1>Va bene, lascio stare</h1><p class="m">Non la faccio, e non te la '
        . 'ripropongo pi&ugrave;.</p>');
}

// -------------------------------------------------- passo 1: rimostra e chiedi conferma
$frase = trim(html_entity_decode(strip_tags((string)($p['testo'] ?? '')), ENT_QUOTES, 'UTF-8'));

pagina('Confermi?',
    '<h1>Confermi?</h1>'
    . '<p class="m">' . e((string)($p['cosa_fa'] ?? 'Modifica la pagina.')) . '<br>'
    . 'Pagina: <code>' . e((string)($p['pagina'] ?? '')) . '</code><br>'
    . 'Per la ricerca &laquo;' . e((string)($p['query'] ?? '')) . '&raquo;, '
    . e((string)($p['impressioni'] ?? 0)) . ' impressioni in posizione '
    . e(str_replace('.', ',', (string)($p['posizione'] ?? 0))) . '.</p>'
    . '<p class="m">Quello che si legger&agrave; sulla pagina:</p>'
    . '<p class="q">' . e($frase) . '</p>'
    . '<form method="post">'
    . '<input type="hidden" name="g" value="' . e($gettone) . '">'
    . '<button class="si" type="submit" name="r" value="si">'
    . 'S&igrave;, aggiungila alla pagina</button>'
    . '<button class="no" type="submit" name="r" value="no">No, non la voglio</button>'
    . '</form>'
    . '<p class="m" style="margin-top:16px;">Finch&eacute; non premi uno dei due pulsanti qui '
    . 'sopra non cambia niente: il collegamento dell\'email da solo non approva nulla.</p>');
