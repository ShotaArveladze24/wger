# wger + Pineapple coach

This branch (`pineapple`) of the ShotaArveladze24/wger fork is wger 2.7 plus a **coach** (`wger/coach`):

* **Plan wizard** (`/<lang>/coach/plan/new/`): level (beginner / intermediate), goal (muscle, strength, fitness),
  equipment (none, dumbbells, gym), 2–5 days a week and 4–12 weeks. It creates a normal wger routine (days, slots,
  sets/reps/rest/RiR) from 50 curated exercises, plus a summary page with form cues and videos.
* **YouTube videos per exercise**: 100 curated videos (one English, one Italian for each of the 50 exercises,
  `videos.py`), and anybody can add more to any exercise: by YouTube search or by pasting a link.
  A "▶ YouTube videos" button appears on wger's own exercise pages.
* **Playlists**: personal YouTube playlists, played on the page or opened on YouTube; one click makes a playlist
  with every exercise of a plan.
* **Italian and Spanish**: wger itself is translated; the coach has its own catalogues
  (`wger/coach/locale/{it,es}/LC_MESSAGES/django.po`) and Italian and Spanish (`catalogue_es.py`) names and cues for the
  curated exercises. Pages open in the language the person chose in the hub (`X-Hub-Lang`).
* **Pineapple Hub sign-in** (`wger/coach/hub.py`): with `HUB_SECRET` set, only requests from the hub are answered
  and each person is signed in as `hub-<telegram id>` (the hub admin is a wger superuser).

Deployment: `extras/pineapple/` (Dockerfile on top of `wger/server:2.7.0`, docker compose with PostgreSQL, Redis
and nginx on 127.0.0.1:8008). On the Pi it is installed by `deploy/wger/install.sh` of the mini-pineapple repo.

Settings module: `settings.pineapple` (wger's `settings.main` + the coach).
