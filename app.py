import streamlit as st
from pathlib import Path
from urllib.parse import quote
st.set_page_config(page_title='Srikaanth AI Digital Works | Memorial Tributes',page_icon='🕊️',layout='wide')
ROOT=Path(__file__).parent
st.markdown('''<style>
.stApp {background:#f8f5ef;color:#252c39} [data-testid="stHeader"]{background:transparent} .block-container{max-width:1200px;padding-top:2rem} h1,h2,h3,p,label{color:#252c39!important} .hero{background:linear-gradient(120deg,#17283e,#385d78);padding:3rem 2rem;border-radius:24px;text-align:center;color:white} .hero h1,.hero p{color:white!important} .hero small{color:#f5d99c;letter-spacing:3px} [data-testid="stVerticalBlockBorderWrapper"]{background:white;border-radius:18px} .price{font-size:32px;font-weight:800;color:#89601d} .stLinkButton a{border-radius:10px;background:#203e52;color:white!important} </style>''',unsafe_allow_html=True)
P=[('Basic',999,'basic','ఒక వ్యక్తి ఆకాశంలో నుంచి వచ్చి మాట్లాడే సన్నివేశం.','50–80 sec',['DfowNJTTPe_','De_ir8VTysz','Deq6BGKzUa0','DegsqkcTPTD','DeO1kUWTeFT']),('Special',1999,'special','ఆకాశంలో ప్రత్యేక ఎంట్రీ, సంభాషణ మరియు మెరుగైన విజువల్స్.','50–80 sec',['DeRgh9Xjv4Q']),('Premium',7999,'premium','కుటుంబంతో కలయిక, వివాహ విందు సన్నివేశాలు, అధునాతన గ్రాఫిక్స్.','Custom duration',['Db-5N2VJtpb','DZ6TbMfJ83y','DZkGWYypgq7','Db5ZewEpNXg']),('Luxury',12000,'luxury','వివాహ వేడుకలో కుటుంబంతో సంభాషణ, విస్తృత సినిమాటిక్ సన్నివేశాలు.','Extended • confirm before order',['DfrmeYBzV_H'])]
st.markdown('''<div class="hero"><small>SRIKAANTH AI DIGITAL WORKS</small><h1>Memories that stay forever</h1><p>మీ ఆత్మీయుల జ్ఞాపకాలను అందమైన వీడియో రూపంలో పదిలపరచండి.</p><p>AI Memorial Tribute Videos • Cinematic visuals • Personal messages</p></div>''',unsafe_allow_html=True)
st.caption('AI-created commemorative scenes are artistic recreations, not real recordings.')
st.header('Explore our packages')
a,b=st.columns(2)
with a: filt=st.selectbox('Package filter',['All packages']+[p[0] for p in P])
with b: sort=st.selectbox('Sort by',['Price: low to high','Price: high to low'])
items=sorted([p for p in P if filt=='All packages' or p[0]==filt],key=lambda p:p[1],reverse=sort.endswith('low'))
for i in range(0,len(items),2):
    cols=st.columns(2)
    for col,p in zip(cols,items[i:i+2]):
        name,price,slug,desc,duration,demos=p
        with col:
            with st.container(border=True):
                st.image(str(ROOT/'images'/f'{slug}.png'),use_container_width=True)
                st.caption('Illustrative concept artwork • not a client photo')
                st.subheader(name+' Package')
                st.markdown(f'<div class="price">₹{price:,}</div>',unsafe_allow_html=True)
                st.write(desc)
                st.caption(f'🎬 {len(demos)} sample videos | {duration}')
                with st.expander('Watch Instagram demos'):
                    for j,d in enumerate(demos,1): st.link_button(f'▶ Demo {j}',f'https://www.instagram.com/reel/{d}/')
                if st.button('Select '+name,key=slug,use_container_width=True): st.session_state['package']=name; st.success(name+' selected. See order enquiry below.')
st.header('What makes your tribute special?')
for c,t in zip(st.columns(4),['One photo','Facial likeness','Heaven theme','Music & messages']): c.info(t)
st.write('సాధారణ వీడియో డ్యూరేషన్: 50 సెకండ్ల నుంచి 1 నిమిషం 20 సెకండ్ల వరకు. Premium / Luxury ఎక్కువ డ్యూరేషన్ ముందుగా నిర్ధారించుకోవాలి. స్క్రిప్ట్, వాయిస్ ఓవర్, ఎడిటింగ్ ఆధారంగా మారుతుంది.')
st.header('Order enquiry')
st.write('1. Package ఎంచుకోండి. 2. కుటుంబ అనుమతితో ఫోటో సిద్ధం చేసుకోండి. 3. స్క్రిప్ట్, డ్యూరేషన్, ధర నిర్ధారించుకోండి.')
selected=st.selectbox('Selected package',[p[0] for p in P],key='package')
p=next(p for p in P if p[0]==selected)
st.metric('Selected package price',f'₹{p[1]:,}')
st.write('For orders & details: Srikaanth AI Digital Works')
st.caption('Contact number supplied by the site owner: 6305124475. No photos or payments are collected by this demo website.')
st.code(f'Hello, I am interested in the {selected} Memorial Tribute package (₹{p[1]:,}). Please confirm duration and details.',language=None)
st.divider()
st.caption('© Srikaanth AI Digital Works • Memorial Tribute Videos')
