# Digikala Web Scrapper
This project is made for educational purposes. A simple web scrapper that extracts products information
(such as title, price and URL) from Digikala using their API.
The data is processed and displayed in a structured format with the help of **Pandas**.
## Features
- Fetch product data from Digikala API.  
- Extract useful fields: **title, price, product link**.  
- Format prices with commas for readability.  
- Save results to a CSV file for further analysis.
# Personal Note
This project was a great experience.In the beginning I really didn't know how to extract the data.I tried using bs4 but, shortly
I noticed that the html of the site contains scripts tag which is linked to JavaScript. Then I tried extracting the data with their API. At first, I was using the 
wrong headers(I was including the path header and didn't put it in the URL itself).
Finally, when I figured out how to get the JSON file I ran into another problem.
The JSON file was huge and I had to figure out how to extract data from it. At first, I tried to read it as it is. As you can guess
that didn't really work out. Then I pretty printed it to understand more. Then one at a time I was printing all the keys to figure out
where the title and where the price and url are. Finally, I was getting somewhere but, it was a slow process. I figured out where they were and tried to print them with a for loop as you can see in the code that I commented them.
I figured it would be better if I use something like panda, and finally it's better. Honestly this script has room for more improvements
and in the near future im going to update this script. I can make that the data can be extracted into an Excel file with the date of the item, and maybe I can customize it so that it can show more than one page and even ask the user for an input so that you can search manually what ever you want.
I'll try update it in the near future.
"# Digikala-WEBS" 
"# Digikala-WEBS" 
