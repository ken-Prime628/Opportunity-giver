import requests
from bs4 import BeautifulSoup


def scrape_opportunities():

    url = "https://devpost.com/hackathons"

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    opportunities = []

    for item in soup.select("h3")[:10]:

        opportunities.append({
            "title": item.text.strip(),
            "type": "Hackathon",
            "location": "Global",
            "link": url
        })

    if not opportunities:
        opportunities = [
            {
                "title": "Google Summer of Code",
                "type": "Internship",
                "location": "Remote",
                "link": "https://summerofcode.withgoogle.com/"
            }
        ]

    return opportunities