import streamlit as st                          # builds the web page
from src.predict_pipeline import rank_countries # our ranking function

st.title("Which country will grow fastest?")    # page heading
st.write("Predicted average yearly GDP growth over the next 5 years.")
st.warning("Rough estimate only: R² is near 0, and the model does not know "
           "about wars or political crises.")    # honest caution box

ranking = rank_countries()                      # load model and rank countries

n = st.slider("How many top countries?", 5, 20, 5)   # min 5, max 20, starts at 5
top = ranking.head(n)                           # first n rows
st.dataframe(top)                               # show as a table
st.bar_chart(top, x="country", y="predicted_growth")   # show as bars

country = st.selectbox("Check a country", sorted(ranking["country"]))  # dropdown
row = ranking[ranking["country"] == country]    # that country's row
st.write(f"Rank {row.index[0]} of {len(ranking)}: "
         f"{row['predicted_growth'].iloc[0]:.2f}% predicted growth")