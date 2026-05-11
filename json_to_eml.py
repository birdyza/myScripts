#!/usr/bin/env python3
import json
from email.message import EmailMessage
from email.utils import formatdate
from datetime import datetime

#adjust your desired input and output file names here
JSON_PATH = "<filename>.json"
OUTPUT_EML = "output.eml"
MESSAGE_INDEX = 0  #if the json is a list of messages, 0 = first message, 1 = second, etc.

def to_rfc2822_date(dt_str):
    #this is the date format we use in our eml, adjust if needed
    if not dt_str:
        return formatdate(localtime=True)
    try:
        dt = datetime.strptime(dt_str, "%Y-%m-%d %H:%M:%S")
        return formatdate(dt.timestamp(), localtime=False)
    except:
        return formatdate(localtime=True)  # fallback to now


def main():
    with open(JSON_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    # sedna exports can be a list or single object
    if isinstance(data, list):
        msg_data = data[MESSAGE_INDEX]
    else:
        msg_data = data

    #these are the fields I want to extract, adjust if you want more
    from_name = msg_data.get("from_name") or ""
    from_email = msg_data.get("from_email") or "unknown@example.com"
    subject = msg_data.get("subject") or "(no subject)"
    internet_message_id = msg_data.get("message_id")
    to_header = msg_data.get("to") or "undisclosed-recipients:;"
    body_text = msg_data.get("body_text") or ""
    body_html = msg_data.get("body_html") or ""
    sent_date = msg_data.get("sent_date") or msg_data.get("received_date") or ""

    # build the eml
    eml = EmailMessage()
    eml["From"] = f"{from_name} <{from_email}>" if from_name else from_email
    eml["To"] = to_header
    eml["Subject"] = subject
    eml["Date"] = to_rfc2822_date(sent_date)
    if internet_message_id:
        eml["Message-ID"] = str(internet_message_id)

    # consider plain text + html, html only, or plain text only
    if body_text and body_html:
        eml.set_content(body_text)
        eml.add_alternative(body_html, subtype="html")
    elif body_html:
        eml.set_content("This message contains an HTML body.")
        eml.add_alternative(body_html, subtype="html")
    else:
        eml.set_content(body_text)

    with open(OUTPUT_EML, "wb") as f:
        f.write(bytes(eml))

    print(f"CONVERSION DONE -> {OUTPUT_EML}")

#runs main() when called directly, not when imported
if __name__ == "__main__":
    main()