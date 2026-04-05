import requests
from bs4 import BeautifulSoup
import csv


def main():
    url = " https://realpython.github.io/fake-jobs/"
    page_to_scrape = requests.get(url)
    soup = BeautifulSoup(page_to_scrape.text, "html.parser")
    job_titles = soup.find_all("h2", attrs={"class": "title is-5"})
    companys = soup.find_all("h3", attrs={"class": "subtitle is-6 company"})
    locations = soup.find_all("p", attrs={"class": "location"})
    links = soup.find_all(
        "a", attrs={"class": "card-footer-item", "href": "https://www.realpython.com"}
    )

    list = []
    for i in range(len(job_titles)):
        location_crude = locations[i].text.split("\n")
        location = location_crude[1].strip()
        list.append(
            (
                job_titles[i].text,
                companys[i].text,
                location,
                links[i].get("href"),
            )
        )

    with open("jobs.csv", "w") as f:
        writer = csv.writer(f)
        writer.writerows(list)


if __name__ == "__main__":
    main()
