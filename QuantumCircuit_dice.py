import streamlit as st
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
import numpy as np
import matplotlib.pyplot as plt

st.markdown(
    """
    <style>
    .stApp {
    /* Overlay with semi-transparent white to make image lighter */
    background: linear-gradient(rgba(255,255,255,0.5), rgba(255,255,255,0.5)),
                url("https://i0.wp.com/thequantumspace.org/wp-content/uploads/2025/09/image-15.png?w=1024&ssl=1");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
}

    
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown('<div class="white-box">', unsafe_allow_html=True)


st.title("🎲 Quantum Dice Simulator")
st.write("**Simulate 3 dice tossed using quantum superposition! This uses Qiskit Statevector to mimic quantum randomness.**")

# Sidebar controls
num_tosses = st.sidebar.slider("Number of tosses", min_value=1, max_value=50, value=1)
show_circuit = st.sidebar.checkbox("Show Quantum Circuit", value=False)


def toss_quantum_dice():
    qc = QuantumCircuit(9)  # 3 qubits per die × 3 dice
    qc.h(range(9))  # put all qubits in superposition
    state = Statevector.from_instruction(qc)
    probs = state.probabilities()

    # Sample one quantum state
    outcome_index = np.random.choice(512, p=probs)
    outcome_bits = format(outcome_index, '09b')  # 9 bits

    # Split bits into 3 dice
    die1_bits, die2_bits, die3_bits = outcome_bits[:3], outcome_bits[3:6], outcome_bits[6:]
    die1 = (int(die1_bits, 2) % 6) + 1
    die2 = (int(die2_bits, 2) % 6) + 1
    die3 = (int(die3_bits, 2) % 6) + 1

    return die1, die2, die3, qc

# --- Run tosses ---
results = []
for _ in range(num_tosses):
    die1, die2, die3, qc = toss_quantum_dice()
    results.append((die1, die2, die3))

# Show results
st.subheader("**🎲 Dice Results**")
for i, (d1, d2, d3) in enumerate(results, start=1):
    st.write(f"**Toss {i}: Die 1: {d1} 🎲  |  Die 2: {d2} 🎲  |  Die 3: {d3} 🎲  |  Total: {d1+d2+d3}**")

# Optional: show quantum circuit
if show_circuit:
    st.subheader("Quantum Circuit")
    st.text(qc.draw(output='text'))

# Histogram of sums
if num_tosses > 1:
    sums = [sum(r) for r in results]
    fig, ax = plt.subplots()
    ax.hist(sums, bins=range(3, 19), edgecolor='black', align='left')
    ax.set_xlabel("Sum of Dice")
    ax.set_ylabel("Frequency")
    ax.set_title("Distribution of Dice Sums")
    st.subheader("📊 Histogram of Dice Sums")
    st.pyplot(fig)

# Close white box div
st.markdown('</div>', unsafe_allow_html=True)
