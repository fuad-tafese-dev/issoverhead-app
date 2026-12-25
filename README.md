# ISS Overhead Notifier

This is a Python script that emails me when the International Space Station is passing over my location at night, so I can go outside and look for it.

Every 60 seconds it checks the ISS position from the Open Notify API. If the station is within 5 degrees of my latitude and longitude, it checks the sunrise/sunset API to make sure it is dark. If both are true, it sends me an email through Gmail's SMTP server saying "Look Up".

Combining two APIs with a condition like this was a nice step up from single-API projects.

## How to run it

You need Python:

```
pip install requests
python main.py
```

Set your own `MY_LAT`, `MY_LONG`, `MY_EMAIL`, and `MY_PASSWORD` values before running. Important: keep your email password in an environment variable or a local file that is not committed to GitHub — never push real passwords to a public repo.

Fuad Tafese — github.com/fuad-tafese-dev
