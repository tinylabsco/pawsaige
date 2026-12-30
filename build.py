#!/usr/bin/env python3
"""Builds the PawSaige website: legal and support pages from the texts below, country guides from guides.py.

Fill in SUPPORT_EMAIL in site.json, then run: python3 build.py
"""
import json
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from guides import GUIDES
CONFIG = json.load(open(os.path.join(HERE, "site.json")))

PAGES = {
    "index": ("Home", None),
    "privacy": ("Privacy", "Privacy Policy"),
    "terms": ("Terms", "Terms of Use"),
    "support": ("Support", "Support"),
}

NOTICE = """<div class="card notice"><strong class="label">Not an official document</strong>
PawSaige is a planning tool. It doesn't issue official documents or give veterinary advice. Always verify with your vet, airline and the official authority.</div>"""


def header(current):
    links = []
    for key, (label, _) in PAGES.items():
        href = "./" if key == "index" else key + ".html"
        mark = ' aria-current="page"' if key == current else ""
        links.append('<a href="%s"%s>%s</a>' % (href, mark, label))
    return """<header class="site"><div class="inner">
  <a href="./"><img class="logo" src="assets/logo.png" alt="PawSaige"></a>
  <a href="./"><img class="word" src="assets/wordmark.svg" alt=""></a>
  <nav>%s</nav>
</div></header>""" % "".join(links)


FOOTER = """<footer class="site"><div class="inner">
  <span>&copy; 2026 PawSaige</span>
  <a href="privacy.html">Privacy</a><a href="terms.html">Terms</a><a href="support.html">Support</a>
</div></footer>"""


DESCRIPTION = "PawSaige plans pet travel from the US and Canada: every step and deadline, from official sources, plus your pet's health records."


def page(key, body, title=None, description=DESCRIPTION, image=""):
    title = title or ("PawSaige: Pet Health & Travel" if key == "index" else "%s · PawSaige" % PAGES[key][1])
    url = CONFIG["SITE_URL"] + ("" if key == "index" else key + ".html")
    social = '<meta property="og:image" content="%s%s">\n' % (CONFIG["SITE_URL"], image) if image else ""
    if key == "index":
        social += '<meta name="google-site-verification" content="%s">\n' % CONFIG["GOOGLE_VERIFICATION"]
    html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<meta name="apple-itunes-app" content="app-id=%s">
<link rel="canonical" href="%s">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:url" content="%s">
%s<link rel="icon" href="assets/favicon.png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
%s
<main>
%s
</main>
%s
</body>
</html>
""" % (title, description, CONFIG["APP_ID"], url, title, description, url, social, header(key), body.strip(), FOOTER)
    for name in ("SUPPORT_EMAIL", "APP_STORE_URL"):
        html = html.replace(name, CONFIG[name])
    return html


UPDATED = '<p class="updated">Effective %s</p>' % CONFIG["EFFECTIVE"]

def guide_links(skip=None):
    return "\n".join('  <a href="%s.html"><strong>%s</strong><span>%s</span></a>' % (k, g[2], g[3]) for k, g in GUIDES.items() if k != skip)


INDEX = """
<div class="hero">
  <img src="assets/logo.png" alt="">
  <div>
    <h1>PawSaige: Pet Health & Travel</h1>
    <p class="lead">Every step and deadline for traveling with your dog or cat, from official sources. Your pet's health records in one place.</p>
  </div>
</div>
<p>PawSaige plans trips from the United States and Canada to the European Union, the United Kingdom, Mexico, Türkiye and back: microchip, rabies vaccination, waiting periods, health certificates, official endorsements and parasite treatments, each with a date, a reminder and a link to the official source.</p>
<p>No account, no ads, no tracking. Your data stays on your iPhone and in your own iCloud.</p>
<p><a href="APP_STORE_URL"><img class="badge" src="assets/app-store-badge.svg" alt="Download on the App Store"></a></p>
<h2>Travel guides</h2>
<div class="links">
%s
</div>
<h2>About the app</h2>
<div class="links">
  <a href="privacy.html"><strong>Privacy Policy</strong><span>We don't collect your data.</span></a>
  <a href="terms.html"><strong>Terms of Use</strong><span>License, subscriptions and limits.</span></a>
  <a href="support.html"><strong>Support</strong><span>Questions, restoring purchases, iCloud.</span></a>
</div>
""" % guide_links() + NOTICE

PRIVACY = "<h1>Privacy Policy</h1>\n" + UPDATED + """
<div class="card"><strong>In short:</strong> PawSaige does not collect, sell or share your personal data. There is no account, no analytics, no advertising and no tracking. What you enter stays on your iPhone and, if you use iCloud, in your own private iCloud storage, which we cannot see. The only personal information we ever receive is an email you choose to send us.</div>

<p>This Privacy Policy explains how the PawSaige app for iPhone, its widgets and this website (together, "PawSaige") handle information. "PawSaige", "we", "us" and "our" mean the developer and publisher of PawSaige. You can reach us at <a href="mailto:SUPPORT_EMAIL">SUPPORT_EMAIL</a>.</p>

<h2>1. Information we do not collect</h2>
<ul>
  <li>No account: PawSaige has no sign-up, login or user profile on our side.</li>
  <li>No analytics, advertising or tracking: the app contains no analytics, advertising, attribution or tracking code, and no third-party software development kits that collect data. We do not track you across other companies' apps or websites, and the app does not ask for permission to track.</li>
  <li>No location, contacts, Health app, microphone or browsing data.</li>
  <li>This website uses no cookies, analytics or tracking scripts.</li>
</ul>

<h2>2. Information you enter in the app</h2>
<p>You may enter your pets' profiles (name, species, breed, sex, color, birth date, microchip number and photo), health records (vaccinations, titer tests, parasite treatments, medications, vet visits and weights), trips (countries, dates and travel mode), documents you scan or import, reminder settings and your chosen guide (Bruno or Mochi). This information is stored only:</p>
<ul>
  <li><strong>On your iPhone</strong>, protected by iOS data protection.</li>
  <li><strong>In your private iCloud database</strong>, if iCloud is turned on for PawSaige, so it syncs to your other devices. Apple stores this data under your Apple Account and Apple's <a href="https://www.apple.com/legal/privacy/">Privacy Policy</a>. We cannot access your private iCloud data.</li>
</ul>
<p>We never receive this information, and we do not run any server that stores user data.</p>

<h2>3. Widgets</h2>
<p>The Next Trip and To Do widgets show a short summary (your next trip, your pets' names and small photos, and upcoming steps) that the app keeps in a folder on your iPhone that only PawSaige and its widgets can read. When you tick a step in a widget, the tick is kept in the same folder until the app saves it. Nothing is sent to us. Lock Screen widgets and notifications can be seen by anyone holding your iPhone; you can remove them or change what notifications show in iPhone Settings.</p>

<h2>4. Travel rules</h2>
<p>PawSaige downloads its travel rules (the steps and deadlines for each route) from a public, read-only database in Apple's iCloud. The request contains no information about you or your pets. Apple may process technical data needed to deliver the download under its own privacy policy. A copy of the rules is built into the app so it also works offline.</p>

<h2>5. Camera, photos and files</h2>
<p>The camera, photo library and Files are used only when you choose to scan or add a document or a pet photo, and only with the access you allow in iOS. Text in scanned documents is read on your iPhone to suggest dates; it is never sent anywhere.</p>

<h2>6. Notifications</h2>
<p>Reminders are scheduled on your iPhone as local notifications. No push notification service or server of ours is involved.</p>

<h2>7. Purchases</h2>
<p>Subscriptions and the lifetime purchase are processed by Apple through the App Store. We do not receive your name, email, payment details or Apple Account information. The app checks on your iPhone, through Apple's StoreKit, whether you have Premium. Apple gives developers sales reports that contain no information we can use to identify you.</p>

<h2>8. Crash reports and App Store statistics</h2>
<p>If you chose in iPhone Settings to share analytics with app developers, Apple may share crash reports and usage statistics with us. Apple provides these in aggregated or de-identified form; we use them only to fix problems and improve the app, and we cannot link them to you.</p>

<h2>9. When you email us</h2>
<p>If you email us, for example for support or to request a route, we receive your email address and what you write, including anything you attach. We use it only to answer you and to improve PawSaige, we do not add you to any mailing list, and we do not share it with anyone except our email provider, which stores our mailbox on our behalf. We delete the conversation when you ask, and otherwise no later than 24 months after it ends. "Request a route" in the app opens a draft in your own mail app; nothing is sent unless you send it.</p>

<h2>10. Sharing and selling</h2>
<p>We do not sell or rent personal information, share it for cross-context behavioral advertising, or use it for profiling. The only time we might disclose an email you sent us is if the law requires it, for example in response to a valid court order.</p>

<h2>11. Things you share yourself</h2>
<p>A Trip File PDF and your documents are created and kept on your iPhone. They leave it only if you share them yourself, for example by AirDrop, Mail or Messages. What happens to them then is governed by the service and the people you share them with.</p>

<h2>12. Security</h2>
<p>Your data is protected by iOS data protection on your iPhone and by Apple's security for iCloud. Because we do not collect your data, there is no copy on our side that could be exposed. Keep your iPhone protected with a passcode and your Apple Account with two-factor authentication.</p>

<h2>13. Keeping and deleting your data</h2>
<ul>
  <li>Your data stays until you delete it. In the app, <strong>Settings &rarr; Delete all data</strong> removes your pets, trips, records, documents and widget summary from this iPhone and, if iCloud is on for PawSaige, from your iCloud and other devices.</li>
  <li>If iCloud is turned off for PawSaige when you delete, data already in iCloud stays there and can return when iCloud is turned on again. To remove it, turn iCloud on first, or delete it in <strong>iPhone Settings &rarr; [your name] &rarr; iCloud &rarr; Manage Account Storage</strong>.</li>
  <li>Deleting the app removes the data on that iPhone; a copy in iCloud stays until you delete it.</li>
  <li>Your purchase is kept by Apple with your Apple Account and is not affected.</li>
</ul>

<h2>14. Children</h2>
<p>PawSaige is meant for adults who travel with pets and is not directed at children under 13 (or the minimum age in your country). We do not knowingly collect personal information from children. If you believe a child has emailed us, contact us and we will delete it.</p>

<h2>15. Your privacy rights</h2>
<p>Depending on where you live, you may have rights to know, access, correct, delete or move your personal information, to opt out of its sale or sharing, and not to be treated differently for using these rights. This includes rights under the California Consumer Privacy Act (as amended by the CPRA) and other U.S. state privacy laws, Canada's PIPEDA and Quebec's Act respecting the protection of personal information in the private sector.</p>
<ul>
  <li>The data you enter in the app is under your control: you can view, change, export (for example as a Trip File) and delete it yourself at any time.</li>
  <li>For emails you sent us, write to <a href="mailto:SUPPORT_EMAIL">SUPPORT_EMAIL</a>. We will answer within 30 days and will not ask for more information than we need to confirm the request is yours.</li>
  <li>We do not sell or share personal information, so there is nothing to opt out of. We honor Global Privacy Control signals as such an opt-out, although we have nothing to sell or share.</li>
  <li>If you are not satisfied with our answer, you may contact your local privacy authority, such as the Office of the Privacy Commissioner of Canada or the California Privacy Protection Agency.</li>
</ul>

<h2>16. Where the information is</h2>
<p>Data you enter stays on your devices and in your iCloud, where Apple stores it. If you email us, the message is stored by our email provider, which may keep it on servers outside your country, with comparable protection.</p>

<h2>17. Changes to this policy</h2>
<p>If this policy changes, we will update this page and its effective date. If a change is significant, we will also tell you in the app or in the release notes before it applies.</p>

<h2>18. Contact</h2>
<p>For privacy questions or requests, email <a href="mailto:SUPPORT_EMAIL">SUPPORT_EMAIL</a> with "Privacy" in the subject.</p>
"""

TERMS = "<h1>Terms of Use</h1>\n" + UPDATED + """
<p>These Terms of Use ("Terms") apply to the PawSaige app for iPhone, its widgets and this website (together, "PawSaige"). "PawSaige", "we", "us" and "our" mean the developer and publisher of PawSaige, whom you can reach at <a href="mailto:SUPPORT_EMAIL">SUPPORT_EMAIL</a>.</p>
<p>The app is licensed to you under Apple's <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Licensed Application End User License Agreement</a> (the "Standard EULA"). These Terms add to the Standard EULA and explain what PawSaige is and is not. If they conflict, the Standard EULA applies. By downloading or using PawSaige you agree to the Standard EULA, these Terms and our <a href="privacy.html">Privacy Policy</a>. If you do not agree, do not use PawSaige.</p>

""" + NOTICE + """

<h2>1. Who can use PawSaige</h2>
<p>You must be old enough to agree to these Terms where you live, and old enough to make purchases with your Apple Account, or have a parent or guardian agree for you. PawSaige is not directed at children under 13.</p>

<h2>2. What PawSaige is</h2>
<ul>
  <li>PawSaige is a planning tool. It helps you plan and remember the steps for traveling with a dog or cat and keep your pets' health records.</li>
  <li>It does not issue health certificates, pet passports, import permits, endorsements or any other official document. Nothing it shows or creates, including the Trip File PDF, is an official document, and you must not present it as one.</li>
  <li>It does not give veterinary, medical or legal advice. It does not recommend vaccines, doses or treatments; it keeps track of the dates you and your veterinarian enter.</li>
  <li>The official requirements are set by authorities such as USDA APHIS, the CDC, the Canadian Food Inspection Agency (CFIA), the destination country and your airline. Only they, and your accredited veterinarian, can confirm what your pet needs.</li>
  <li>Bruno and Mochi, the guides in the app, are fictional characters. What they say is for encouragement only and is never a requirement or advice.</li>
</ul>

<h2>3. Travel rules can change</h2>
<p>We compile the travel rules from official sources and show, for each step, the source and the date we last checked it. Rules can change at any time, sometimes without notice, and may be applied differently at the border or by your airline. Routes marked "Partial" are not fully verified. We do not guarantee that the rules, dates or reminders in PawSaige are complete, current or correct for your situation. Links to official and other third-party websites are for your convenience; we do not control them and are not responsible for their content.</p>

<h2>4. Your responsibilities</h2>
<ul>
  <li>Check every requirement with the official authority, your veterinarian and your airline before you travel, early enough to meet each deadline.</li>
  <li>Make sure what you enter, such as birth dates, microchip numbers and vaccination dates, is accurate.</li>
  <li>Meet all entry, exit, transit and airline requirements and follow the laws of every country involved, including animal welfare laws.</li>
  <li>Keep your iPhone and Apple Account secure, and keep your own copies of important documents.</li>
</ul>

<h2>5. Your content</h2>
<p>Your pets' information, photos and documents remain yours. They are stored on your devices and in your own iCloud, not with us (see the <a href="privacy.html">Privacy Policy</a>). You are responsible for your content and for having the right to use any photo or document you add.</p>

<h2>6. Acceptable use</h2>
<p>You agree not to: use PawSaige for any unlawful purpose; alter or forge documents, or present anything from PawSaige as an official document; copy, modify, resell, reverse engineer or decompile the app, except as the law allows; interfere with the app, the travel rules database or other users; or use PawSaige to harm animals.</p>

<h2>7. PawSaige Premium</h2>
<ul>
  <li>Using PawSaige requires PawSaige Premium, offered as a monthly subscription, a yearly subscription (which may include a free trial) and a one-time lifetime purchase. The name, length, price and what is included are shown in the app before you buy.</li>
  <li>Payment is charged to your Apple Account when you confirm the purchase or, with a free trial, when the trial ends.</li>
  <li>Subscriptions renew automatically for the same period and price unless auto-renew is turned off at least 24 hours before the end of the current period. Your Apple Account is charged for renewal within 24 hours before the end of the current period.</li>
  <li>You can manage or cancel your subscription, and turn off auto-renew, in <strong>iPhone Settings &rarr; [your name] &rarr; Subscriptions</strong>. Canceling stops future renewals; you keep Premium until the end of the period you paid for.</li>
  <li>If a free trial is offered, any unused part of it ends when you buy a subscription. A free trial is available once per Apple Account.</li>
  <li>If a subscription price goes up, Apple tells you in advance and, where required, asks for your consent before the new price applies.</li>
  <li>The lifetime purchase is a one-time payment for Premium for as long as PawSaige is offered on the App Store.</li>
  <li>Purchases are made through Apple and are governed by Apple's <a href="https://www.apple.com/legal/internet-services/itunes/">Media Services Terms and Conditions</a>. We cannot process refunds; to ask for one, visit <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>. To use a purchase on a new iPhone, sign in with the same Apple Account and tap <strong>Restore Purchases</strong>.</li>
  <li>When a subscription ends, the app asks you to subscribe again. Your data stays on your devices and in your own iCloud.</li>
</ul>

<h2>8. Changes to PawSaige</h2>
<p>We may add, change or remove features, routes and content, and we may stop offering PawSaige. We do not guarantee that PawSaige, iCloud sync, widgets or the travel rules download will always be available or free of errors. If we stop offering PawSaige, we will try to give reasonable notice in the app.</p>

<h2>9. Intellectual property</h2>
<p>PawSaige, including its design, text, compiled travel rules, logo and the characters Bruno and Mochi, belongs to us and is protected by law. The Standard EULA gives you a limited, non-transferable license to use the app on Apple devices you own or control. No other rights are granted.</p>

<h2>10. Feedback</h2>
<p>If you send us ideas or suggestions, we may use them without any obligation to you.</p>

<h2>11. No warranty</h2>
<p>To the fullest extent permitted by law, PawSaige is provided "as is" and "as available", without warranties of any kind, whether express or implied, including warranties of accuracy, merchantability, fitness for a particular purpose and non-infringement.</p>

<h2>12. Limitation of liability</h2>
<p>To the fullest extent permitted by law, we are not liable for any indirect, incidental, special, consequential or punitive damages, or for denied boarding or entry, quarantine, fines, extra costs, missed or changed trips, or harm to your pet arising from the use of, or reliance on, PawSaige. Our total liability for any claim relating to PawSaige is limited to the amount you paid for PawSaige Premium in the 12 months before the claim.</p>

<h2>13. Your rights as a consumer</h2>
<p>Nothing in these Terms limits rights you have under consumer protection laws that cannot be waived or limited by contract, including those of your province or state, such as Quebec's Consumer Protection Act. If the law where you live does not allow a limit or exclusion above, it applies to you only as far as that law allows.</p>

<h2>14. Indemnity</h2>
<p>To the extent permitted by law, you agree to compensate us for claims and costs arising from your unlawful use of PawSaige or your breach of these Terms.</p>

<h2>15. Ending these Terms</h2>
<p>You can stop using PawSaige at any time by deleting the app; canceling a subscription is done through Apple as described above. Your license ends automatically if you break these Terms. Sections 3 and 9 to 17 continue after these Terms end.</p>

<h2>16. Apple</h2>
<p>Apple is not a party to these Terms and is not responsible for PawSaige or its content. Apple and its subsidiaries are third-party beneficiaries of the Standard EULA and may enforce it against you. You must comply with applicable U.S. export laws and confirm that you are not in a country under a U.S. government embargo and not on a U.S. government list of prohibited parties.</p>

<h2>17. General</h2>
<p>These Terms, the Standard EULA and the Privacy Policy are the whole agreement between you and us about PawSaige. If any part is found unenforceable, the rest remains in effect. If we do not enforce a part right away, we do not give up the right to do so later. You may not transfer your rights under these Terms; we may transfer ours together with PawSaige. Disputes are governed by the law and courts set out in the Standard EULA, unless the law of the place where you live requires otherwise.</p>

<h2>18. Changes to these Terms</h2>
<p>We may update these Terms. The current version is always on this page with its effective date. If a change is significant, we will tell you in the app or in the release notes before it applies. If you keep using PawSaige after a change takes effect, the updated Terms apply.</p>

<h2>19. Contact</h2>
<p>Questions about these Terms: <a href="mailto:SUPPORT_EMAIL">SUPPORT_EMAIL</a>.</p>
"""

SUPPORT = """
<h1>Support</h1>
<p class="lead">Questions, a problem, or a route you'd like us to add? Email <a href="mailto:SUPPORT_EMAIL">SUPPORT_EMAIL</a>. We usually answer within two business days.</p>

<h2>Purchases</h2>
<details><summary>I bought Premium but the app doesn't show it</summary>
<p>Tap <strong>Restore Purchases</strong> in PawSaige's <strong>Settings</strong> (under PawSaige Premium) or on the Premium screen. Make sure you're signed in with the Apple Account you used to buy.</p></details>
<details><summary>How do I cancel my subscription?</summary>
<p>Open <strong>iPhone Settings &rarr; [your name] &rarr; Subscriptions &rarr; PawSaige</strong> and tap Cancel Subscription, at least 24 hours before the renewal date. You keep Premium until the end of the period you paid for.</p></details>
<details><summary>How do I get a refund?</summary>
<p>Refunds are handled by Apple. Visit <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</p></details>
<details><summary>Can my family use my Premium?</summary>
<p>No. PawSaige Premium isn't shared through Apple's Family Sharing, so each person needs their own subscription or lifetime purchase. Each person's pets and trips stay in their own iCloud.</p></details>

<h2>Your data and iCloud</h2>
<details><summary>Where is my data stored?</summary>
<p>On your iPhone and, if iCloud is on for PawSaige, in your own private iCloud. We can't see it. See the <a href="privacy.html">Privacy Policy</a>.</p></details>
<details><summary>Moving to a new iPhone</summary>
<p>Sign in with the same Apple Account, keep iCloud turned on for PawSaige, and install the app. Your pets, trips and documents come back from iCloud. Large documents may take a few minutes.</p></details>
<details><summary>The app says "Waiting to sync"</summary>
<p>Your changes are saved on the iPhone and sync when you're online and signed in to iCloud. Check that iCloud is turned on for PawSaige in <strong>iPhone Settings &rarr; [your name] &rarr; iCloud</strong>, and that your iCloud storage isn't full.</p></details>
<details><summary>I turned iCloud off for PawSaige and my data disappeared</summary>
<p>When iCloud is turned off for an app, iOS removes that app's synced data from the iPhone. It is still in your iCloud: turn iCloud back on for PawSaige and it returns.</p></details>
<details><summary>Delete all data</summary>
<p><strong>Settings &rarr; Delete all data</strong> removes everything from this iPhone and your iCloud. If iCloud is turned off at that moment, data already in iCloud stays there and comes back when iCloud is turned on again. Turn iCloud on before deleting to remove it everywhere.</p></details>

<h2>Travel plans</h2>
<details><summary>Which routes are supported?</summary>
<p>From the United States and Canada to the European Union, the United Kingdom, Mexico and Türkiye, and coming home to the US or Canada. For other countries PawSaige plans the steps on the US or Canada side and links to the official source for the rest. In the app: <strong>Settings &rarr; Supported routes</strong>.</p></details>
<details><summary>Can I trust the steps and dates?</summary>
<p>Each step comes from an official source, shown with the date we last checked it. Rules change, so always confirm with your vet, your airline and the official authority before you travel.</p></details>
<details><summary>Request a new route</summary>
<p>In the app, tap <strong>Settings &rarr; Request a route</strong>, or email <a href="mailto:SUPPORT_EMAIL?subject=Route%20request">SUPPORT_EMAIL</a> with where you're traveling from and to.</p></details>
<details><summary>I don't get reminders</summary>
<p>Allow notifications in <strong>iPhone Settings &rarr; Notifications &rarr; PawSaige</strong>. You can choose how many days before a deadline you're reminded in PawSaige's Settings.</p></details>
""" + NOTICE

for key, body in (("index", INDEX), ("privacy", PRIVACY), ("terms", TERMS), ("support", SUPPORT)):
    with open(os.path.join(HERE, key + ".html"), "w") as f:
        f.write(page(key, body))
for key, (title, description, _, _, body, picture) in GUIDES.items():
    more = '<h2>More guides</h2>\n<div class="links">\n%s\n</div>\n' % guide_links(skip=key)
    with open(os.path.join(HERE, key + ".html"), "w") as f:
        f.write(page(key, body + more + NOTICE, title, description, "assets/" + picture))
with open(os.path.join(HERE, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for key in list(PAGES) + list(GUIDES):
        f.write("  <url><loc>%s%s</loc></url>\n" % (CONFIG["SITE_URL"], "" if key == "index" else key + ".html"))
    f.write("</urlset>\n")


# The same texts for the app, which shows them on its own pages: headings, paragraphs (Markdown
# for bold and links), bullets, notes and questions with answers.
def inline(fragment):
    text = re.sub(r"<strong[^>]*>(.*?)</strong>", r"**\1**", fragment, flags=re.S)
    def link(m):
        href, label = m.group(1), m.group(2)
        if not re.match(r"^(https?:|mailto:)", href):
            href = CONFIG["SITE_URL"].rstrip("/") + "/" + href
        return "[%s](%s)" % (label, href)
    text = re.sub(r'<a href="([^"]+)"[^>]*>(.*?)</a>', link, text, flags=re.S)
    text = re.sub(r"<[^>]+>", "", text)
    for name in ("SUPPORT_EMAIL",):
        text = text.replace(name, CONFIG[name])
    return " ".join(html.unescape(text).split())


def blocks(body):
    out = []
    pattern = re.compile(r'<h2>(.*?)</h2>|<details><summary>(.*?)</summary>(.*?)</details>|<div class="card[^"]*">(.*?)</div>'
                         r'|<p class="updated">(.*?)</p>|<p[^>]*>(.*?)</p>|<li>(.*?)</li>', re.S)
    for m in pattern.finditer(body):
        h2, q, a, card, updated, para, li = m.groups()
        if h2: out.append({"kind": "heading", "text": inline(h2)})
        elif q: out.append({"kind": "question", "title": inline(q), "text": inline(a)})
        elif card: out.append({"kind": "note", "text": inline(card.replace('</strong>', ':</strong> ', 1) if 'class="label"' in card else card)})
        elif updated: out.append({"kind": "updated", "text": inline(updated)})
        elif para: out.append({"kind": "paragraph", "text": inline(para)})
        elif li: out.append({"kind": "bullet", "text": inline(li)})
    return out


app_pages = {key: {"title": PAGES[key][1], "blocks": blocks(body)}
             for key, body in (("privacy", PRIVACY), ("terms", TERMS), ("support", SUPPORT))}
APP_RESOURCES = os.path.join(HERE, "..", "PawSaige", "Resources")
if os.path.isdir(APP_RESOURCES):  # only next to the app's code, not in the public website copy
    with open(os.path.join(APP_RESOURCES, "LegalPages.json"), "w") as f:
        json.dump(app_pages, f, ensure_ascii=False, indent=1)
    print("built", ", ".join(PAGES), "+ app pages")
else:
    print("built", ", ".join(PAGES))
