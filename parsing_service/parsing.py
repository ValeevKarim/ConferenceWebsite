import requests
from bs4 import BeautifulSoup
import pymongo
from datetime import datetime, date


def parse_to_db():
    base_url = 'http://www.wikicfp.com/cfp/call?conference='
    urls = ['artificial%20intelligence', 'computer%20science',
            'machine%20learning', 'education', 'law']
    for i, url in enumerate(urls, start=1):
        response = requests.get(base_url + url)
        html = response.text
        parsing_date = datetime.now()

        myclient = pymongo.MongoClient("mongodb://mongodb:27017/")
        mydb = myclient['conference']
        mycol = mydb['conferences']
        if mycol.find_one({"_id": 1}) is None:
            mycol.insert_one({"_id": i, "name": '_'.join(url.split('%20')), "html": html, "date": parsing_date})
            print('inserted data', parsing_date)
        else:
            if mycol.find_one({"_id": i}) is None:
                mycol.insert_one({"_id": i, "name": '_'.join(url.split('%20')), "html": html, "date": parsing_date})
                print('inserted data', parsing_date)
            else:

                doc_date = mycol.find_one({"_id": i}, {"date": 1, "_id": 1})
                formatted_date = doc_date['date']
                if (parsing_date - formatted_date).days >= 3:
                    mycol.update_one({"_id": i},
                                     {"$set": {"html": html, "date": formatted_date}})
                    print('updated date')
                else:
                    print('not updated')


def get_conference_data(entry: str):
    myclient = pymongo.MongoClient("mongodb://mongodb:27017/")
    mydb = myclient['conference']
    mycol = mydb['conferences']
    doc_data = mycol.find_one({"name": entry}, {"html": 1, "_id": 0})

    html = doc_data['html']
    soup = BeautifulSoup(html, 'lxml')

    table = soup.find('div', class_='contsec').find('table')
    rows = table.find_all('tr')

    new_table = rows[5].find('table')
    new_rows = new_table.find_all('tr')[1:]

    data = []
    for i in range (0, len(new_rows), 2):
        try:
            conference_name = new_rows[i].find_all('td')[1].text
            data_rows = new_rows[i + 1].find_all('td')
        except IndexError:
            break
        conference_date = data_rows[0].text
        conference_place = data_rows[1].text
        conference_deadline = data_rows[2].text
        conference = {
            'name': conference_name,
            'date': conference_date,
            'place': conference_place,
            'deadline': conference_deadline
        }
        data.append(conference)
    print(data)
    return data

def test_parser():
    url = 'http://www.wikicfp.com/cfp/call?conference=education'
    response = requests.get(url)
    html = response.text
    soup = BeautifulSoup(html, 'lxml')

    table = soup.find('div', class_='contsec').find('table')
    rows = table.find_all('tr')

    new_table = rows[5].find('table')
    new_rows = new_table.find_all('tr')[1:]

    for i in range(0, len(new_rows), 2):
        try:
            conference_name = new_rows[i].find_all('td')[1].text
            data_rows = new_rows[i + 1].find_all('td')
        except IndexError:
            break
        conference_date = data_rows[0].text
        conference_place = data_rows[1].text
        conference_deadline = data_rows[2].text
        conference = {
            'name': conference_name,
            'date': conference_date,
            'place': conference_place,
            'deadline': conference_deadline
        }
        print(conference)


if __name__ == '__main__':
    parse_to_db()
    #test_parser()
