import os
import sys
import time
import random
import pandas as pd
import PySimpleGUI as ui
from bs4 import BeautifulSoup
from selenium import webdriver
import chromedriver_autoinstaller
from selenium.webdriver.common.by import By

ui.theme("SystemDefault")
# All the stuff inside your window.
layout = [
    [
        ui.Text(
            text="Janoubco seo bot",
            font=("Arial Bold", 22),
            size=22,
            expand_x=True,
            justification="center",
            pad=32,
        )
    ],
    [ui.Text(text="Sheet url"), ui.Input(expand_x=True)],
    [
        ui.Button(
            "Go", expand_x=True, bind_return_key=True, pad=(22, 22), font=("Arial", 16)
        )
    ],
]
# Create the Window
window = ui.Window("Janoubco seo bot", layout, resizable=True, finalize=True)
# Event Loop to process "events" and get the "values" of the inputs
while True:
    event, values = window.read()
    if event == ui.WIN_CLOSED:
        window.close()
        sys.exit(0)

    if event == "Go":
        if values[0] == "":
            window.close()
            layout = [
                [
                    ui.Text(
                        text="Data input error",
                        font=("Arial Bold", 22),
                        size=22,
                        expand_x=True,
                        justification="center",
                        pad=32,
                    )
                ]
            ]
            window = ui.Window(
                "Janoubco seo bot",
                layout,
                resizable=True,
                finalize=True,
            )
        else:
            window.close()
            sheet_url = values[0]
            break
url = sheet_url.replace("edit#gid=0", "export?format=csv")
if "export?format=csv" not in url and "/edit" in url:
    url = url.split("/edit")[0] + "/export?format=csv"
try:
    df = pd.read_csv(url)
except Exception as e:
    print(e)
    print("Check your internet connection")
    sys.exit(1)
keywords = df["الكلمات"]
links = df["الرابط المطلوب الدخول إلية "]
resultState = df["إذا ما حصل نفس الرابط (1=يوقف بحث في الكلمة 2= يدخل في اي راط يحصله)"]
target_domain = os.environ.get("TARGET_DOMAIN", "janoubco").strip()
if target_domain:
    for l in links:
        if target_domain not in str(l):
            print(f"{l} ==> {target_domain} not in domain")
            sys.exit(1)
datatoexel = []
sites = []
urls = []
chromedriver_autoinstaller.install()
for pos in range(len(keywords)):
    result = ""
    randUrl = ""
    options = webdriver.ChromeOptions()
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)
    driver = webdriver.Chrome(options=options)
    driver.execute_script(
        "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
    )
    driver.execute_cdp_cmd(
        "Network.setUserAgentOverride",
        {
            "userAgent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/108.0.0.0 Safari/537.36"
        },
    )
    driver.get("https://www.google.com/search?q=" + keywords[pos])
    time.sleep(random.randint(5, 20))
    try:
        html = driver.find_element(
            By.XPATH,
            '//*[@id="botstuff"]/div/div[2]',
        ).get_attribute("innerHTML")
        soup = BeautifulSoup(html, "lxml")
        for x in soup.findAll("a"):
            link = str(x.get("href"))
            if "/search?q=" in link:
                urls.append(link)
    except Exception as e:
        pass
    try:
        html = driver.find_element(
            By.XPATH,
            "/html",
        ).get_attribute("innerHTML")
        soup = BeautifulSoup(html, "lxml")
        for x in soup.findAll("a"):
            link = str(x.get("href"))
            if link in links:
                result = link
                driver.get(link)
                time.sleep(random.randint(3, 7) * 60)
            elif "." in link:
                sites.append(link)
    except Exception as e:
        pass
    for url in urls:
        driver.get("https://www.google.com" + url)
        time.sleep(random.randint(5, 20))
        try:
            html = driver.find_element(
                By.XPATH,
                "/html",
            ).get_attribute("innerHTML")
            soup = BeautifulSoup(html, "lxml")
            for x in soup.findAll("a"):
                link = str(x.get("href"))
                if link in links:
                    result = link
                    driver.get(link)
                    time.sleep(random.randint(3, 7) * 60)
                elif "." in link:
                    sites.append(link)
        except Exception as e:
            pass

    if result == "":
        if resultState[pos] == 2 and sites:
            while True:
                rand = random.randint(0, (len(sites) - 1))
                randUrl = sites[rand]
                try:
                    driver.get(randUrl)
                    time.sleep(random.randint(3, 7))
                    datatoexel.append([keywords[pos], randUrl])
                    break
                except Exception as e:
                    pass
    driver.quit()
    urls = []
    sites = []
df = pd.DataFrame(datatoexel, columns=["Url", "random url"])
df.to_excel("random urls.xlsx", sheet_name="new_sheet")
