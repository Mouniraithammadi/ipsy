from selenium import webdriver
from querys import getUsersIds, query ,insertUser , getProductIds
import requests
chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument('--headless')
driver = webdriver.Chrome(options=chrome_options)
with open("js/info.js", "r") as f:
    js_code = f.read()

def request(number):
    url = "https://www.ipsy.com/product/p-ldp17n3fczv3206x/reviews"

    querystring = {"offset": "0", "limit": number}

    payload = ""
    headers = {
        "cookie": "JSESSIONID=A1CE17F51451E1B9104DE18C4DA90F7C; ipsrmtkn=true; AWSELB=D5A7A735049F71C6BB8E6E9C91BD267E4701D7B308596086C4E7D64311ECA3CA9DFCE4CEB1825705C2C1B9508C77007806D8D9DEB7CCD199CC375EFC0421A9C5A5128D5549; AWSELBCORS=D5A7A735049F71C6BB8E6E9C91BD267E4701D7B308596086C4E7D64311ECA3CA9DFCE4CEB1825705C2C1B9508C77007806D8D9DEB7CCD199CC375EFC0421A9C5A5128D5549; ipstr=itr-456ce35a-0729-45fc-bddf-d3a19a538d53; ipcur=%22%7B%5C%22sid%5C%22%3A%5C%22%5C%22%2C%5C%22host%5C%22%3A%5C%22www.ipsy.com%5C%22%2C%5C%22sessionId%5C%22%3A%5C%22f6b49543-4402-442e-83a0-de01397d4e0d%5C%22%2C%5C%22lastUpdated%5C%22%3A1683890246%2C%5C%22cid%5C%22%3A%5C%22%5C%22%7D%22; x-ipsy-csrf=ee8dce47-69b0-4324-a620-3eb1e2a134b7; ipref=%22fvt%3D1683890246369%7Cref%3Dnone%7Csid%3D%7Ccid%3D%7Ctid%3Ditr-456ce35a-0729-45fc-bddf-d3a19a538d53%7Chost%3Dwww.ipsy.com%7Cv%3D2%22; assigned_cohorts=coh-ko4iznkyh758ps%2Ccoh-kug04pkg1vtp7is%2Ccoh-leq6o0zk-ermmo94%2Ccoh-leyazq1t-gbj79d0; ipsy_experiments=%22%7B%5C%22ex-ko4ixdbx-b6nmpz%5C%22%3A%5C%22coh-ko4iznkyh758ps%5C%22%2C%5C%22ex-leq6mahllkdylon%5C%22%3A%5C%22coh-leq6o0zk-ermmo94%5C%22%2C%5C%22ex-leyaziguxe3kq3g%5C%22%3A%5C%22coh-leyazq1t-gbj79d0%5C%22%2C%5C%22ex-kug04pjea6va7ir%5C%22%3A%5C%22coh-kug04pkg1vtp7is%5C%22%7D%22"}

    response = requests.request("GET", url, data=payload, headers=headers, params=querystring)

    return dict(response.json())
def getFirstData(Id):
    driver.get(f"https://www.ipsy.com/product/{Id}/")
    q = "var dict = document.querySelector('.accordion-label')" \
        ".querySelector('span').nextElementSibling.nextElementSibling" \
        ".textContent ; return dict"
    number = int(str(driver.execute_script(q)).replace("(","").replace(")",""))
    users =  request(number).get("data")

    data = []
    data.append("this is the first data 'userId' , 'userName' , 'userImage'")
    for user in users:
        row = {}
        row["user_id"] = user["userId"]
        print("user id     >>>>>>    " + str(user["userId"]))
        row["name"] = user["userName"]
        print("userName     >>>>>>    " + str(user["userName"]))
        row["img_src"] = user["userImage"]
        print("userImage     >>>>>>    " + str(user["userImage"]))
        data.append(row)

    return data

def getSecondDats(name):
    driver.get(f'https://www.ipsy.com/profile/{name}')
    data = driver.execute_script(js_code)
    return dict(data)
def run():
    products = getProductIds()
    x = 0
    for Id in products:
        firstdata = getFirstData(Id)
        name = str(firstdata["userName"]).split(" ")[0]
        getSecondDats(name)



        print(Id)
        print(x)
        x = + 1








