import requests
from datetime import datetime
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import time

sender_email = "mensurzubeyr87@gmail.com"
password = "oumw zcxq klbj jxcn"
receiver_email = "fuadtafese26@gmail.com"

message = MIMEMultipart()
message["From"] = sender_email
message["To"] = receiver_email
message["Subject"] = "ISS IS ABOVE TOU"

# Email body
body = "The ISS is above and the time is night so go out and see her"
message.attach(MIMEText(body, "plain"))

MY_LAT = -12.2648 # Your latitude
MY_LONG = -141.5497 # Your longitude

response = requests.get(url="http://api.open-notify.org/iss-now.json")
response.raise_for_status()
data = response.json()

iss_latitude = float(data["iss_position"]["latitude"])
iss_longitude = float(data["iss_position"]["longitude"])

#Your position is within +5 or -5 degrees of the ISS position.
def is_iss_close_to_my_current_position():
    if ((MY_LAT - 10) < iss_latitude <(MY_LAT + 10)) and ((MY_LONG - 10) < iss_longitude <(MY_LONG + 10)):
        return True
    else:
        return False

parameters = {
    "lat": MY_LAT,
    "lng": MY_LONG,
    "formatted": 0,
}

response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
response.raise_for_status()
data = response.json()
sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])
length_of_night = 24 - (sunset - sunrise)
night = []
for n in range(length_of_night):
    sunset+= 1
    if sunset == 24:
        sunset = 0
    night.append(sunset)


time_now = datetime.now()

#If the ISS is close to my current position
# and it is currently dark
# Then send me an email to tell me to look up.

while 1 > 0:

        if is_iss_close_to_my_current_position() and time_now.hour in night:
            try:
                with smtplib.SMTP("smtp.gmail.com", 587) as server:
                    server.starttls()  # Secure the connection
                    server.login(sender_email, password)  # Login
                    server.sendmail(sender_email, receiver_email, message.as_string())
                    print("✅ Email sent successfully!")
            except Exception as e:
                print("❌ Failed to send email:", e)
        time.sleep(60)


# BONUS: run the code every 60 seconds.



