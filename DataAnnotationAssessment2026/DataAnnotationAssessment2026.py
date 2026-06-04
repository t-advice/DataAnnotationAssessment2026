import requests
from bs4 import BeautifulSoup

def print_secret_message(google_doc_url):
    try:
        response = requests.get(google_doc_url)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')
        table = soup.find('table')

        if not table:
            print("Error: COuld not find a data table in the document.")
            return

        grid_data = {}
        max_x = 0
        max_y = 0

        rows = table.find_all('tr')[1:]
       for row in rows:
           cols = row.find_all('td')
           if len(cols) == 3:
               try:
                   x = int(cols[0].get_text().strip())
                   char = cols[1].get_text()
                   y = int(cols[2].get_text().strip())

                   grid_data[(x, y)] = char

                   if x > max_x: max_x = x
                   if y > max_y: max_y = y
               except ValueError:
                   continue

       for y in range(max_y, -1, -1):
           row_string = ""
           for x in range(max_x + 1):
               row_string += grid_data.get((x, y), " ")
           print(row_string)        

    except Exception as e:
        print(f"An error occured while processing the document {e}")
