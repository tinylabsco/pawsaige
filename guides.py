"""Country guides for the website. Facts come from the app's rules (rules-v1.json) and the official pages linked in each step."""

APHIS_FR = "https://www.aphis.usda.gov/pet-travel/us-to-another-country-export/pet-travel-us-france"
EU_ENTRY = "https://food.ec.europa.eu/animals/live-animal-movements/dogs-cats-and-ferrets/bringing-pet-eu-non-eu-country_en"
FR_DOGS = "https://www.service-public.gouv.fr/particuliers/vosdroits/F1839?lang=en"
CDC_LOW = "https://www.cdc.gov/importation/dogs/rabies-free-low-risk-countries.html"
CDC_IN = "https://www.cdc.gov/importation/bringing-an-animal-into-the-us/index.html"


def step(n, title, when, text, *sources):
    links = " · ".join('<a href="%s">%s</a>' % (url, name) for name, url in sources)
    return """<li><span class="num">%d</span><div><h3>%s</h3><p class="when">%s</p>%s
<p class="src">Source: %s</p></div></li>""" % (n, title, when, text, links)


FRANCE = """
<p class="crumbs"><a href="./">Home</a> / Guides</p>
<div class="guide-hero">
  <div>
    <h1>Flying to France from the US with a dog or cat</h1>
    <p class="lead">Five steps, in the right order, with the dates that matter.</p>
    <p class="updated">Checked against official sources on December 30, 2026</p>
  </div>
  <img src="assets/guide-france.jpg" width="896" height="1152" alt="Watercolor of a French Bulldog at a Paris café table, the Eiffel Tower behind him">
</div>

<div class="card"><strong>The short version:</strong> microchip first, then the rabies vaccine, then a wait of at least 21 days. Your vet completes the EU health certificate, and USDA endorses it in the 10 days before you arrive. The order matters: a rabies shot given before the microchip doesn't count.</div>

<p>This guide is for people flying from the United States to France with up to five of their own dogs or cats, not for sale or a change of owner.</p>

<h2>The five steps</h2>
<ol class="steps">
""" + step(1, "Microchip", "Before the rabies vaccine",
    "<p>Your pet needs a microchip that meets the ISO 11784 and 11785 standards, usually 15 digits. If yours is a different type, ask your vet: you may need a second chip or your own scanner.</p>",
    ("USDA APHIS", APHIS_FR)) + step(2, "Rabies vaccine", "At 12 weeks old or later",
    "<p>The vaccine must still be valid on the day you arrive. USDA notes that Nobivac NXT Rabies does <strong>not</strong> meet EU rules, so ask your vet which product they use.</p>",
    ("European Commission", EU_ENTRY), ("USDA APHIS", APHIS_FR)) + step(3, "Wait at least 21 days", "Counted from the first valid rabies shot",
    "<p>Some vaccine makers ask for longer, for example 30 days. A booster given on time needs no new wait, but if the vaccine lapsed by even one day, the wait starts again.</p>",
    ("European Commission", EU_ENTRY), ("USDA APHIS", APHIS_FR)) + step(4, "EU health certificate", "From 30 days before you arrive",
    "<p>A USDA-accredited vet completes the EU non-commercial health certificate. Not every vet is accredited, so check when you book. You, or someone you name in writing, must travel within five days of your pet.</p>",
    ("USDA APHIS", APHIS_FR)) + step(5, "USDA endorsement", "In the 10 days before you arrive",
    "<p>USDA has to endorse the certificate, and the printed original travels with your pet. This is the tightest window, so allow time for mailing it back.</p>",
    ("USDA APHIS", APHIS_FR)) + """
</ol>

<h2>An example: arriving Saturday, June 12</h2>
<table>
  <tr><th>What</th><th>When</th></tr>
  <tr><td>Microchip, then first rabies shot</td><td>May 22 at the very latest. A few weeks earlier is much safer.</td></tr>
  <tr><td>Vet completes the EU certificate</td><td>May 13 or later</td></tr>
  <tr><td>USDA endorses it</td><td>June 2 or later</td></tr>
  <tr><td>Arrive in France</td><td>June 12</td></tr>
</table>

<div class="card app">
  <div class="iphone"><img src="assets/app-plan.jpg" width="552" height="1200" alt="A trip to Paris in the app: each step with its dates and its official source"></div>
  <div>
    <h2>Get these dates for your own trip</h2>
    <p>Enter your travel day and the app works out every date, reminds you before each deadline and plans the way home too.</p>
    <a href="APP_STORE_URL"><img class="badge" src="assets/app-store-badge.svg" alt="Download on the App Store"></a>
    <p class="small">For iPhone, in the US and Canada. Needs a subscription or a one-time purchase; the yearly plan starts with 7 free days.</p>
  </div>
</div>

<h2>Before you book</h2>
<ul>
  <li><strong>Some dogs can't enter.</strong> Bringing a &ldquo;category 1&rdquo; dog into France is an offense. That covers pit bull, boerboel and Tosa types without a recognized pedigree. American Staffordshire Terriers, Rottweilers and pedigreed Tosas are &ldquo;category 2&rdquo;, with extra rules. <a href="FR_DOGS">Service-Public.fr</a></li>
  <li><strong>Your airline has its own rules</strong> on cabin size, weight, breeds and heat. Ask before you buy the ticket.</li>
  <li><strong>Going on to Finland, Ireland, Malta, Norway or Northern Ireland?</strong> Dogs also need a tapeworm treatment 24 to 120 hours before entering. France doesn't ask for it. <a href="EU_ENTRY">European Commission</a></li>
</ul>

<h2>Coming home to the US</h2>
<ul>
  <li><strong>Dogs:</strong> fill in the free CDC Dog Import Form, one per dog. You can do it on the day of travel. Your dog must be at least 6 months old, have a microchip and look healthy on arrival. This applies if your dog has only been in countries CDC lists as low-risk in the past 6 months. <a href="CDC_LOW">CDC</a></li>
  <li><strong>Cats:</strong> must look healthy on arrival. CDC doesn't ask for proof of rabies vaccination. Hawaii and Guam have their own rules. <a href="CDC_IN">CDC</a></li>
</ul>

<h2>Common questions</h2>
<details><summary>How early should I start?</summary><p>If your pet has no microchip or valid rabies vaccine yet, we'd start at least two months ahead. The 21-day wait can't be shortened.</p></details>
<details><summary>My dog was vaccinated before getting the microchip. What now?</summary><p>That shot doesn't count for the EU. Your pet needs the microchip, a new rabies vaccine, and then the 21-day wait.</p></details>
<details><summary>Can we visit other EU countries on the same certificate?</summary><p>Yes, for up to 6 months after you enter the EU, as long as the rabies vaccine stays valid. Dogs need the tapeworm treatment before the countries listed above.</p></details>
<details><summary>Are the steps different for cats?</summary><p>No. The five steps to France are the same for dogs and cats. Only the trip home differs.</p></details>
""".replace("FR_DOGS", FR_DOGS).replace("EU_ENTRY", EU_ENTRY).replace("CDC_LOW", CDC_LOW).replace("CDC_IN", CDC_IN)

# file name: (page title, search description, link title, link text, body)
GUIDES = {
    "usa-to-france-with-a-dog-or-cat": (
        "Flying to France with a Dog or Cat from the US: Steps and Dates",
        "What your dog or cat needs to fly from the US to France: microchip, rabies vaccine, 21-day wait, EU health certificate and USDA endorsement, with dates and official sources.",
        "US to France", "Five steps for dogs and cats, with dates.", FRANCE),
}
