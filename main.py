import streamlit as st
import requests




st.sidebar.title("Controls")
a = st.sidebar.radio("Select one:", ["Type", "Format","Language"])



if a == "Type" :


    st.sidebar.title("By Types")

    edition_Types= requests.get("https://api.alquran.cloud/v1/edition/type").json()["data"]

    selected_types=st.sidebar.selectbox("Choose an Option",edition_Types)





    edition_Types_Req= requests.get(f"https://api.alquran.cloud/v1/edition/type/{selected_types}").json()["data"]



    options=[]

    for etp in edition_Types_Req:
        options.append(f"{etp["identifier"]} | {etp["name"]}")




    idtByType_Select=st.sidebar.selectbox("Choose an Option",options)



    idtByType=idtByType_Select.split(" | ")[0]


elif a == "Format" :

    # format 


    st.sidebar.title("By Format")

    format_Types= requests.get("https://api.alquran.cloud/v1/edition/format").json()["data"]

    selected_format=st.sidebar.selectbox("Choose an Option",format_Types)





    format_Types_Req= requests.get(f"https://api.alquran.cloud/v1/edition/format/{selected_format}").json()["data"]



    options=[]

    for ftp in format_Types_Req:
        options.append(f"{ftp["identifier"]} | {ftp["name"]} ")




    idtByFormat_Select=st.sidebar.selectbox("Choose an Option",options)

    idtByFormat=idtByFormat_Select.split(" | ")[0]



elif a =="Language":







    # language 


    st.sidebar.title("By language")

    language_Types= requests.get("https://api.alquran.cloud/v1/edition/language").json()["data"]

    selected_language=st.sidebar.selectbox("Choose an Option",language_Types)





    language_Types_Req= requests.get(f"https://api.alquran.cloud/v1/edition/language/{selected_language}").json()["data"]



    options=[]

    for ftp in language_Types_Req:

        options.append(f"{ftp["identifier"]} | {ftp["name"]} ")









    idtBylanguage_Select=st.sidebar.selectbox("Choose an Option",options)
    idtBylanguage=idtBylanguage_Select.split(" | ")[0]








 
st.title("Mushaf Web APP ")



meraSurahsKaData=requests.get("https://api.alquran.cloud/v1/surah")

surahs=meraSurahsKaData.json()["data"]


options=[]


for s in surahs:
    options.append(f"{s["number"]} | {s["name"]}")


selectedSurah=st.selectbox("Choose The Surah", options)


surahNumber=selectedSurah.split(" | ")[0]




if  a == "Type":
    ayahs= requests.get(f"https://api.alquran.cloud/v1/surah/{surahNumber}/{idtByType}")
elif a== "Format":
    ayahs= requests.get(f"https://api.alquran.cloud/v1/surah/{surahNumber}/{idtByFormat}")

elif a =="Language":
    ayahs= requests.get(f"https://api.alquran.cloud/v1/surah/{surahNumber}/{idtBylanguage}")
else:
    ayahs= requests.get(f"https://api.alquran.cloud/v1/surah/{surahNumber}/ar.abdurrahmaansudais")

data = ayahs.json()["data"]

ayahsData = data["ayahs"]

# Surah audio
audio = data.get("audio")

if audio:
    st.audio(audio)


for a in ayahsData:

    st.success(a["numberInSurah"])
    st.write(a["text"])
    
    audio = a.get("audio")

    if audio:
        st.audio(audio)