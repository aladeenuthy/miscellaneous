from bs4 import BeautifulSoup
import requests
import csv

"""Scraping Html files"""

# with open("index.html") as html_file:  # opening an html file
#   soup = BeautifulSoup(html_file, "lxml") # creating a beatiful soup object to work on the html file
"""

Below is to get the first tag that matches the arguments passed 
"""
# article = soup.find("div", class_="article")  # getting the div that houses the Article 1 # searching for the first tag that matches the arguments passed
# headline = article.h1.a.text  # going deep down to get the  headline text in the div which is inside h1 which is inside a
# summary = article.p.text  # going deep down to get the summary text in the div which is in th p tag

"""
Below is to get all tag that matches the arguments passed
"""

# for article in soup.find_all("div", class_="article"):
#   headline = article.h1.a.text
#   summary = article.p.text
#  print(headline)
# print(summary)
# print()


"""
Scraping websites
"""

source = requests.get("http://coreyms.com").text  # getting html source code from specified site

soup = BeautifulSoup(source, "lxml")  # creating a beautiful soup object
artcles = soup.find_all("article")  # finding an article tag that houses all the info we need
# print(artcle.prettify())
# headline = artcle.header.h2.a.text  # going deep down the article tag to get the text for the headline
# summary = artcle.div.p.text  # going deep down the article tag to get the text for the summary
# print(headline)
# print(summary)
vid_id = ""
csv_file = open("../cms.csv", "w")
csv_writer = csv.writer(csv_file)
csv_writer.writerow(["Headline", "Summary", "Youtube link"])
for article in artcles:
    try:
        headline = article.header.h2.a.text
        summary = article.div.p.text
        vid_src = article.find("iframe")["src"]
        vid_id = vid_src.split("/")[4]
        vid_id = vid_id.split("?")[0]
        yt_link = f"https://youtube.com/watch?v={vid_id}"
    except TypeError:
        yt_link = None
    print(headline)
    print(summary)
    print(yt_link)
    print()
    csv_writer.writerow([headline, summary, yt_link])
else:
    csv_file.close()

