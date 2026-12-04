#!/usr/bin/env python3
"""Builds the PawSaige legal and support pages from the texts below.

Fill in SELLER_NAME and SUPPORT_EMAIL in site.json, then run: python3 build.py
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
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
  <span>&copy; 2026 SELLER_NAME &middot; PawSaige</span>
  <a href="privacy.html">Privacy</a><a href="terms.html">Terms</a><a href="support.html">Support</a>
</div></footer>"""


def page(key, body):
    title = "PawSaige – Travel With Pets" if key == "index" else "%s · PawSaige" % PAGES[key][1]
    html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="PawSaige plans pet travel from the US and Canada: every step and deadline, from official sources, plus your pet's health records.">
<link rel="icon" href="assets/favicon.png">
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
""" % (title, header(key), body.strip(), FOOTER)
    for name in ("SELLER_NAME", "SUPPORT_EMAIL"):
        html = html.replace(name, CONFIG[name])
    return html


UPDATED = '<p class="updated">Effective %s</p>' % CONFIG["EFFECTIVE"]

INDEX = """
<div class="hero">
  <img src="assets/logo.png" alt="">
  <div>
    <h1>PawSaige – Travel With Pets</h1>
    <p class="lead">Every step and deadline for traveling with your dog or cat, from official sources. Your pet's health records in one place.</p>
  </div>
</div>
<p>PawSaige plans trips from the United States and Canada to the European Union, the United Kingdom, Mexico, Türkiye and back: microchip, rabies vaccination, waiting periods, health certificates, official endorsements and parasite treatments, each with a date, a reminder and a link to the official source.</p>
<p>No account, no ads, no tracking. Your data stays on your iPhone and in your own iCloud.</p>
<div class="links">
  <a href="privacy.html"><strong>Privacy Policy</strong><span>We don't collect your data.</span></a>
  <a href="terms.html"><strong>Terms of Use</strong><span>License, subscriptions and limits.</span></a>
  <a href="support.html"><strong>Support</strong><span>Questions, restoring purchases, iCloud.</span></a>
</div>
""" + NOTICE

PRIVACY = "<h1>Privacy Policy</h1>\n" + UPDATED + """
<div class="card"><strong>In short:</strong> PawSaige does not collect, sell or share your personal data. There is no account, no analytics, no advertising and no third-party tracking code in the app. What you enter stays on your iPhone and, if you use iCloud, in your own private iCloud storage, which we cannot see.</div>

<p>This policy explains how the PawSaige app for iPhone ("PawSaige", "the app") handles information. PawSaige is published by SELLER_NAME ("we", "us").</p>

<h2>Information you enter</h2>
<p>Your pets' profiles (name, species, breed, birth date, microchip number, photo), health records (vaccinations, titer tests, parasite treatments, medications, vet visits, weight), trips and scanned documents are stored:</p>
<ul>
  <li><strong>On your iPhone</strong>, protected by the iPhone's data protection.</li>
  <li><strong>In your private iCloud database</strong>, if iCloud is turned on for PawSaige. Apple stores and syncs this data under your Apple Account and Apple's <a href="https://www.apple.com/legal/privacy/">Privacy Policy</a>. We have no access to your private iCloud data.</li>
</ul>
<p>We never receive this information. We don't run any server that stores user data.</p>

<h2>Travel rules</h2>
<p>PawSaige downloads its travel rules (the steps and deadlines for each route) from a public, read-only database in Apple's iCloud. The download contains no information about you or your pets. A copy of the rules is also built into the app so it works offline.</p>

<h2>Camera, photos and files</h2>
<p>The camera, photo library and Files are used only when you choose to scan or add a document or a pet photo. Text in scanned documents is read on your iPhone, to suggest dates; it is not sent anywhere.</p>

<h2>Notifications</h2>
<p>Reminders are scheduled on your iPhone as local notifications. No push notification service or server is involved.</p>

<h2>Purchases</h2>
<p>Subscriptions and the lifetime purchase are processed by Apple through the App Store. We don't receive your name, payment details or Apple Account information. The app checks on your iPhone whether you have Premium.</p>

<h2>Trip File PDF and sharing</h2>
<p>A Trip File is created on your iPhone. It is shared only if you share it yourself, for example by AirDrop, Mail or Messages.</p>

<h2>Contacting us</h2>
<p>If you email us (for support or to request a route), we receive your email address and what you write. We use it only to reply, and we delete it when you ask. "Request a route" opens an email in your own mail app; nothing is sent unless you send it.</p>

<h2>App Privacy label</h2>
<p>On the App Store, PawSaige is labeled <strong>Data Not Collected</strong>.</p>

<h2>Deleting your data</h2>
<ul>
  <li>In the app, <strong>Settings &rarr; Delete all data</strong> removes your pets, trips, records and documents from this iPhone and from your iCloud.</li>
  <li>If iCloud is turned off for PawSaige when you delete, data already in iCloud stays there and can return when iCloud is turned on again. To remove it, turn iCloud on first, or delete it in <strong>iPhone Settings &rarr; [your name] &rarr; iCloud &rarr; Manage Account Storage</strong>.</li>
  <li>Deleting the app removes the data on that iPhone; a copy in iCloud stays until you delete it.</li>
</ul>

<h2>Children</h2>
<p>PawSaige is not directed at children under 13, and we don't knowingly collect information from anyone, including children.</p>

<h2>Your rights</h2>
<p>Because we don't collect or hold your personal data, there is nothing for us to sell, share, access, correct or delete on our side. This applies to rights under laws such as the California Consumer Privacy Act and Canada's PIPEDA. If you have a question about your data, email us and we'll answer.</p>

<h2>Changes</h2>
<p>If this policy changes, we'll update this page and its effective date. Significant changes will also be noted in the app's release notes.</p>

<h2>Contact</h2>
<p>Email <a href="mailto:SUPPORT_EMAIL">SUPPORT_EMAIL</a> (SELLER_NAME).</p>
"""

TERMS = "<h1>Terms of Use</h1>\n" + UPDATED + """
<p>PawSaige is licensed to you under Apple's <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Licensed Application End User License Agreement</a> (the "Standard EULA"). The terms below are in addition to the Standard EULA and explain what PawSaige is and is not. The app is provided by SELLER_NAME ("we", "us"). By using PawSaige you agree to the Standard EULA and to these terms.</p>

""" + NOTICE + """

<h2>1. A planning tool</h2>
<ul>
  <li>PawSaige helps you plan and remember the steps for traveling with a pet. It does not issue health certificates, pet passports, import permits or any other official document. Nothing it shows or creates, including the Trip File PDF, is an official document.</li>
  <li>PawSaige does not give veterinary, medical or legal advice. It does not recommend vaccines, doses or treatments; it keeps track of the dates you and your vet enter.</li>
  <li>The official requirements are set by authorities such as USDA APHIS, the CDC, the Canadian Food Inspection Agency (CFIA), the destination country and your airline. Only they, and your accredited veterinarian, can confirm what your pet needs.</li>
</ul>

<h2>2. Travel rules can change</h2>
<p>We compile the travel rules from official sources and show, for each step, the source and the date we last checked it. Rules can change at any time, sometimes without notice, and may be applied differently at the border. Routes marked "Partial" are not fully verified. We do not guarantee that the rules in the app are complete, current or correct for your situation.</p>

<h2>3. Your responsibility</h2>
<p>You are responsible for checking every requirement with the official authority, your vet and your airline before you travel, for the accuracy of what you enter, and for meeting all entry and exit requirements. We are not responsible for denied boarding or entry, quarantine, fines, extra costs, missed trips or any harm to your pet resulting from the use of the app.</p>

<h2>4. Premium</h2>
<ul>
  <li>PawSaige Premium is offered as a monthly subscription, a yearly subscription (which may include a free trial) and a one-time lifetime purchase. Prices are shown in the app before you buy.</li>
  <li>Subscriptions renew automatically unless canceled at least 24 hours before the end of the current period. Your Apple Account is charged within 24 hours before the renewal. You can manage or cancel a subscription in <strong>iPhone Settings &rarr; [your name] &rarr; Subscriptions</strong>.</li>
  <li>If a free trial is offered, any unused part of it ends when you buy a subscription.</li>
  <li>Payments, refunds and Family Sharing are handled by Apple under its terms. To ask for a refund, visit <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</li>
</ul>

<h2>5. No warranty and limits of liability</h2>
<p>As stated in the Standard EULA, the app is provided "as is" and "as available", without warranties of any kind, to the fullest extent permitted by law. To the fullest extent permitted by law, we are not liable for any indirect, incidental, special or consequential damages, or for any loss arising from reliance on the travel rules or reminders in the app. Some jurisdictions don't allow certain exclusions, so some of these limits may not apply to you.</p>

<h2>6. Changes</h2>
<p>We may update these terms. The current version is always on this page with its effective date. If you keep using PawSaige after a change, the updated terms apply.</p>

<h2>Contact</h2>
<p>Email <a href="mailto:SUPPORT_EMAIL">SUPPORT_EMAIL</a> (SELLER_NAME).</p>
"""

SUPPORT = """
<h1>Support</h1>
<p class="lead">Questions, a problem, or a route you'd like us to add? Email <a href="mailto:SUPPORT_EMAIL">SUPPORT_EMAIL</a>. We usually answer within two business days.</p>

<h2>Purchases</h2>
<details><summary>I bought Premium but the app doesn't show it</summary>
<p>Tap <strong>Restore Purchases</strong> in PawSaige's Settings or on the Premium screen. Make sure you're signed in with the Apple Account you used to buy.</p></details>
<details><summary>How do I cancel my subscription?</summary>
<p>Open <strong>iPhone Settings &rarr; [your name] &rarr; Subscriptions &rarr; PawSaige</strong> and tap Cancel Subscription, at least 24 hours before the renewal date. You keep Premium until the end of the period you paid for.</p></details>
<details><summary>How do I get a refund?</summary>
<p>Refunds are handled by Apple. Visit <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</p></details>
<details><summary>Can my family use my Premium?</summary>
<p>With Apple's Family Sharing, members of your family group can use Premium on their own iPhones. Each person's pets and trips stay in their own iCloud.</p></details>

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
<p>Allow notifications in <strong>iPhone Settings &rarr; Notifications &rarr; PawSaige</strong>. Trip reminders need Premium; vaccination and medication reminders are free.</p></details>
""" + NOTICE

for key, body in (("index", INDEX), ("privacy", PRIVACY), ("terms", TERMS), ("support", SUPPORT)):
    with open(os.path.join(HERE, key + ".html"), "w") as f:
        f.write(page(key, body))
print("built", ", ".join(PAGES))
