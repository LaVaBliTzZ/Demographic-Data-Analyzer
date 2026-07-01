import urllib.request

url = "https://raw.githubusercontent.com/freeCodeCamp/boilerplate-demographic-data-analyzer/main/adult.data.csv"
urllib.request.urlretrieve(url, "adult.data.csv")
print("Dataset downloaded successfully.")