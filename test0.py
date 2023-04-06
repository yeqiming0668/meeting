import re
import jieba
import jieba.posseg
from zhon.hanzi import punctuation
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
from collections import Counter

#停用词导入
punctuation_str = punctuation
path_stop="C:\\Users\86181\Desktop\stopwords.txt"
stopword = [line.strip() for line in open(path_stop,encoding="utf-8").readlines()]
#数据清理
def clean(str):
    #去除评论中的特殊符号
    str = re.sub(r"(回复)?(//)?\s*@\S*?\s*(:| |$)", " ", str)
    r = "[A-Za-z0-9_.!+-=——,$%^，。？、~@#￥%……&*《》<>「」{}【】()/\\\[\]'\"]"
    #去除中文标点符号
    for i in punctuation_str:
        str = str.replace(i,"")
    #去除标点符号
    str = re.sub(r, "", str)
    #去除表情
    str = re.sub(r"\[\S+\]", "",str)
    #合并正文中过多的空格    
    str = re.sub(r"\s+", " ", str) 
    return str.strip()
#文件读取
with open("C:\\Users\86181\Desktop\weibo.txt","r",encoding = 'utf-8',errors='ignore') as f:
  words_lis = f.readlines()
#收集数据
files=[]
for i in words_lis:
    #得到文本
    i=i.split('\t')[1]
    #数据筛选
    i = clean(i)
    files.append(i)

#统计词频
counts = {}
for l in files:
    words = list(jieba.cut(l))
    for word in words:
        if word not in stopword:
            counts[word] = counts.get(word,0) + 1
counts = sorted(counts.items(),key = lambda x:x[1],reverse=False)
for i in counts:
    print("{0:<10}{1:>5}".format(i[0],i[1]))
dic = dict(counts)
mask = np.array(Image.open("C://Users\86181\Desktop//6d684f2332253f3a0a84c4514b1f4f1.jpg"))
wd = WordCloud(font_path='C:\Windows\Fonts\simfang.ttf',background_color="white",max_words=1000,mask=mask)
wd.fit_words(dic)
plt.imshow(wd, interpolation="bilinear")
plt.axis('off')
plt.show()
#词性分析
n = []
v = []
a = []
d = []
for i in files:
    for word, flag in jieba.posseg.cut(i):
        if (flag == "n") and word not in stopword:
            n.append(word)
        elif flag == "a" and word not in stopword:
            a.append(word)
        elif flag == "v" and word not in stopword:
            v.append(word)
        elif flag == "d" and word not in stopword:
            d.append(word)
        else:
            continue
noun = Counter(n)
verb = Counter(v)
adj = Counter(a)
de = Counter(d)
noun = dict(sorted(noun.items(), key=lambda item: item[1],reverse=True))
verb = dict(sorted(verb.items(), key=lambda item: item[1],reverse=True))
adj = dict(sorted(adj.items(), key=lambda item: item[1],reverse=True))
de = dict(sorted(de.items(), key=lambda item: item[1],reverse=True))
print("前十个名词")
print(list(noun.items())[:10]) 
print("前十个动词")
print(list(verb.items())[:10]) 
print("前十个形容词")
print(list(adj.items())[:10]) 
print("前十个副词")
print(list(de.items())[:10]) 
print("后十个名词")
print(list(noun.items())[-10:-1]) 
print("后十个动词")
print(list(verb.items())[-10:-1]) 
print("后十个形容词")
print(list(adj.items())[-10:-1]) 
print("后十个副词")
print(list(de.items())[-10:-1])
wr = WordCloud(font_path='C:\Windows\Fonts\simfang.ttf',background_color="white",max_words=1000)
wr.fit_words(verb)
plt.imshow(wr, interpolation="bilinear")
plt.axis('off')
plt.show()

