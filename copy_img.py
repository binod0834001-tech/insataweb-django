import os
import shutil

os.makedirs('posts/static/images', exist_ok=True)
download_dir = '/data/data/com.termux/files/home/storage/shared/Download/'

found = False
if os.path.exists(download_dir):
    for file in os.listdir(download_dir):
        if file.lower().endswith(('.jpg', '.jpeg', '.png')):
            src = os.path.join(download_dir, file)
            shutil.copy(src, 'posts/static/images/profile.jpg')
            shutil.copy(src, 'posts/static/images/post1.jpg')
            print(f"Success! '{file}' ko profile.jpg aur post1.jpg bana diya gaya hai.")
            found = True
            break

if not found:
    print("Download folder mein koi image nahi mili! Kripya ek photo Download folder mein rakhein.")
