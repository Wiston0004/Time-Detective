import json
from pathlib import Path

import streamlit as st
from openpyxl import load_workbook

st.set_page_config(page_title="太空历史战机", page_icon="🚀")
here = Path(__file__).parent

wb = load_workbook(here / "questions.xlsx", read_only=True, data_only=True)
rows = [
    ["" if v is None else str(v) for v in r]
    for r in wb["题库"].iter_rows(min_row=2, max_col=13, values_only=True)
    if any(r)
]
data = json.dumps(rows, ensure_ascii=False).replace("</", "<\\/")
html = (here / "time-detective.html").read_text(encoding="utf-8")
st.iframe(html.replace("/*DATA*/null", data, 1), height=720)
