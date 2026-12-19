import random
import time_manager

def progress_reader():
    with open("progress.txt", "r") as file:
        percent_value = int(file.read())
    return percent_value

def progress_writer(percent_value):
    with open("progress.txt", "w") as file:
        file.write(str(percent_value))

def status_reader():
    with open("status.txt", "r") as file:
        status = file.read().strip()
    return status

def status_writer(status):
    with open("status.txt", "w") as file:
        file.write(status)

percent_value = progress_reader()
print("Uploading README.txt about user...\n")

# A random +-x% ugrás 
if time_manager.update_status in ("UPDATE", "ERROR_EVENT"):
    if time_manager.update_status == "ERROR_EVENT":
        print("Upload timeout (code 7_TMO). Re-establishing connection to remote server...")
    upload_jump = random.randint(-5, 5)

    if upload_jump == 0:
        print("README.txt has been corrupted. Upload will automatically restart in 24 hours.")

    # A limitek és bounce-back
    else:
        checking_value = percent_value + upload_jump

        if checking_value >= 100:
            print("Overupload error (code 7_OUL). Recovering data from last checkpoint...")
            recovery_drop = random.randint(5, 7)
            percent_value = percent_value - recovery_drop

        elif checking_value <= 0:
            print("File disappeared error (code 7_FNF). Restarting upload from new directory...")
            recovery_boost = random.randint(2, 10)
            percent_value = percent_value + recovery_boost

        else:
            percent_value = checking_value

        progress_writer(percent_value)
    time_manager.save_last_update(time_manager.get_current_time())

# ASCII feltöltés bar
def upload_bar(percent_value):
    bar_length = 25
    filled = round(bar_length * (percent_value / 100))
    empty = bar_length - filled
    bar = "[" + "#" * filled + "-" * empty + "]" + " " + str(percent_value) + "%"
    return bar

print(upload_bar(percent_value))
