import streamlit as st
import os
import httpx
from routing import roi,examples,test,models,predict,compare
st.set_page_config(page_title='Alder Lane | Routing lab',layout='wide')
url=os.getenv('ALDER_LOCAL_API')
def get(path):
    if url:
        return httpx.get(url+path,timeout=20).raise_for_status().json()
    if path == '/samples':
        return [msg for msg,_ in test]
    if path == '/benchmark':
        return compare()
    msg,label=test[int(path.split('/')[-1])]
    return dict(votes={n:predict(n,msg)[0] for n in models},expected=label)
st.caption('ALDER LANE   /   CUSTOMER OPERATIONS     •     SYNTHETIC PILOT')
st.title('Where should this ticket go?')
review,bench,finance=st.tabs(['Review a ticket','Compare models','Estimate ROI'])
with review:
    msgs=get('/samples')
    i=st.selectbox('Customer message',range(len(msgs)),format_func=lambda i:msgs[i])
    data=get('/ticket/'+str(i))
    for c,(name,vote) in zip(st.columns(3),data['votes'].items()):
        c.metric(name,vote)
    queues=list(examples)
    choice=st.selectbox('Reviewer decision',queues,index=queues.index(data['votes']['Linear SVM']),key=f'q{i}')
    if st.button('Save review',type='primary'):
        if url:
            d=httpx.post(url+'/review',json=dict(index=i,queue=choice)).raise_for_status().json()
        else:
            reviews=st.session_state.setdefault('reviews',[])
            reviews.append((i,choice))
            d=dict(storage='this session',count=len(reviews))
        st.success(f"Saved to {d['storage']} · {d['count']} reviews · Reference queue is {data['expected']}")
    st.caption('Saving records your decision only. No customer action is taken.' if url else 'Reviews are temporary and visible only in this session.')
with bench:
    if 'rows' not in st.session_state or st.button('Run again'):
        st.session_state.rows=get('/benchmark')
    rows=st.session_state.rows
    st.table([{k:v for k,v in r.items() if k!='errors'} for r in rows])
    st.caption('Accuracy in % on 24 held-out cases. Median local prediction time excludes HTTP. Provider fees exclude compute.')
    for r in rows:
        with st.expander(r['model']+' · errors'):
            st.table([dict(message=m,expected=e,predicted=p) for m,e,p in r['errors']])
with finance:
    a,b,c=st.columns(3)
    r=roi(a.number_input('Monthly tickets',0,value=12000),b.slider('Adoption (%)',0,100,70),c.number_input('Net seconds saved',0,value=40),a.number_input('Hourly cost ($)',0,value=24),b.number_input('Monthly operations ($)',1,value=350),c.number_input('Setup ($)',0,value=6000))
    a.metric('Hours recovered / month',f"{r['hours']:.1f}")
    b.metric('Year one value',f"${r['year_one']:,.0f}")
    c.metric('Year one ROI',f"{r['roi_pct']:.1f}%")
    st.caption('Assumed capacity value. Include inference and monitoring in monthly operations. Include correction time in net seconds.')

with bench:
    from scenario import comparison
    st.subheader('Offline scenario · hypothetical API results')
    st.info('Only the SVM was measured locally. GPT and Claude accuracy and latency are invented examples. No API requests are made here.')
    st.table(comparison())
    st.caption('Fixed base case, independent of the ROI sliders. 12,000 tickets/month, 100 input and 10 billed output tokens each. All ROI figures are projections. Local time excludes network overhead.')
