import streamlit as st
import pandas as pd
import plotly.express as px
from io import StringIO
from datetime import datetime

st.set_page_config(page_title="Option OI Manipulation Simulator", layout="wide")

# ---------------- SIMULATION FUNCTION ---------------- #

def simulate(
    fair_price=40.0,
    algo_bid=20.0,
    algo_ask=100.0,
    human_initial_buy=21.0,
    chase_pct=20.0,
    algo_steps=None,
    qty=1
):
    if algo_steps is None:
        algo_steps = [22, 26, 32, 38, 42]

    events = []
    step = 0

    # Show initial visible book
    events.append({
        "step": step,
        "timestamp": datetime.utcnow(),
        "actor": "system",
        "action": "initial_quotes",
        "price": None,
        "quantity": 0,
        "note": f"Visible bid={algo_bid}, ask={algo_ask}"
    })

    # Human places resting buy
    step += 1
    events.append({
        "step": step,
        "timestamp": datetime.utcnow(),
        "actor": "human",
        "actio
