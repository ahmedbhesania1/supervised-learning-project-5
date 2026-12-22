import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title='Smart Outcome Predictor')

@st.cache_resource
def load_files():
    clf=joblib.load('clf_model.joblib')
    reg=joblib.load('reg_model.joblib')
    info=joblib.load('app_info.joblib')
    return clf,reg,info

clf,reg,info=load_files()

st.title('Smart Outcome Predictor')
st.write('Enter the details of a student to predict if the student will complete the course and what the final score will be.')

st.sidebar.header('Model performance')
st.sidebar.write('Completion model accuracy: '+str(round(info['metrics']['accuracy']*100,1))+' %')
st.sidebar.write('Final score model MAE: '+str(round(info['metrics']['mae'],2))+' marks')
st.sidebar.write('Final score model R2: '+str(round(info['metrics']['r2'],3)))

inputs={}
left,right=st.columns(2)
for i,col in enumerate(info['features']):
    box=left if i%2==0 else right
    label=col.replace('_',' ').title()
    if col in info['cat_options']:
        inputs[col]=box.selectbox(label,info['cat_options'][col])
    else:
        low=info['num_info'].loc[col,'min']
        high=info['num_info'].loc[col,'max']
        mid=info['num_info'].loc[col,'median']
        if info['is_int'][col]:
            inputs[col]=box.number_input(label,min_value=int(low),max_value=int(high),value=int(mid),step=1)
        else:
            step=0.01 if high<=1 else 0.1
            inputs[col]=box.number_input(label,min_value=float(low),max_value=float(high),value=float(mid),step=step)

if st.button('Predict'):
    row=pd.DataFrame([inputs],columns=info['features'])
    prob=clf.predict_proba(row)[0,1]
    score=float(reg.predict(row)[0])
    score=min(max(score,0),100)
    st.subheader('Result')
    c1,c2=st.columns(2)
    c1.metric('Chance of completing the course',str(round(prob*100,1))+' %')
    c2.metric('Predicted final score',str(round(score,1))+' / 100')
    st.progress(float(prob))
    if prob>=0.5:
        st.success('This student is likely to COMPLETE the course.')
    else:
        st.warning('This student is likely to DROP OUT. Extra support may help.')