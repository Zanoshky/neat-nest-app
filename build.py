"""Builds the guide pages in docs/ from the bodies below, so they share one head, bar and footer, writes docs/style.css
from src/tokens.css (the shared Zanoshky Standard tokens) and src/style.css, and refuses any dash used as punctuation
or any local file a page names that is not there. python3 build.py"""
import pathlib, re, sys

HERE = pathlib.Path(__file__).parent
ROOT = HERE / 'docs'
PLAY = 'https://play.google.com/store/apps/details?id=com.zanoshky.neatnest&amp;referrer=utm_source%3Dguide%26utm_medium%3Ddocs%26utm_campaign%3Dneat-nest-2026-11'
REPO = 'https://github.com/Zanoshky/neat-nest-app'
PAGES = [('index.html', 'Home'), ('guide.html', 'Guide'), ('faq.html', 'Questions'), ('report.html', 'Report a bug')]
EXTRA = [('changelog.html', "What's new", "Every version of Neat Nest on Google Play, newest first, with its release notes."), ('whitepaper.html', 'White paper', 'How we build and test Neat Nest.'), ('privacy.html', 'Privacy policy', 'The Neat Nest privacy policy: files you open stay on your phone and nothing is sent anywhere.'), ('terms.html', 'Terms and conditions', 'The terms for using the Neat Nest app.')]
CHEV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 18 6-6-6-6"/></svg>'
TICK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>'
PLAYICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4 2.8v18.4c0 .6.7 1 1.2.7l15.6-9.2c.5-.3.5-1.1 0-1.4L5.2 2.1C4.7 1.8 4 2.2 4 2.8z"/></svg>'
LOOKS = [('auto', 'Follow the phone'), ('light', 'Light'), ('dark', 'Dark'), ('black', 'Black')]


def cur(file, names):
    return ' aria-current="page"' if file in names else ''


def shell(file, title, desc, body):
    nav = ''.join(f'<a href="{f}"{" aria-current=\"page\"" if f == file else ""}>{n}</a>' for f, n in PAGES[1:])
    looks = ''.join(f'<button type="button" data-look="{i}" aria-pressed="false">{TICK}{n}</button>' for i, n in LOOKS)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title} · Neat Nest user guide</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#f6f7f9" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
<script>try{{var l=localStorage.getItem('look');if(l==='light'||l==='dark'||l==='black')document.documentElement.dataset.look=l}}catch(e){{}}</script>
<meta property="og:title" content="{title} · Neat Nest user guide">
<meta property="og:description" content="{desc}">
<link rel="icon" href="img/icon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/JetBrainsMono-Bold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/inter-regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="bar">
  <div class="wrap">
    <a class="brand" href="index.html"{" aria-current=\"page\"" if file == "index.html" else ""}><img src="img/icon.svg" alt="" width="34" height="34"><span>Neat Nest</span></a>
    <nav class="pages" aria-label="Guide pages">{nav}</nav>
    <a class="key filled get" href="{PLAY}">Get the app</a>
  </div>
</header>
<main id="main" class="page">
  <div class="wrap">
{body}
  </div>
</main>
<footer>
  <div class="wrap">
    <span class="by">Neat Nest by <a href="https://zanoski.com">Marko Zanoski</a></span>
    <nav aria-label="Footer"><a href="index.html"{cur(file, ("index.html", "guide.html", "faq.html"))}>User guide</a><a href="changelog.html"{cur(file, ("changelog.html",))}>What&#39;s new</a><a href="whitepaper.html"{cur(file, ("whitepaper.html",))}>White paper</a><a href="report.html"{cur(file, ("report.html",))}>Report a bug</a><a href="privacy.html"{cur(file, ("privacy.html",))}>Privacy</a><a href="terms.html"{cur(file, ("terms.html",))}>Terms</a></nav>
    <div class="looks" role="group" aria-label="Look"><span aria-hidden="true">Look</span>{looks}</div>
    <p class="lic">CC BY 4.0 covers the guide text and images. The Neat Nest app is proprietary.</p>
  </div>
</footer>
<script>
(function () {{
  var html = document.documentElement, bs = document.querySelectorAll('.looks button');
  function show() {{ var cur = html.dataset.look || 'auto'; bs.forEach(function (b) {{ b.setAttribute('aria-pressed', String(b.dataset.look === cur)); }}); }}
  bs.forEach(function (b) {{ b.addEventListener('click', function () {{
    var l = b.dataset.look;
    if (l === 'auto') delete html.dataset.look; else html.dataset.look = l;
    try {{ if (l === 'auto') localStorage.removeItem('look'); else localStorage.setItem('look', l); }} catch (e) {{}}
    show();
  }}); }});
  show();
}})();
</script>
</body>
</html>
'''


def shot(name, alt, cap, lazy=True):
    return (f'<figure><img src="img/{name}-360.jpg" srcset="img/{name}-360.jpg 360w, img/{name}.jpg 720w" '
            f'sizes="(min-width: 1000px) 175px, (min-width: 600px) 30vw, 45vw" width="360" height="800"'
            f'{" loading=\"lazy\"" if lazy else " fetchpriority=\"high\""} alt="{alt}"><figcaption>{cap}</figcaption></figure>')


def pair(*shots):
    return '<div class="fig">' + ''.join(shot(*s) for s in shots) + '</div>'


def toc(items):
    return '<ul class="plate toc">' + ''.join(f'<li><a href="{h}"><span>{n}</span>{CHEV}</a></li>' for h, n in items) + '</ul>'


INDEX = f'''    <p class="kicker">User guide</p>
    <h1>Neat Nest</h1>
    <p class="lead">Neat Nest is a text editor for Android. It becomes a JSON viewer, formatter and compare tool. It has Text, Tree and Table views, a JSONPath filter and a structural compare. You can open, edit, format and check JSON and text for free. Pro is one payment. Pro adds Tree, Table, Compare and the editor themes. The app has no ads. It works offline. It runs on Android 10 and up. <a href="https://play.google.com/store/apps/details?id=com.zanoshky.neatnest">Get it on Google Play</a>.</p>
    <div class="shots">
      {shot("0-home", "Home: Open a file. The tiles are New JSON, New text, Paste and Compare JSON. The open documents show. The bar has Home, Recent and Settings.", "Home", False)}
      {shot("1-text", "The Text view shows line numbers and JSON colours. The tool row is above. Undo and redo are below.", "Text view", False)}
      {shot("2-tree", "The Tree view has the JSONPath filter box and open objects. Each value has a colour for its type.", "Tree view")}
      {shot("3-compare", "Compare: This view shows two versions of a file. It shows 1 added, 2 removed and 3 changed. The changed version number is marked.", "Compare")}
      {shot("4-table", "The Table view shows an array of orders. The columns are id, customer name and customer city.", "Table view")}
      {shot("7-settings", "Settings: The sections are Look, Text and keys, Opening files, Widgets, Privacy, and Help and feedback. Each section opens its own page.", "Settings")}
    </div>
    <div class="keys cta">
      <a class="key filled" href="guide.html">Read the guide</a>
      <a class="key tonal" href="report.html">Report a bug or ask for a feature</a>
    </div>
    <h2 style="margin-top:48px">In this guide</h2>
    {toc([("guide.html#home", "Home and the bar"), ("guide.html#recent", "Recent files"), ("guide.html#open", "Open and save a file"), ("guide.html#text", "The Text view"), ("guide.html#tree", "The Tree view"), ("guide.html#table", "The Table view"), ("guide.html#filter", "JSONPath filter"), ("guide.html#compare", "Compare two JSON files"), ("guide.html#big", "Big files"), ("guide.html#widgets", "Widgets and shortcuts"), ("guide.html#settings", "Settings"), ("guide.html#pro", "Pro")])}'''
GUIDE = f'''    <p class="kicker">Guide</p>
    <h1>How Neat Nest works</h1>
    <p class="lead">Every screen of Neat Nest 1.1.4, in the order you see them.</p>
    <article>
    <h2 id="home">Home and the bar</h2>
    <p>A bar at the bottom has Home, Recent and Settings. Each item is one tap from the others. To go to the top of the current screen, tap its item in the bar.</p>
    <p>The name is at the top of Home. Under the name are Open a file and four tiles: New JSON, New text, Paste and Compare JSON. Each tile has its icon beside its name. A phone shows two tiles across. A wide screen shows four. Paste starts a document from the text that you copied last.</p>
    <p>Open documents shows the documents you work on. Each document shows whether you saved it. Its three dots give Open, Compare with another JSON and Close.</p>
    <p>Recent files shows the last four files you opened. On a tablet, it shows six. The list ends with a See all row. That row opens Recent. The three dots of a recent file can remove it from the list. On the first start, you have no open document. Tap Try the sample to open a small JSON file. Use it to try the views.</p>
    <p>Your home screen has two widget keys: Quick actions widget and Recent files widget. On a tablet, the open files and the recent files are in a column on the right.</p>
    {pair(("0-home", "Home shows four open documents. The bar shows Home, Recent and Settings.", "Home"), ("9-more", "The More menu opens as a sheet from the bottom.", "The More menu"))}

    <h2 id="recent">Recent files</h2>
    <p>Recent is the middle item of the bar. It lists the files you opened, up to the last 12. Tap a file to open it again. Its three dots give Remove from recent files. Until you open and close a file, the screen says No recent files.</p>

    <h2 id="open">Open and save a file</h2>
    <p>Tap Open a file. Then pick the file in the Android file picker. You can also start from another app. In Files, Gmail or Drive, tap a .json or .txt file. Then pick Neat Nest.</p>
    <p>When Android asks, tap Always. Android then opens such files in Neat Nest every time.</p>
    <p>Sometimes another app already opens JSON files. Then Home shows the name of that app. Home also shows a button to its app info. In the app info, tap Open by default. Then tap Clear defaults. Show me how explains the steps. Got it hides the card.</p>
    <p>You can also share a file or some text to Neat Nest. You can also select JSON in any app. Then pick Open in Neat Nest from the menu.</p>
    <p>Neat Nest keeps everything you type on the phone. It keeps the text as you type. The line under the name shows the file state: Saved, Changes not saved, or Not saved to a file. The save button at the top writes to the same file. The three dots at the top right open More. More is a sheet from the bottom:</p>
    <dl class="plate">
      <dt>Save and Save as</dt><dd>Save writes to the file. Save as writes a copy to a place you pick. A document with no file asks where to save it the first time. In Compare, there is also Save the right side.</dd>
      <dt>Share</dt><dd>It sends the text to another app.</dd>
      <dt>Find and replace</dt><dd>It opens the find bar. See the Text view.</dd>
      <dt>Compare with another JSON</dt><dd>It starts Compare. While Compare is on, this item shows Exit compare.</dd>
      <dt>Treat as plain text, or Treat as JSON</dt><dd>It changes a file between the JSON views and plain text.</dd>
      <dt>Wrap long lines</dt><dd>A tick shows that it is on.</dd>
      <dt>Settings</dt><dd>It opens Settings over the editor. Back is at the top.</dd>
      <dt>Close this document</dt><dd>It is the last item, in red. It removes the document from Neat Nest. Your file stays where it is. If you never saved the text to a file, the app asks first.</dd>
    </dl>
    <p>You name a document that you never saved to a file. To change the name, tap the name at the top.</p>

    <h2 id="text">The Text view</h2>
    <p>For JSON, the tabs are under the top bar: Text, Tree and Table. A row of tools is under the tabs: Format, Compact, Sort keys, Wrap, Find and Copy all. In the Tree view, the row has Expand all and Collapse all. On a phone, the tools are icons. To see the name of an icon, touch and hold it. On a wide screen, the tools show their names.</p>
    <dl class="plate">
      <dt>Line numbers and colours</dt><dd>Keys, strings, numbers and true, false and null each have a colour. To turn off colours or line numbers, go to Settings, Text and keys.</dd>
      <dt>Status</dt><dd>The status is at the bottom. It shows Valid JSON. If there is an error, it shows the line and column of the first error. It also shows what is wrong. It shows the line count and the size, too. To jump to an error, tap it.</dd>
      <dt>Undo, redo and the path</dt><dd>Undo and redo are under the status. Next to them is the path of the value under the cursor, like <code>$.orders[3].total</code>. A copy button is also there. While the keyboard is up, the two rows become one.</dd>
      <dt>Key row</dt><dd>It sits over the keyboard: {{ }} [ ] : , " and Tab. To turn it off, go to Settings, Text and keys.</dd>
      <dt>Wrap</dt><dd>Wrap folds long lines to fit the screen. If you turn it off, each line stays on one line. Then the text scrolls sideways and up and down.</dd>
      <dt>Find and replace</dt><dd>The search tool opens find and replace. It has Previous, Next, Replace and All.</dd>
      <dt>Format, Compact, Sort keys</dt><dd>Format indents with 2 spaces. To use 4 spaces, go to Settings, Text and keys. Compact removes the spaces. Sort keys puts the keys of every object in order. These tools work from any view. Numbers keep their exact digits.</dd>
    </dl>
    {pair(("1-text", "The Text view shows a JSON file.", "Text view"), ("6-error", "Invalid JSON. Line 7 is marked. The status says a comma before a closing brace is not allowed.", "The error shows its line and column."))}

    <h2 id="tree">The Tree view</h2>
    <p>Tap an object or array to open or close it. Tap a value, or the three dots on any row, to see these items: Edit value, Copy value, Copy path, Open everything inside (on an object or array) and Delete. Delete is last, in red. Typed values keep their type. <code>42</code> is a number. <code>true</code> is a boolean. <code>null</code> is null. Anything else is text.</p>
    <p>Expand all and Collapse all are in the tool row. Arrays show 200 items at a time. A Show more row is at the end. A tree edit writes the whole file back, formatted.</p>

    <h2 id="table">The Table view</h2>
    <p>An array of objects becomes a table. An object that holds an array of objects also becomes a table. Nested keys become dotted columns, like <code>customer.city</code>. To sort a column, tap its header. Tap it again to sort down. Tap it once more to go back.</p>
    <p>Tap a cell to see all of it and to copy it. Tables show the first 1,000 rows.</p>
    {pair(("2-tree", "The Tree view shows the filter box.", "Tree view"), ("4-table", "The Table view shows an array of orders.", "Table view"))}

    <h2 id="filter">JSONPath filter</h2>
    <p>In the Tree and Table views, type a query in the filter box at the top:</p>
    <dl class="plate">
      <dt>$.store.book[0].title</dt><dd>This selects names and indexes. The first $ is optional.</dd>
      <dt>items[-1] and items[1:3]</dt><dd>This selects items from the end and slices.</dd>
      <dt>$.a[*] and $..id</dt><dd>This selects every child. It also selects every id at any depth.</dd>
      <dt>users[?(@.age &gt;= 18)]</dt><dd>Filters use these operators: == != &lt; &lt;= &gt; &gt;=, =~ /regex/i, &amp;&amp;, || and !.</dd>
    </dl>
    <p>The box shows how many items match. Tap a match to see Show in the tree, Copy value and Copy path. In the Table view, the matches are the rows. The cross clears the filter.</p>
    {pair(("5-query", "A filter for open orders. The Table view shows 12 matches as rows.", "A filter in the Table view"), ("2-tree", "The filter box is above the Tree view.", "The filter box in the Tree view"))}

    <h2 id="compare">Compare two JSON files</h2>
    <p>You can start Compare in three ways. Use More, then Compare with another JSON. Or use the Compare JSON tile on Home. Or use the Quick actions widget. Then pick the second JSON. The choices are: Open a file, Paste from the clipboard, another open document, or Empty, I will type or paste. Key order and formatting are not changes. Compare lines up array items by value.</p>
    <p>A bar under the top bar has Exit and Swap sides. If there is a difference, the bar also has Previous and Next. It shows your place, like 1 of 6. Under the bar, the counts show added, removed, changed and the same. Tap a count to list those changes. Then go to one.</p>
    <p>In the Tree view, a tilde marks a changed value. A plus marks an added value. A minus marks a removed value. Each mark has its own colour. On a tablet or in landscape, the two sides are next to each other. On a phone, the Left and Right tabs switch the side.</p>
    {pair(("3a-compare-pick", "The Compare with choices: Open a file, or Empty, I will type or paste.", "Pick the second JSON"), ("3-compare", "Compare shows the counts. It marks the changed version number.", "Compare"))}

    <h2 id="big">Big files</h2>
    <p>Neat Nest opens files up to 20 MB. For files up to approximately 800 KB, the Text view edits everything. For bigger files, the Text view reads the file. It scrolls smoothly. To move fast, drag the right edge. To change values in a big file, use the Tree view. Or use Format, Sort keys and Replace all.</p>

    <h2 id="widgets">Widgets and shortcuts</h2>
    <p>Neat Nest has two widgets: Quick actions (Open, New, Paste, Compare) and Recent files. To add a widget, use the keys on Home. Or use Settings, then Widgets. Or use the widget list of your home screen. To see the same shortcuts, touch and hold the app icon.</p>

    <h2 id="settings">Settings</h2>
    <p>Settings is the last item in the bar. It is a short list. Each row opens its own page. Back is at the top of each page. Each row shows the current setting, for example the look or the text size. Widgets and About have pages of their own. Privacy, Help and About are at the end.</p>
    <p><strong>New in 1.32:</strong> Taps and scrolling stay quick in a file with one very long line. A line longer than 10,000 characters now always wraps, even with Wrap off.</p>
    <p><strong>New in 1.31:</strong> Icons and marks stay readable in dark mode on every phone. Phones that force dark mode on apps no longer recolour the app.</p>
    <p><strong>New in 1.30:</strong> More apps is one row. It says Other apps by Zanoshky. It opens the list on its own page, before Privacy.</p>
    <p><strong>New in 1.29:</strong> Settings choices open in a drawer. So pages are shorter. Results show on the page. There are no pop up messages. More apps lists all our apps. A purchase unlocks the page you are on at once. About shows when your plan began. A system restart does not count as an app crash. Your setup stays as it is.</p>
    <p><strong>New in 1.26:</strong> A chosen option shows a blue border. It does not show a tick. Menus mark the chosen row with a border. Restore purchase shows what Google Play answered.</p>
    <p><strong>New in 1.23:</strong> Language names fit their tiles. They never break inside a word. The labels of the Quick actions widget shrink to fit. They are not cut.</p>
    <p><strong>New in 1.18:</strong> A big file no longer freezes the screen when you save it. A pasted query with deeply nested brackets does not hang or crash. A slice with a huge step now works. The app opens faster.</p>
    <p><strong>New in 1.16:</strong> Text sizes are simpler and easier to read.</p>
    <p><strong>New in 1.15:</strong> Titles are smaller and easier to read.</p>
    <p><strong>New in 1.14:</strong> Settings is tidier. Widgets and About have pages of their own. Privacy, Help and About are at the end.</p>
    <dl class="plate">
      <dt>Look</dt><dd>There are four tiles: Follow the phone (Light by day, Dark at night), Default Light, Default Dark and Black (true black for OLED). These four have a contrast of 7:1. Below them is Editor themes. It has 20 popular editor themes, such as Dracula, One Dark Pro, Nord and Solarized. Each theme keeps its own colours. A sample of the editor is also there.</dd>
      <dt>Text and keys</dt><dd>Text size goes from 10 to 20. The default is 14. Indent when formatting: 2 or 4 spaces. Use these switches: Wrap long lines, Line numbers, JSON colours and Bracket and quote keys over the keyboard. Plain text files use a reading font, not mono.</dd>
      <dt>Opening files</dt><dd>It shows which app opens JSON files on this phone now. It also has How to open files.</dd>
      <dt>Widgets</dt><dd>Opens a page with a preview of the Quick actions widget and the Recent files widget. Tap one to add it.</dd>
      <dt>Privacy</dt><dd>It lists the promises on red ban chips. It lists the one permission Neat Nest has, Google Play billing for Pro, and why it has it. It lists the permissions Neat Nest never asks for. It explains what happens to the files you open. It links the privacy policy.</dd>
      <dt>Pro</dt><dd>This shows what Pro adds. It also has Restore purchase. See Pro below.</dd>
      <dt>More apps</dt><dd>This row says Other apps by Zanoshky. It opens the list of our other apps on its own page.</dd>
      <dt>Help and feedback</dt><dd>This has these items: User guide, Report a bug or ask for a feature, Privacy policy, and the font and icon credits.</dd>
    </dl>
    <p>About is the last row. It opens a page. The page shows Neat Nest, its version, what it does with your data and the credits.</p>
    <p>Neat Nest follows the font size of Android up to 200% and works with TalkBack.</p>
    {pair(("7-settings", "The Settings page lists the pages. It also shows Support the developer and the bar.", "Settings"), ("8-privacy", "The Privacy page shows the promises on red ban chips. It also shows the permissions Neat Nest never asks for.", "Privacy"))}

    <h2 id="pro">Pro</h2>
    <p>You can open, edit, format and check JSON and text in Neat Nest for free. Pro is one payment. It adds the Tree view, the Table view with the JSONPath filter, Compare and the 20 popular editor themes. Google Play shows the price in your currency. If you bought Neat Nest, you own every one of them. You pay nothing more.</p>
    <p>These features stay free: opening, editing and saving JSON and text, Format, Compact and Sort keys, and the line and column of an error. Find and replace stay free. So does everything in the Text view. The four looks stay free too: Follow the phone, Default Light, Default Dark and Black.</p>
    <p>Without Pro, the Tree and Table tabs show a small lock. Compare and the editor themes say Pro. If you tap one, a sheet opens from the bottom. The sheet shows what Pro adds. It has Get Pro and Not now.</p>
    <p>The Pro page in Settings is the full page. It shows what you get and what stays free.</p>
    <p>The page also has Restore purchase. Restore purchase asks Google Play again on a new phone. Since 1.26, it shows what Google Play answered. Pro is one payment through Google Play. It is yours for good. There is no subscription and no account.</p>
    </article>'''
FAQ = '''    <p class="kicker">Questions</p>
    <h1>Questions and fixes</h1>
    <article>
    <h2>Neat Nest is not in the list when you tap a file</h2>
    <p>Some apps send JSON files as an unknown type. Open Neat Nest and tap Open a file. Or use Share on the file, then pick Neat Nest.</p>
    <h2>Another app keeps opening my JSON files</h2>
    <p>The Home screen of Neat Nest shows the name of that app. Open its app info. Tap Open by default, then tap Clear defaults. Next time, pick Neat Nest and tap Always. To see which app opens files now, go to Settings, Opening files.</p>
    <h2>It says the file is read only here</h2>
    <p>The app that gave the file did not allow writes to it. Save makes a copy in a place you pick. If you open the file with Open a file, you can usually save to it.</p>
    <h2>The Tree view says the document is not valid JSON</h2>
    <p>Go to the Text view. The status at the bottom shows the line and column of the first problem. Tap it to jump there. These problems are common. Examples: a comma before } or ], single quotes and comments. JSON does not allow any of them.</p>
    <h2>A warning says a number may be rounded</h2>
    <p>Many other apps and languages cannot keep numbers over 9007199254740991 exactly. They also cannot keep numbers with more than 17 digits exactly. Neat Nest keeps them as written. The warning is for the app that reads the file next.</p>
    <h2>Copy says the text is too big for the clipboard</h2>
    <p>The Android clipboard holds approximately one megabyte. For bigger text, use Share or Save as.</p>
    <h2>Where did the compare button go?</h2>
    <p>Since 1.1.0, the top bar of the editor has only Save and More. Compare is in More. Choose Compare with another JSON. It is also on the Compare JSON tile of Home and in the Quick actions widget.</p>
    <h2>Can it open files from Google Drive or OneDrive?</h2>
    <p>Yes, through the file picker of Android. Sign in to a cloud storage app on your phone, such as Google Drive or OneDrive. Then the picker shows its files in the list of places. Or open the file from inside that app and pick Neat Nest. Neat Nest never goes online. It needs no account, so it has no sign in of its own.</p>
    <h2>Where did Settings go?</h2>
    <p>Since 1.1.2, Settings is the last item in the bar at the bottom, beside Home and Recent. In the editor, you can also open it from More, then Settings.</p>
    <h2>What is free, and what is Pro?</h2>
    <p>Free includes these features. You can open, edit and save JSON and text. You can use Format, Compact and Sort keys. You can see the line and column of an error.</p>
    <p>Free also includes find and replace, and the four looks. Pro is one payment through Google Play. Pro adds the Tree and Table views with the JSONPath filter, Compare and the 20 editor themes. Some people installed Neat Nest before it went free. They keep every tool on that install and pay nothing more. See <a href="guide.html#pro">Pro</a>.</p>
    <h2>Does Neat Nest send my files anywhere?</h2>
    <p>No. Neat Nest has no internet access at all. See the <a href="privacy.html">privacy policy</a>.</p>
    </article>'''
REPORT = f'''    <p class="kicker">Report</p>
    <h1>Report a bug or ask for a feature</h1>
    <p class="lead">Did you find a fault? Or do you have an idea? Tell us on GitHub. You need only a free GitHub account.</p>
    <ul class="plate feat report">
      <li class="fr"><span class="tile"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m8 2 1.9 1.9M14.1 3.9 16 2M9 7.1v-1a3 3 0 1 1 6 0v1"/><path d="M12 20c-3.3 0-6-2.7-6-6v-3a4 4 0 0 1 4-4h4a4 4 0 0 1 4 4v3c0 3.3-2.7 6-6 6M12 20v-9M6.5 13H3M21 13h-3.5"/></svg></span><div><b>Bug report</b><span>Something does not work. It looks wrong or it stops.</span></div><a class="key filled" href="{REPO}/issues/new?template=bug_report.yml">Report a bug</a></li>
      <li class="fr"><span class="tile"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5M9 18h6M10 22h4"/></svg></span><div><b>Feature request</b><span>Tell us what you want Neat Nest to do.</span></div><a class="key tonal" href="{REPO}/issues/new?template=feature_request.yml">Ask for a feature</a></li>
    </ul>
    <article>
    <h2>Before you write</h2>
    <ul>
      <li>Search the <a href="{REPO}/issues">open issues</a> first. If your issue is there, add a thumbs up or a comment.</li>
      <li>Check the <a href="faq.html">questions and fixes</a>.</li>
      <li>Report one problem in each report. This makes the fix faster.</li>
    </ul>
    <h2>What helps</h2>
    <dl class="plate">
      <dt>App version</dt><dd>Open Neat Nest, Settings, About. The app version is the last row.</dd>
      <dt>Phone model and Android version</dt><dd>Open Android settings. Open About phone.</dd>
      <dt>Which view</dt><dd>Name the view you used: Text, Tree, Table, Compare, the filter, find and replace, a widget or Settings.</dd>
      <dt>Steps</dt><dd>Write what you did. Write one step on each line.</dd>
      <dt>A small file that shows it</dt><dd>Send it only if it has no private data.</dd>
    </dl>
    <p>Issues on GitHub are public. Do not paste private data, keys or passwords. Crop your screenshots.</p>
    <h2>Other ways</h2>
    <p>If you do not use GitHub, write to support@zanoski.com (<a href="mailto:support@zanoski.com">write an email</a>).</p>
    </article>'''
def loadpage(n):
    return (HERE / 'src/pages' / n).read_text().rstrip('\n')


(ROOT / 'style.css').write_text((HERE / 'src/tokens.css').read_text() + '\n' + (HERE / 'src/style.css').read_text())
print('built style.css')

bad = 0
for (file, title), desc, body in zip(PAGES,
        ['The user guide for Neat Nest, the JSON and text editor for Android.', 'How to use Neat Nest 1.32: home and the bar, recent files, how to open and save files, Text, Tree and Table views, JSONPath, Compare, widgets and Settings.',
         'Answers to common questions about Neat Nest.', 'How to report a Neat Nest bug or ask for a feature.'],
        [INDEX, GUIDE, FAQ, REPORT]):
    html = shell(file, title, desc, body)
    text = re.sub(r'<[^>]+>', ' ', re.sub(r'<(style|script)[\s\S]*?</\1>', '', html))
    for m in re.finditer(r'\s[-–—]\s|–|—', text):
        bad += 1; print(file, 'dash near', text[max(0, m.start() - 30):m.end() + 30].replace('\n', ' '))
    for m in re.finditer(r'(?:src|href|srcset)="([^"#?:]+)"', html):
        for part in m.group(1).split(','):
            f = part.strip().split(' ')[0]
            if f and '.' in f and not (ROOT / f).exists():
                bad += 1; print(file, 'missing', f)
    (ROOT / file).write_text(html)
    print('built', file)

for file, title, desc in EXTRA:
    html = shell(file, title, desc, loadpage(file))
    text = re.sub(r'<[^>]+>', ' ', re.sub(r'<(style|script)[\s\S]*?</\1>', '', html))
    for m in re.finditer(r'\s[-–—]\s|–|—', text):
        bad += 1; print(file, 'dash near', text[max(0, m.start() - 30):m.end() + 30].replace('\n', ' '))
    for m in re.finditer(r'(?:src|href|srcset)="([^"#?:]+)"', html):
        f = m.group(1)
        if f and '.' in f and not (ROOT / f).exists():
            bad += 1; print(file, 'missing', f)
    (ROOT / file).write_text(html)
    print('built', file)
import subprocess
subprocess.run([sys.executable, str(HERE / 'seo.py')], check=True)  # search head and sitemap, runs after every build
sys.exit(1 if bad else 0)
