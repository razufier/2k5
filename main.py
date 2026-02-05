import streamlit as st
import  pandas as pd
data = {
    'Time':['12/05/2023','26/05/2023','30/05/2023','10/06/2023','25/06/2023'],
    'Info':['Finally, I finished my test','Grades are looking good!','Meet you guys at summer break!','Water looks so clean!','So Tall... I wanna go home.'],
    'Location':['HaNoi','HaNoi','HaNoi','NhaTrang','SonLa'],
    'Emotion':[
        '\U0001F62E\u200D\U0001F4A8',
        '\U0001F970',
        '\U0001F60A',
        '\U0001F973',
        '\U0001F631',
    ]
}

df = pd.DataFrame(data)
df.to_csv('B5.2.csv', index=False,encoding='utf-8-sig')
st.subheader('Results of processing the letters')
st.dataframe(pd.read_csv('B5.2.csv'))
