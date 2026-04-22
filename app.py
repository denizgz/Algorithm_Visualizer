import streamlit as st
import random
import time
import plotly.graph_objects as go
from algorithms.sorting.bubble_sort import bubble_sort
from algorithms.sorting.selection_sort import selection_sort

st.set_page_config(layout="wide")
st.title("Algorithm Visualizer")

# Sidebar — algorithm selection
algorithm = st.sidebar.selectbox("Algorithm", ["Bubble Sort", "Selection Sort"])

# Algorithm explanations and complexity info
explanations = {
    "Bubble Sort": {
        "description": """**Bubble Sort** repeatedly compares two adjacent elements and swaps them if they are in the wrong order. After each pass, the largest unsorted element "bubbles" to its correct position at the end.
\n**How it works:** Compare neighbors → swap if left > right → repeat until sorted""",
        "complexity": "O(n²)",
        "space": "O(1)",
        "best_case": "O(n)",
        "legend": {
            "Red": "Currently comparing",
            "Blue": "Unsorted",
        }
    },
    "Selection Sort": {
        "description": """**Selection Sort** divides the list into a sorted and unsorted part. In each pass, it finds the minimum element in the unsorted part and swaps it to its correct position.
\n**How it works:** Find minimum → swap with first unsorted position → repeat""",
        "complexity": "O(n²)",
        "space": "O(1)",
        "best_case": "O(n²)",
        "legend": {
            "Orange": "Sorted boundary (i)",
            "Red": "Current minimum",
            "Blue": "Unsorted",
        }
    }
}

# Display explanation, complexity and legend in two columns
info = explanations[algorithm]
col_info, col_legend = st.columns([2, 1])

with col_info:
    with st.expander("How does this algorithm work?", expanded=True):
        st.markdown(info["description"])
        c1, c2, c3 = st.columns(3)
        c1.metric("Time Complexity", info["complexity"])
        c2.metric("Space Complexity", info["space"])
        c3.metric("Best Case", info["best_case"])

with col_legend:
    with st.expander("Legend", expanded=True):
        for color, meaning in info["legend"].items():
            st.write(f"{color} → {meaning}")

st.subheader(f"Visualization: {algorithm}")

# Session state — generate list only once per algorithm
if "steps" not in st.session_state or st.session_state.algorithm != algorithm:
    lst = [random.randint(1, 100) for _ in range(10)]
    st.session_state.steps = bubble_sort(lst) if algorithm == "Bubble Sort" else selection_sort(lst)
    st.session_state.step_index = 0
    st.session_state.algorithm = algorithm
if "playing" not in st.session_state:
    st.session_state.playing = False

steps = st.session_state.steps
speed = st.slider("Speed", 0.1, 2.0, 1.0, step=0.1)

# Control buttons — prev, play/pause, next, reset
col1, col2, col3, col4 = st.columns([1, 1, 1, 3])
with col1:
    if st.button("Prev"):
        st.session_state.step_index = max(0, st.session_state.step_index - 1)
        st.session_state.playing = False
with col2:
    if st.button("Play" if not st.session_state.playing else "Pause"):
        st.session_state.playing = not st.session_state.playing
with col3:
    if st.button("Next"):
        st.session_state.step_index = min(len(steps) - 1, st.session_state.step_index + 1)
        st.session_state.playing = False
with col4:
    if st.button("Reset"):
        lst = [random.randint(1, 100) for _ in range(10)]
        st.session_state.steps = bubble_sort(lst) if algorithm == "Bubble Sort" else selection_sort(lst)
        st.session_state.step_index = 0
        st.session_state.playing = False

st.write(f"Step {st.session_state.step_index} / {len(steps) - 1}")

# Build chart with colors based on current algorithm
step = steps[st.session_state.step_index]
if algorithm == "Bubble Sort":
    current_list, current_position = step
    colors = ["red" if i == current_position or i == current_position + 1
              else "steelblue" for i in range(len(current_list))]
else:
    current_list, i, min_idx = step
    colors = ["orange" if idx == i else "red" if idx == min_idx
              else "steelblue" for idx in range(len(current_list))]

fig = go.Figure(go.Bar(
    x=list(range(len(current_list))),
    y=current_list,
    text=current_list,
    textposition="outside",
    marker_color=colors
))
fig.update_layout(showlegend=False, yaxis_range=[0, 120], height=350)
st.plotly_chart(fig, use_container_width=True)

# Auto play loop — advance one step per tick
if st.session_state.playing:
    if st.session_state.step_index < len(steps) - 1:
        time.sleep(1.0 / speed)
        st.session_state.step_index += 1
        st.rerun()
    else:
        st.session_state.playing = False