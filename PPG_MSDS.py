import csv
import glob
import os
import random
import shutil
import time
from urllib.parse import quote

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOWNLOAD_DIR = os.path.join(BASE_DIR, "MSDS")
TMP_DIR = os.path.join(BASE_DIR, ".msds_tmp")
REPORT_PATH = os.path.join(BASE_DIR, "download_report.csv")

os.makedirs(DOWNLOAD_DIR, exist_ok=True)
os.makedirs(TMP_DIR, exist_ok=True)


def wait_for_download(folder: str, timeout: int = 30) -> str | None:
    deadline = time.monotonic() + timeout
    pattern_pdf = os.path.join(glob.escape(folder), "*.pdf")
    pattern_tmp = os.path.join(glob.escape(folder), "*.crdownload")

    # Wait until a download starts or a PDF appears
    while time.monotonic() < deadline:
        if glob.glob(pattern_tmp) or glob.glob(pattern_pdf):
            break
        time.sleep(0.5)

    # Wait until in-progress downloads finish
    while time.monotonic() < deadline:
        if not glob.glob(pattern_tmp):
            pdfs = glob.glob(pattern_pdf)
            if pdfs:
                return max(pdfs, key=os.path.getmtime)
        time.sleep(0.5)

    return None


def clear_dir(folder: str) -> None:
    for entry in os.scandir(folder):
        if entry.is_file():
            os.remove(entry.path)


raw_input_skus = input("Please enter your product ID(s) separated by comma:\n")
sku_list = [s.strip() for s in raw_input_skus.split(",") if s.strip()]

options = Options()
prefs = {
    "download.default_directory": TMP_DIR,
    "download.prompt_for_download": False,
    "plugins.always_open_pdf_externally": True,
    "download.directory_upgrade": True,
    
}
options.add_experimental_option("prefs", prefs)
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(options=options)
results = []

try:
    for sku in sku_list:
        safe_name = "".join(c if c.isalnum() or c in "-_." else "_" for c in sku)
        dest_path = os.path.join(DOWNLOAD_DIR, f"{safe_name}.pdf")

        if os.path.exists(dest_path):
            print(f"Skipping SKU {sku}: already exists.")
            results.append((sku, "skipped", dest_path))
            continue

        clear_dir(TMP_DIR)
        encoded_sku = quote(sku, safe="")
        url = (
            "https://buyat.ppg.com/EHSDocumentManagerPublic/documentSearchInnerFrame.aspx"
            f"?NameCondition=BeginsWith&NameValue=&CodeCondition=Contains&CodeValue={encoded_sku}"
            "&CompCondition=Contains&CompValue=&Form=5a6203a3352c2bce0000&SortBy=ProductName"
            "&Language=es-MX&SBU=&From=&To=&SuppressSearchControls=False"
            "&AlwaysShowSearchResults=False&PageSize=20&FolderID1=0&FolderID2=0&FolderID3=0"
            "&FolderID4=0&FolderID5=0&FolderID6=0&FolderID7=0&FolderID8=0&FolderID9=0"
            "&FolderID10=0&SearchAllPublicFolders=True"
        )

        print(f"Processing SKU: {sku}")
        driver.get(url)
        time.sleep(random.uniform(1.5, 3.0))

        downloaded_pdf = wait_for_download(TMP_DIR, timeout=30)
        if downloaded_pdf and os.path.getsize(downloaded_pdf) > 0:
            shutil.move(downloaded_pdf, dest_path)
            print(f"Saved: {dest_path}")
            results.append((sku, "downloaded", dest_path))
        else:
            print(f"No PDF downloaded for SKU: {sku}")
            results.append((sku, "missing", ""))
finally:
    driver.quit()
    shutil.rmtree(TMP_DIR, ignore_errors=True)

with open(REPORT_PATH, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["sku", "status", "path"])
    writer.writerows(results)

print(f"Process finished. Report written to {REPORT_PATH}")