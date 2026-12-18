# DRX – Pilot & PC Rents (single-page Django site)

## Install and run on Windows (Python 3.12 or newer)
Open Command Prompt inside the extracted `drx_website` folder:

    py -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py runserver

Open http://127.0.0.1:8000 (keep the window open). Opening the .html file directly will not work.
`migrate` creates the database and adds the four contacts.

## Admin dashboard (edit the whole site)
At the very bottom of the page, in the footer's right corner, there is a small faint circle. Click it,
log in with your superuser account and the dashboard opens (also at /dashboard/). Tabs: Site & Icon
(title, brand, badge, tagline, icon, section titles, sale banner), PC Rates, Pilot Rates, How to Inquire,
Why Us, Music, Contacts (photos), Password. Every row can be edited, reordered, hidden (Active) or deleted; the
last blank card adds a new one. Log out with the button at the top.

## Music
Dashboard > Music: add a song by uploading an audio file (mp3, ogg, wav, m4a; up to 4 MB) or pasting a direct
audio link (use a link for bigger files). Songs play in order and loop. The player has one play/pause button, a time slider to jump anywhere in the song, volume, and a ☰ list with a search box. Visitors tap the round ♪ button at the
bottom-left to start (browsers do not allow autoplay). The ▾ button minimizes the player to a small faint dot. With no active songs the button is hidden.

## Profile pictures, contacts and site text (Django admin, optional)
Go to http://127.0.0.1:8000/admin/ and log in. Under DRX website, open Contacts,
pick an account, choose a Photo and click Save. Names, usernames, links, order and
active/inactive are edited there too. Site settings holds the brand name, badge and tagline.

## Background video
Overwrite `static/videos/background.mp4` (H.264 MP4), then press Ctrl+F5.
`static/images/fallback.jpg` is shown if the video cannot load.

## Animations or video not showing?
The site follows the reduced-motion setting. On Windows turn on
Settings > Accessibility > Visual effects > Animation effects.

This setup is for your own computer. Before hosting it publicly, set DEBUG = False,
a new SECRET_KEY, your domain in ALLOWED_HOSTS, and a server for media files.

## Hosting on Vercel (dara-ryuno-bx.vercel.app)
Set these environment variables in the Vercel project: SECRET_KEY, AUTO_MIGRATE=1,
DJANGO_SUPERUSER_USERNAME, DJANGO_SUPERUSER_PASSWORD, and DATABASE_URL (a Postgres database,
for example Neon from the Vercel Marketplace). Uploaded profile pictures are stored in that database.
Add your own domain later under Project > Settings > Domains, and list it in EXTRA_HOSTS.
