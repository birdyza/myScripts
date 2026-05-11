import extract_msg
import sys
import os

def convert(msg_path):
    # check the file actually exists
    if not os.path.exists(msg_path):
        print(f"file not found: {msg_path}")
        sys.exit(1)

    # open the .msg file
    msg = extract_msg.openMsg(msg_path)
    
    #just indicating extention
    eml_path = os.path.splitext(msg_path)[0] + ".eml"

    with open(eml_path, "w", encoding="utf-8") as f:
        #write the email headers e.g. from, to, subject, date etc). If the full header is available, write that, otherwise write what we can from the msg properties.
        if msg.header:
            f.write(str(msg.header))
        else:
            # fallback if full header isn't available
            f.write(f"From: {msg.sender}\n")
            f.write(f"To: {msg.to}\n")
            f.write(f"Subject: {msg.subject}\n")
            f.write(f"Date: {msg.date}\n")

        # blank line between headers and body (required for eml format)
        f.write("\n")
        
        # write the email body
        if msg.body:
            f.write(msg.body)

    print(f"done -> {eml_path}")
    msg.close()

#runs when called directly, not when imported
if __name__ == "__main__":
    # make sure a file was passed in e.g. python3 msg_to_eml.py <yourfile>.msg
    if len(sys.argv) < 2:
        print("usage: python3 msg_to_eml.py <yourfile>.msg")
        sys.exit(1)

    convert(sys.argv[1])

#you need to run this first to install the extract-msg library, which is used to read .msg files. 
# python3 -m venv ~/msg-env
# source ~/msg-env/bin/activate
# pip3 install extract-msg
# pip3 install extract-msg --break-system-packages