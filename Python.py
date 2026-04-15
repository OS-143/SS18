import re
from collections import Counter
from wordcloud import WordCloud
import matplotlib.pyplot as plt

t = """This is a sample paragraph. It is used for text processing. Text analysis is important in data science."""

# remove special characters
c = re.sub(r'[^a-zA-Z ]','',t)

# convert to lower
c = c.lower()

# tokenize
w = c.split()

# remove stopwords
stop = ['is','a','the','for','in','it']
w = [i for i in w if i not in stop]

# frequency
f = Counter(w)
print(f)

# plot frequencies
plt.bar(f.keys(), f.values())
plt.show()

# wordcloud
wc = WordCloud().generate(" ".join(w))
plt.imshow(wc)
plt.axis("off")
plt.show()