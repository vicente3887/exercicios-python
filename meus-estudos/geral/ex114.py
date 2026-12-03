import urllib.error
import urllib.request

try:
    site = urllib.request.urlopen("https://www.youtube.com/")

except urllib.error.URLError:
    print("O site não está acessivel no momento!")

else:
    print("O site está acessivel.")