import re
import unicodedata

def cleanText(text: str)->str:

    #Normalising unicode data
    text = unicodedata.normalize('NFKC', text)

    #Remove extra whitespaces
    text = re.sub(r"\s", " ", text)
    # remove multiple new lines
    text = re.sub(r"\n", " ", text)

    #remove trailing spaces
    text = text.strip()

    return text
